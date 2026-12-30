# Keeping the Index small: storage and comparison techniques

Status: working note (2026-12-30). It summarises known techniques that bear on two costs of the
Index: how much it stores, and how much a model must read to find contradictions. It also records
which ones the experiment system (`exp/`) has tested. It is a summary from general knowledge of the
field, not a literature review with citations. Each idea still has to pass the train/dev split
before it counts.

## Where the cost is

- **Answering questions** does not re-read the book. The look loop (`look.py`) reads about 3–4 % of
  the book for each question (runs 19 and 20).
- **Finding every contradiction** is an all-pairs problem. Each fact may clash with any other fact
  about the same thing, anywhere in the book. The judge reads every fact row once, and the
  main-character group grows with the book's length (48k chars for a 27k-word book, 290k chars for
  a 106k-word book). This is the cost that grows.

## Known techniques

| Technique | What it solves | Where it comes from | Status here |
|---|---|---|---|
| Fact store with typed slots (entity · attribute · value · time · source) | A fact is compared only with facts in the same slot, not with the whole book | Knowledge bases, triple stores, slot filling (TAC KBP) | Tested 2026-12-30: `group.mode: slots`. 25 vs 35/60 seeds before verify, with 42 % less judge input. The slots split clashes that cross categories, and resolution splits or merges people. **Dropped as a replacement.** |
| Blocking or candidate generation | Avoids all-pairs comparison: only pairs that share a key are compared | Entity resolution, record linkage | Shared rare words cover ≤ 5 of 23 misses within budget. Property categories: no gain. Slots: see above. |
| Entity resolution (one id per person) | "Ana", "Mrs Ruiz" and "her mother" become one key | Record linkage, cross-document coreference | `entity-resolve-step.md` (one Sonnet call per book) merges well, but the role names that can mean two people stay apart, as they should |
| Event coreference and canonicalisation | Two tellings of the same happening become comparable even when names and words differ | Event coreference (ECB+), timelines (TimeML) | **Adopted**: `events` stage (`event-gist-step.md` + `event-judge-step.md`), 79–80 vs 75/120, 0 traps (PR 89) |
| Hierarchical summaries (tree or community) | Fast questions at several levels of detail | RAPTOR, GraphRAG, MemWalker, ReadAgent | Already in use: `book.md` and the layers. They help questions, not fine contradiction checks (a summary drops the detail that clashes). |
| Incremental update | When a chapter is edited, only its new facts are compared with the stored ones | Incremental view maintenance, `update.py` (delta sweep) | Earlier: one edited chapter cost 36k chars instead of 295k. Not yet wired into `exp.py`. |
| Dense retrieval (embeddings) for candidate pairs | Links paraphrases and cross-language wording that word overlap misses | Vector search, bi-encoders | Tried (exp `embed_cover.py`, multilingual-e5-small): k=2 nearest rows from other chapters put both sides of 30/60 seeds in one pair (random 4) and cover 8 of 25 current misses, but the pairs are 2.6× today's judge input → not worth judging now. |
| Self-consistency or ensembles | Two different views of the same data catch different misses | LLM ensembles | Union of the default and category-ordered judges: 34 vs 32/60. Cost doubles, so not adopted. |

## What the tests say so far

- The facts are already in the rows. The loss is in comparing them, and it grows with book length
  because the main character's facts pile up in one file.
- Cutting that file smaller (by size, by person, by property category, by slot) loses clashes that
  cross the cut more often than it saves the judge's attention.
- Normalising happenings into short English gists and judging them in one call per book is the
  first change that helped the long books without hurting the short ones.

## Open directions

1. Slots as an addition, not a replacement: judge only slots that hold two or more different
   values, on top of the default judge, and measure the gain against the extra cost.
2. Incremental checking in production: store gists and slots per chapter, and re-judge only the
   slots and events that an edited chapter touches.
3. ~~An optional local embedding model, used only for candidate pairs~~: tested, coverage of misses too low for the cost (see `exp/README.md`).
