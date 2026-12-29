# Index proof of concept (2026-12-27)

Throwaway test of the idea in `docs/design/index-spec.md`: can an index built chapter by
chapter, without any model ever reading the whole book, answer questions about the book
and catch its contradictions as well as a model that reads the whole book? Not product code.

## How we prove it works

1. **Planted errors.** We change a public-domain novel in a few places so it contradicts
   itself (`prepare.py`, `SEEDS`). We know where every error is, so we can count what the
   Index finds and how many false alarms it raises. No model can know these from memory.
2. **An exam written before the run.** 15 questions with an answer key and its paragraphs
   (`answer-key.json`), answered three ways: from the Index only (`ix.py` commands, never
   the text), by a model that reads the whole book (baseline), and from memory with no
   book (control). The control shows which questions really test the Index: a famous book
   is answered from memory.
3. **Cost.** Text sent to the model per question, Index against whole book.

## Run

```bash
python3 prepare.py <literary-critic>/corpus/jekyll-hyde/text.txt WORK   # book + seeds
python3 layer0.py WORK <literary-critic>/tests/fixtures/gold/jekyll-hyde.json
# layer 1: one small-model call per chapter with scene-step.md -> WORK/cards/chNN.json
python3 join.py WORK                                                    # entities, candidates
# layer 2: one large-model call with judge-step.md -> verdicts.json, bookcard.md
python3 ix.py WORK book                # the book card
python3 ix.py WORK search WORDS...
python3 ix.py WORK scene cNN
python3 ix.py WORK entry NAME
python3 ix.py WORK facts NAME [PROPERTY]
python3 ix.py WORK paragraphs ID...      # at most 6
```

Models: layer 1 Haiku (one isolated call per chapter or two), layer 2, Prompter, baseline
and control Sonnet. Book: Stevenson, *Jekyll and Hyde* (26k words, 10 chapters, English).

## Results

| Measure | Index | Whole book | Memory only |
|---|---|---|---|
| Exam, all 15 questions | 14.5/15 | 15/15 | 10/15 |
| Exam, 5 questions about planted errors | 5/5 | 5/5 | 0/5 |
| Planted contradictions found by the check (4 clear ones) | 3 | 4 | — |
| False contradictions | 0 | 0 | — |
| Real contradiction of the original found (letter dated 10 December, read 9 January) | no | yes | — |
| Text sent to the model per question | ~1k tokens (57k chars of command results for 15 questions, book card included) | ~35k tokens (the whole book) | — |

- **Counting.** Six planted sentences make four clear contradictions (S4 and S4b are the two
  halves of one) plus S2, which is not counted (below). Q7 counts half: the Index answer
  says the cheque was "signed with another, well-known name" without naming Jekyll.
  `results/ix-log.jsonl` also holds the judge step's 7 `paragraphs` reads (25k chars),
  which are not part of the exam.
- **Names (layer 0, no AI):** all 12 characters of the gold list found; 63 % of candidates
  are real names (layer 1 cleans the rest).
- **Facts (layer 1):** 257 facts; all 6 planted sentences were extracted as facts.
- **The miss:** "stabbed with a knife" (`cause_of_death`) against "clubbed with a cane"
  (`weapon`) was never compared, because plain code only pairs facts with the same
  property. The Prompter still answered it, and the book card listed it. Fix: related
  properties (weapon, cause of death) or event facts must be compared too.
- **Seed S2** (Lanyon "had lately moved" to Portman Square) was a badly planted error: it
  reads as a move, and every model called it a change. Not counted.
- **Dates are not compared**, so the Index missed a real slip in the original that the
  whole-book reading caught.
- **Extraction errors exist.** The chapter 10 card says the new salt was impure; its own
  quoted fact (and the text) says the first supply was. The answer was still right because
  the Prompter read the fact with its quote.
- **Entity merging** by shared names is fragile: Lanyon and Jekyll merged until pronouns
  like "I" were excluded; two different squares merged into one place. After the run, last-word merging was
  limited to people (review of PR #56); the candidate list stays at 51.

## What this does not prove yet

- One short, famous, English book. The Index's expected gain is on long books, where a
  whole-book reading no longer fits or costs too much; on 26k words both work.
- The answer key and the grading were done by the same AI that ran the test.
- Build cost is not measured: the subagent harness used here adds far more overhead than
  the lean `claude -p` call of `spikes/ai-connection`.

Run 2 (a long Spanish novel, blind test): [run2/README.md](run2/README.md).

Run 1 proposed next: a long Spanish novel (e.g. *Marianela*, 50k words, in literary-critic's corpus, or a
longer one), 20+ planted errors of more kinds (dates, causes, places, relations), 40
questions, and a blind test where the writer judges pairs of answers without knowing which
came from the Index.

## Pipeline v2: find every contradiction (2026-12-28)

The owner asked for contradictions to be found by asking for all of them, not by
targeted questions, with a meta-index if needed. v2 does that:

```
# layer 1: one small-model call per chapter with claims-step.md -> WORK/claims/chNN.json
python3 meta.py WORK cast          # -> cast-input.json
# layer 2: one large-model call with resolve-step.md -> resolution.json (one cast for the book)
python3 meta.py WORK dossiers      # -> dossiers/*.md (one per entity + tiempo-y-cifras), sweep-batches.json
# layer 2: one large-model call per batch with sweep-step.md -> sweep/bN.json
python3 score_contra.py WORK WORK/sweep/*.json
# layer 2, once: reading-step.md -> reading.md (interpretive notes), served by `ix.py WORK reading`
```

Each dossier opens with "Same topic in different chapters": groups of paragraphs whose
claims share a rare word, found by code, so the model compares those first.

| Run | Book | Planted found | Traps flagged | Other flags |
|-----|------|---------------|---------------|-------------|
| v1 (join + judge) | El maestrante | 5/20 | 0/3 | 0 |
| v2, 60k batches | El maestrante | 17/20 | 0/3 | 1 (possible real slip, unchecked) |
| v2, 60k batches, held out | La Montálvez (Pereda, 109k words, new examiner) | 7/20 | 0/3 | 0 |
| v2 + topic groups, 30k batches | La Montálvez | 12/20 | 0/3 | 0 |
| whole book in one call (run 2) | El maestrante | 19/20 | 0/3 | 0 |

**Read these numbers with care.** The v2 prompts used for El maestrante had examples
taken from its own planted contradictions (an eye colour, an order's cross, "thirty
years", a native town, an only child), so its 17/20 is inflated. The clean figure is the
held-out first pass on La Montálvez, 7/20; its 12/20 was reached after looking at that
book's misses, so it is no longer held out. The sweep prompt also named the answer of one
El maestrante trap (hair that grows back), so its 0/3 traps flagged is inflated too. The
examples are now generic.

The La Montálvez misses (`run3/`): 3 planted sentences were never extracted (claims were
made three chapters per call, a lighter density than run 2), 2 sit under a different
entity than the fact they break (the title "la marquesa" names two women), and 3 were in
a dossier but the sweep let them pass (gold against white spectacles, a portrait's size).
Lessons: one chapter per call; a title held by several people must be resolved per
scene; the sweep is the cost (about 10 large-model calls of 30k characters for a
110k-word novel).

**Interpretive questions** (`run2/v2/`): 12 questions of a "comentario de texto" (themes,
narrator, structure, symbols, irony, the ending), each with a rubric written before the
run. The Index answered from `reading.md` plus the commands (36 calls, about 22k tokens
for all 12); the baseline read the whole book for each. Blind grader: Index 97, whole
book 95; preferred 6 times each.

The step prompts name `<repo>/spikes/index-poc/ix.py`: replace `<repo>` with the path
of this repository. `ix.py WORK paragraphs` needs `WORK/book/`; the `runN/results` folders
keep only the outputs, so rebuild it first: runs 4 and 5 ship `runN/book/`; for runs 2
and 3 run `prepare.py <source text> WORK runN/seeds-planned.json` on the GITenberg copy of
the novel (seed mode splits on roman-numeral chapter lines and has no fixed count).

## Run 4: a trap novel for the hard cases (2026-12-28)

`hard-cases.md` lists what a half-written manuscript throws at the Index (flashbacks,
dreams and fears, aliases, identity reveals, two versions of a chapter, two endings, a
missing chapter, open threads, typos, writer's notes, a POV or voice slip, knowledge a
character cannot have yet). `run4/book/` is a short original novel (14 chapters, 10k
words, written for this test) with 48 of them planted and an answer key (`run4/key.json`).

```
python3 checks.py WORK            # layer 0: writer's notes, repeated paragraphs, name typos
# layer 1, per chapter: claims-step.md and structure-step.md -> claims/, structure/
# meta.py cast, resolve-step.md, meta.py dossiers, sweep-step.md (as in v2)
# layer 2, once: story-step.md -> story.json (timeline in story order, versions, modes,
#   identities with every name and reveal, reinterpretations, threads, chapter notes,
#   portraits of the main characters, and every issue sorted by kind and importance)
python3 ix.py WORK who "la mujer del abrigo verde"   # one call: portrait, names, reveals, issues
python3 ix.py WORK story timeline|issues|notes c01 ...
```

Blind grader against the key: **41 found, 2 partial, 4 missed, 1 false alarm**; the story
order of all 14 chapters exact (versions and endings side by side, one chapter outside
the line). By case: everything found for flashbacks, lies, aliases, reveals, open threads,
typos, notes, repeats, POV and voice, contradictions, impossible spans, parallel scenes
and reinterpretations. Weak: knowledge (2/5: a character acting on what he cannot know
yet), the missing chapter (0/1), one hypothesis not marked as such, one ambiguous name.
Caveats: the novel and its key were written by the same model family that reads it, and
the structure and story prompts used in this run carried several of its own answers (a
time anchor, the woman in the green coat and her reveal, the chapter numbers of its two
versions, "c01 happens after c05", a dream chapter's number, its version and ending
headings, its shared title), so 41/48, the exact story order and the versions result are
inflated, in both `results/` and `results-b/`. Those examples are now placeholders (cNN,
cMM, invented names); run 5 did not share them.

After run 4, `story-step.md` got four explicit checks (knowledge in story order, unshown
references, mode leaks, shared names). On the same novel (`run4/results-b/`): 39 found,
4 partial, 5 missed, 0 false alarms on the key, 5 extra issues judged false; the missing
chapter was now found, knowledge stayed at 2/5. The totals moved within run-to-run noise.
This rerun is contaminated as well: check 4 quoted the novel's own shared names (its two
people with one first name and its title), which the key scores.

## Run 5: a second trap novel, held out (2026-12-28)

`run5/book/`: a new original novel (14 chapters, 9k words; two narrators, a journey back
in time that leaves two versions of the past), with 35 scored entries (3 of them traps), written
after the steps were fixed. The steps' examples did not come from this novel. Same pipeline, nothing tuned for it.

Blind grader: **29 found, 4 partial, 1 missed, 1 false alarm**; story order 88 of 89
chapter pairs right; 7 extra issues, 3 of them real problems the key did not list, 4
false. Not found in full: a title passing to an heir, an open thread, a reinterpretation and
one trap (partial); one name typo (missed); one trap flagged as an error (the false
alarm).

## Runs 6 to 8: second round, held out (2026-12-28)

Between run 5 and run 6 the steps changed only in generic ways, written before any of
these books was read: structure-step records every time a character shows they know
something and every thread opened or closed; story-step checks knowledge against those
records and matches each thread's opening with its closing.

**Run 6, Maximina** (Palacio Valdés 1887, 31 chapters, 2,970 paragraphs; a book never
used before). 20 contradictions and 3 traps planted by an independent examiner
(`run6/seeds-planned.json`); claims one chapter per call (pipeline v2). Sweep
(`run6/sweep-flags.json`): **12 of 20 found, 0 traps flagged, 0 false alarms**; the 2
unplanted flags are the same real slip of the original (a tally of 61 whose figures add
up to 71). La Montálvez, the last clean book, was 7 of 20. Of the 8 misses, 3 were
analysed (`run6/score.json`): 1 planted fact never extracted, and 2 relations held by
another entity ("the wife of X" and "the mother of X" resolved apart from X, so the
planted claim never met X's own facts). Rebuild: `prepare.py <source> WORK
run6/seeds-planned.json`.

**Run 7, trap novel 3** (`run7/book/`, 14 chapters, 9k words, 67 entries; written after
the generic changes, without reading the steps). Blind grader, the story-order entry
counted as one: **55 found, 9 partial, 3 missed**; story order 76 of 76 pairs (the key's
chapter list first put chapter 12 before 13 and 14, against its own text; corrected after
the run, as the grader had read it). Knowledge
7 of 11, threads 5 of 10: the records were there, but the story pass did not report them
as issues (knowledge noted as foreseen or already known) or marked a thread closed when
it was only mentioned again. The grader also counted 30 per-chapter oddities from
`structure/` as false alarms; the writer-facing list (`story.json` issues) had 1 extra
issue, a real one.

After run 7, story-step was told not to explain away knowledge a character cannot have
yet, to check how a message reaches someone, to close a thread only with a scene
that shows it done, and to count a greeting, letter or question with no answer as a thread. Run 7's numbers above are from before this change; it is now tuned on.

**Run 8, trap novel 4** (`run8/book/`, 9 chapters, 7k words, 35 scored entries, 4 of
them traps, plus the story-order entry scored as pairs; written by an independent model that never read the steps, after the change).
Structure step and story step only (no claims or sweep, so its one planted factual
contradiction was found from the structure records). Blind grader: **30 found, 1
partial, 0 missed, 0 traps flagged, 2 false alarms**; story order 36 of 36. Knowledge 9
of 10 (plus 1 partial), threads 10 of 10. Caveat: the author planted cases on purpose and
in few words, so they may be easier than a real writer's slips.

**Several questions in one call:** `ix.py WORK batch "who NAME" "story issues knowledge"`
answers each question in its own block under its own size limit; a failing question
gives an error in its block and the others still answer. The likely questions
(who is X, what is wrong, story order, open threads, themes) are answered once at index
time (portraits, story.json, reading.md) and served by code, with no model call.

## Run 9: relations and facts said in passing, held out (2026-12-28)

Two generic changes after run 6, made before this book was chosen:
- `meta.py dossiers`: a claim whose subject is a relation ("the wife of X", "the mother
  of X") also goes to X's dossier, marked `(sobre: ...)`, so it meets X's own facts. X is
  found by a full name, or by one word of a name that only one entity carries.
- `claims-step.md`: facts said in passing (a detail inside an action, a relation that
  implies a fact about someone else) are claims like any other.

**La Puchera** (Pereda 1889, 31 chapters, 2,131 paragraphs, never used before). 20
contradictions and 3 traps planted by an independent examiner (`run9/seeds-planned.json`,
`run9/examiner-notes.md`). Sweep (`run9/sweep-flags.json`, `run9/score.json`): **15 of
20 found, 0 traps flagged, 1 false alarm**. Of the 3 unplanted flags, 2 are real slips of
the original text and 1 is false (grandchildren that can come from a married sister). Maximina was 12 of 20, La Montálvez 7 of 20.
Misses: 2 knowledge seeds (who knows what when: the sweep compares facts, not knowledge;
structure-step and story-step check that, and were not run on this book), 1 look the
sweep attributed to another character, 1 name of a minor relative, 1 kinship event.
Rebuild: `prepare.py <utf-8 source> WORK run9/seeds-planned.json`.

The whole path ("find every error": code checks, structure step per chapter, sweep, story
step) on the same book, blind grader (`run9/story-score.json`) on the writer-facing list
(`run9/story.json` issues, 37): **18 of 20 planted contradictions found, 0 traps flagged**;
of the 19 other issues, 11 real (slips of the original, name spellings), 3 arguable (minor
threads a finished novel leaves open) and 5 false alarms (a deliberate fantasy, a thread
closed nearby, a footnote, an index entry). The 2 misses are a look the sweep attributed
to another character and the name of a minor relative. `checks.py` now skips markup that
repeats through a book (`[Ilustración]`), footnote marks, bare chapter numerals and plurals.

## Run 10: a second held-out book for the full path (2026-12-28)

**El señorito Octavio** (Palacio Valdés 1881, 17 chapters, 1,298 paragraphs, about 68k
words, never used before). 20 contradictions and 3 traps planted by an independent
examiner (`run10/seeds-planned.json`, `run10/examiner-notes.md`); same prompts as run 9.

- Sweep (`run10/sweep-flags.json`, `run10/score.json`): **15 of 20, 0 traps, 0 false
  alarms**; the 2 unplanted flags are 1 real slip of the original and 1 arguable. Same as
  La Puchera. Misses: 2 knowledge, 2 events, 1 object.
- Full path, held out (`run10/story.json`, `run10/story-score.json`, blind grader):
  **15 of 20, 0 traps**; of the 17 other issues, 2 real, 6 arguable, 9 false. Run 9's
  18 of 20 is **not** confirmed. Misses: 1 knowledge, 1 event, 1 object, and 2 (a count,
  an age) that the sweep had found and story-step dropped.

Fixes, generic, after looking at these misses (so the numbers below are not held out):
story-step now keeps every sweep flag as an issue unless quoted paragraphs show the facts
agree, and no longer counts real people, foreign words or passing requests as names or
threads; `prepare.py` stops at the end of the Project Gutenberg text (its licence gave
false notes). Re-run of story-step only:

| Book | Full path before | After | Other issues before (real / arguable / false) | After |
|------|------------------|-------|-----------------------------------------------|-------|
| El señorito Octavio (`run10/story-v2.json`, `story-score-v2.json`) | 15/20 | 15/20 + 1 partial | 2 / 6 / 9 | 2 / 4 / 8 |
| La Puchera (`run9/story-v2.json`, `story-score-v2.json`) | 18/20 | 18/20 | 11 / 3 / 5 | 4 / 1 / 6 |

The dropped sweep flags came back, but two other seeds moved the other way: one call of
the large model varies by a seed or two, so one run per book cannot tell 15 from 17. What
stays missed on both books is the same kind: knowledge (who knows what, and when), events
told twice, small objects. Fewer issues overall on La Puchera came with fewer real extras.
Rebuild: `prepare.py <utf-8 source> WORK run10/seeds-planned.json`. Known artifact: trap
T03 was anchored on a letter's sign-off, so the planted sentence follows the unfinished
sign-off; issues about that join come from the insertion, not the original book. Anchor
seeds in a body paragraph.

## Runs 11 and 12: generic fixes, a book the model does not know, a new trap novel

Generic changes after the run 10 misses (each is code or a placeholder-only prompt line):

- **One small-model call per chapter** does claims and structure together (half the calls).
- **Mention links** (`meta.py`): a claim also goes to the dossier of every entity named in
  its text ("X killed Y" reaches Y), not only its subject's.
- **Same-detail dossier** (`mismo-detalle.md`): rare words shared by claims of different
  entities in different chapters (one object told twice under two owners).
- **Structure records** `secrets` (who saw it), `states` (dies, leaves, breaks) and
  `recalls` (a retelling of an earlier scene); story-step checks each.
- **Pairs by code** (`meta.py WORK pairs` → `pairs.md`): for each state, the later
  paragraphs naming that entity; for each secret, later paragraphs sharing its rare words;
  for each recall, the earlier ones. Story-step judges pairs instead of searching.
- `prepare.py` finds chapters in any language (roman or arabic, with or without a word),
  drops tables of contents and keeps a book's parts; `ix.py search` takes a start paragraph.
- story-step leaves out what it checked and found consistent, and checks two characters
  with one name before calling it an error.

Run 11, **The Heiress of McGregor** (Lucy Ellen Guernsey, 1875; English, 22 chapters,
2,358 paragraphs). Chosen because the model could not answer a self-quiz on it.
Independent examiner: 20 seeds, 3 traps, a wider mix of kinds (knowledge, reappearance,
retelling, trait, minor relative's name). Cost: 288 entities, 25 sweep batches (766k
characters of dossiers). Sweep: 13/20, 0 traps. Full path, blind grader:

| Story step | Found | Traps | Other issues (real / arguable / false) |
|------------|-------|-------|----------------------------------------|
| v1 (`story-v1.json`, `story-score-v1.json`) | 15/20 | 1 | 17 / 12 / 12 |
| v2, with `pairs.md` (`story-v2.json`, `story-score-v2.json`) | 15/20 | 0 | 17 / 8 / 5 |

v2 found the reappearance after a death (through a pair) and lost one other seed
(variance). Still missed: a secret known by someone who was not there, a retelling, a
trait reversed, a minor relative's name. The 17 real extras are slips of the 1875 text.

Run 12, **trap novel 5** (Spanish, 14 chapters, 19k words), written blind by another
model with its key: 18 errors, 6 traps (`run12/key.json`). 108 entities, 11 batches.

| Story step | Found | Traps | Other issues (real / arguable / false) |
|------------|-------|-------|----------------------------------------|
| v1 | 18/18 | 1 | 4 / 7 / 1 |
| v2 | 18/18 | 1 | 1 / 4 / 1 |

The flagged trap is two characters who share a first name; the story-step line about it
was added after v2 and is not yet measured.

Launch prompts used for runs 11 and 12 (placeholders `__W__` work dir, `__N__` chapter,
`__I__` batch): `launch/chapter-call.txt` (small model, claims + structure),
`launch/sweep-call.txt` (large model, one batch). Order: `prepare.py` → chapter calls →
`meta.py WORK cast` → resolve-step → `meta.py WORK dossiers` and `checks.py` → sweep calls
→ `meta.py WORK pairs` → story-step.

## Chain update: redo only what an edit touches (`update.py`)

Each layer is built from the one below, and `index-state.json` records the hashes each
product was built from. After an edit: `update.py WORK plan` lists the stale chapter calls;
redo them; `attach` joins new cast names to the one entity that already holds that name
(the rest go to the resolve step); `meta.py WORK dossiers` rebuilds dossiers (code);
`delta` writes, per changed entity, the new claims, the old claims that share a word with
them, and those pairs as "same topic" groups, and drops old flags on the changed chapters;
the sweep runs on `WORK/delta`; `merge` adds its new flags; `meta.py WORK pairs` and
`checks.py WORK` are rerun (code, cheap); `commit` records the hashes. A deleted chapter is
listed under `deleted`: its flags are dropped and the story step reruns.

Test on trap novel 5, one chapter edited (a sentence added): 1 chapter call; 3 of 14 new
names attached by code; sweep on 36k characters in 2 calls instead of 295k in 11 (8 times
less). The planted error the edit removed and re-added on that chapter was found again.
Two fixes came from this test: the delta first matched only words of 5+ letters and lost a
pair on a 4-letter word; without explicit "same topic" groups the sweep missed a pair it
had in the rows. Not yet: a delta resolve call for new names (they stay unresolved), a
delta story pass (it reruns whole, one call), and chapters whose paragraphs were renumbered.
The added sentence itself was not found: the chapter call gave it to the wrong character,
the known extraction weakness, not a chain-update loss.

## Runs 13–15: Portuguese, French (and Italian prepared)

Books chosen by a separate agent that first quizzed itself on details (at most 1 of 5
right): *A flor secca* (Pinheiro Chagas, Portuguese, 1866; 22 chapters, 44k words),
*La meilleure part* (Tinseau, French, 1880s; 31 chapters, 43k words), *Capelli biondi*
(Farina, Italian, 1876; 39 chapters, 2,561 paragraphs): run after the knowledge fix below. Each
seeded blind by an independent examiner: 20 errors, 3 traps, with the new kind mix.
Prompts unchanged since run 12 (held out).

| Book | Sweep | Full path v1 | Full path v2 | Traps | Extras v2 (real / arguable / false) |
|------|-------|--------------|--------------|-------|-------------------------------------|
| Portuguese (`run13/`) | 13/20 | 14/20 | 15/20 | 0 | 7 / 3 / 2 |
| French (`run15/`) | 12/20 | 12/20 | 11/20 | 0 | 6 / 2 / 1 |

Found while running them (generic fixes, not held out):
- The small model wrote structure summaries in English for books in other languages (64%
  of knowledge records in the French book), so code could not find their words in the
  text. Pairs now take the rare words of the record's own paragraph as well (any language),
  and structure-step asks for the book's language and words in every value. Re-run of the
  Portuguese structure still came out about half in English: the paragraph words are what
  makes the pairs work.
- Pairs now include `knows` / `acts on` records: the earlier passages about that fact.
- v2 = these pairs. The change is within one run's variance (+1, −1): knowledge (who knows
  what) is still the most missed kind (1 of 5 and 3 of 9 misses), then objects and places.
Cost: 94 and 172 entities, 10 and 14 sweep batches (336k and 529k characters).

## Knowledge ledgers: who knows what, and how they learnt it

The most missed kind was knowledge: a character asks for, refers to or denies a fact told
in a scene where they were not, or told to them earlier. Code cannot judge that, but it
can lay out each person's track. `meta.py WORK ledgers` writes one ledger per person
(`ledgers/<id>.md`, in book order: chapters where present, what they say with its quote,
what they learn / know / act on, secrets they saw), skipping walk-on parts, and batches
them (`ledger-batches.json`). `knowledge-step.md` (one Sonnet call per batch,
`launch/knowledge-call.txt`) checks each line: could they know it, do they ignore what
they were told, do they know it too early; it searches the book for where the fact first
appears. Flags go to `knowledge/kN.json`; the story step takes them like sweep flags.
Language-proof: ledgers are built from the ids and quotes, never from matched words.

A code-only attempt first (pair each spoken paragraph with earlier ones that share rare
words, with the names near each) found 1 of 6 knowledge seeds in the Portuguese and
French books and made 130+ pairs a book: dropped.

| Book | Knowledge seeds missed before | Found by ledgers | False flags | Cost |
|------|------|------|------|------|
| Portuguese (`run13/knowledge/`) | 1 of 3 (v2) | 2 of 3 (the missed one not) | 0 | 4 calls, 109k chars |
| French (`run15/knowledge/`) | 3 of 3 (v2) | 2 of 3 (+1 object seed) | 0 | 5 calls, 132k chars |

Not re-run through the story step: pt/fr totals with ledger flags added would be 15 and
14 of 20 (sweep and story flags unchanged).

**Italian (`run14/`), held out, full path with ledgers**: sweep 12/20 (missed all 3
knowledge seeds); ledgers found 2 of them (+1 kinship seed), 0 false; full path
(story step with sweep and ledger flags, blind grader `run14/story-score.json`):
**16/20, 0 traps**, extras 5 real / 2 arguable / 2 false. Knowledge 3/3; missed: one
event, two traits, one name. Cost: 160 entities, 11 sweep + 5 ledger batches.

## Traits, names, events: the sweep looked, but not at words (round 6)

The misses left after the knowledge ledgers (13 across the Portuguese, French and Italian
books: traits, names, events, objects, places) were traced one by one. In almost every case
both claims were extracted, and often they sat in the same dossier, even in the same "same
topic" group; the sweep compared numbers and ages but passed over words. Twice the sweep
had found the error and the story step dropped the flag.

Fixes (generic, placeholders only):
- `sweep-step.md` now names the kinds it was missing: habits and traits ("always",
  "never"), who did something, two names for one role or relation, what a thing is made of
  or its kind, how someone arrived (vehicle, weather, state), where a place is.
- The story step lists any flag it drops under `dismissed`, with quotes; `final.py` builds
  the writer's list and adds back every flag neither reported nor dismissed.

| Book | Sweep before → after | Full path before → after (blind grader) | Traps | Extras after (real / arguable / false) |
|------|------|------|------|------|
| Italian (`run14/`) | 12 → 15 | 16 → **19/20** (`story-score-v3.json`) | 0 | 4 / 4 / 1 |
| French (`run15/`) | 12 → 15 | 11 → **16/20** (`story-score-v3.json`) | 0 | 5 / 3 / 1 |

Same cost (one sweep, one story call). These two books were used to find the fix, so they
are no longer held out: a new book is the clean check. Tried and dropped: a second sweep
over differently cut dossiers (+1 seed for 50% more calls), and code-matched candidate
pairs (covered 4 to 7 of 20 seeds).

## Run 16: German, held out (clean check of round 6)

*Die Schwestern Hellwege* (Gysae, German, 1923; 36 chapters, 1,856 paragraphs, about 51k
words), picked by an agent that first quizzed itself (1 of 5 right); 20 errors and 3 traps
planted blind by an independent examiner. Every prompt as merged in round 6, untouched.

| Step | Result |
|------|--------|
| Sweep (12 calls) | 14/20, 0 traps, 0 unplanted |
| + knowledge ledgers (3 calls) | 15/20 |
| Full path, `final.json`, blind grader (`run16/story-score.json`) | **16/20, 0 traps**, extras 2 real / 1 arguable / **0 false** |

Missed: one knowledge (who saw a scene), one object (a desk's wood), one trait (a habit with
windows), one place (two resort towns). Held-out full-path scores so far: 15 (pt), 11 (fr),
16 (it, before round 6), 16 (de, after): round 6 is within the ±2 of one run on a new
book; its clear gain is precision (0 false alarms here).

Found while running it: `checks.py` took every capitalised word for a name, and German
capitalises nouns: 342 false "name spelling" items. Now a name must be a word of exactly
one person's or place's name in `resolution.json` (a word in several names is a title):
10 left, all dismissed with quotes by the story step.

## What does the Index store, and how much of it? (round 7)

A claim is one checkable fact with its paragraph, subject, kind, quote and speaker; who-saw-what
is the same shape (`knowledge` claims and the structure step's `knows/sees/learns`). The
question was not the shape but the coverage, so it was measured instead of guessed:

1. **Coverage audit** (`run16/dense/audit/`): 40 random paragraphs of the German book; a
   strong model lists every atomic checkable fact (free kind labels); a blind grader marks
   which ones the stored claims cover. The layer-1 call (claims + structure together) kept
   **23–29 %** of 343 facts. Missing most: looks, events, opinions, habits, object states.
2. **Dense prompt** (`claims-step-dense.md`: sentence by sentence, "would a contradiction of
   any word here be caught?", free kinds, perception verbs): on 4 chapters coverage
   **23 % → 89 %** (34 → 130 of 146); the grader counted 0 wrong claims, review found at least 2 it missed (an opinion stated without its speaker, a relation reversed); claims-only with the old prompt: 38 %.
3. **Whole book re-indexed dense**: 6,411 claims (was 1,577), dossiers 1.33 M chars (was
   350 k). One-call dossiers of 150 k chars made the sweep skim (13/20), so `meta.py` now
   splits a dossier over `BATCH` by kind of fact (looks with looks, habits with habits…),
   then by book order; "same detail" files split the same way.
4. **Result** (blind grader): full path **16/20, 0 traps**, extras 2 real / 2 arguable /
   1 false — the same score as sparse, with different misses. Dense found the two facts
   sparse never stored (a desk's wood, a window habit) and lost two name changes (a child's
   and an aunt's first name), which the bigger cast split apart. Cost: about 4× the sweep calls
   (51 vs 12) and 2× the layer-1 calls.

Reading: storage was a real gap (seven tenths of the facts were not kept), but filling it
moves the bottleneck to comparison and to the cast. Dense is not the default yet; next is
to keep dense claims and make comparison cheaper (code groups same subject + same kind +
shared attribute word) and to catch one role with two names in code.

## Round 8: cheaper comparison, a Dutch held-out book, slots

**Cheaper sweep on dense claims (German, run 16 dense).** Two tries, both dropped:
- *Code-only grouping* (claims of one subject sharing a rare word, any chapter): both sides of
  9 of 20 planted errors land in one group (sparse claims: 5). Not enough alone.
- *Small model for the sweep* (same 58 batches, Haiku instead of Sonnet,
  `run16/dense/sweep-haiku-flags.json`): **11/20, 1 trap, 28 unplanted flags**, against
  13/20, 0 traps, 1 unplanted with Sonnet. The sweep needs the larger model.

**Run 17: Dutch, held out.** *Bogoriana* (Annie Foore, about 1890; 41 chapters, 2,835
paragraphs, 106k words), picked after a self-quiz (1 of 5 right). An independent
examiner planted 20 errors and 3 traps. The pipeline was the merged default (sparse claims
and structure, resolve, sweep, knowledge, story), with no prompt changed.

| Step | Result |
|------|--------|
| Sweep (34 calls) | 13/20, 2 traps, 4 unplanted |
| + knowledge (7 calls) | 14/20 |
| Full path, `final.json`, blind grader (`run17/story-score.json`) | **14/20, 0 traps**, extras 8 real / 2 arguable / 2 false |

The story step dropped both traps. Missed: one knowledge (who was told a conversation),
two objects (who owned a pet, what a portrait was made of), one minor relative's name, and
one count of years and months. These are the same kinds of miss as on the earlier books.
A sixth seed (a landscape) was flagged by the sweep, but the story step dismissed it with
quoted evidence. `final.py` first missed those single quotes and added the flag back, which
scored 15/20; with the quote check fixed, the result is 14/20.

The answer key was in the work folder: `prepare.py` writes `seeds.json` next to the book.
The first story-step agent opened it and said so, and its run was thrown away and re-run.
Earlier runs had the key in the same place. Their agents were told which files to read, and
none reported opening it, but this cannot be proved. Keys now live outside the work folder,
and `score_contra.py` needs them copied in only while it scores.

**Slots: subject · attribute · value** (`slot-step.md`, `slots.py`, `slot-judge-step.md`).
The writer asked whether comparison should go by person, by "eyes" or by colour. The answer
tried here is by person plus attribute.
1. A small model turns each chapter's claims into slots: ("portrait of X", material,
   "pencil"), (Y, spouse_name, "Z"). It uses a fixed list of English attribute keys, and
   the thing a fact is about becomes the subject.
2. Code resolves subjects through `resolution.json` and groups slots by entity and
   attribute family. It keeps only the groups whose values differ across chapters.
3. A large model judges only those groups.

Results on run 17:
- **Code:** 3,821 claims became about 4,000 slots in 10 small-model calls. Grouped by
  exact attribute, both sides of 9 errors fall in one group; by attribute family, 10. The
  candidate groups hold 300k chars, a third of the dossiers.
- **Judge (11 calls):** **8/20, 0 traps, 0 unplanted flags**, the most precise pass so
  far. Together with sweep and knowledge it makes 15/20 before the story step; one seed (a
  husband's name) is found only by slots.

Why it misses:
- The two sides get different attributes (engaged_to against duration).
- A date ends up under the place where the event happened instead of under the event.
- A claim on one side never stored the value at all.
- The judge passed over 3 groups that held both sides.

Two follow-ups on the same book:
- **Event and speech frames** (`frame-step.md`, `frames.py`). Each event becomes who · act
  · what · to whom · where · when · how, and each speech becomes who · to whom · type ·
  words; 2,013 frames came out of 10 small-model calls. Code then groups the frames that
  share the same two participants. These groups catch both sides of only 1 seed: most
  misses are states, not events. Frames are kept for the knowledge chain (who told whom
  what), which is not built yet.
- **All slots of one entity in one group** (`slots.py WORK entity`). This works as a
  compact dossier: 354k chars against 912k for the dossiers. Both sides of **18 of 20**
  seeds fall in one group, so after storage and grouping the candidates are nearly
  complete. The judge, though, found only 8/20 (15 calls, 0 traps, 2 unplanted flags).

So the bottleneck is now the judgment, not storage or grouping. The sweep, which reads the
full dossiers with quotes, finds 13. Slots stay a cheap, precise extra pass; they do not
replace the sweep. Next: smaller judge batches, and have code order the lines of each group
by attribute so that likely clashes sit side by side.

## Round 9: a phenomena catalogue and implicit facts

How to find every device a book uses to state a fact: `phenomena/README.md`. A strong model
lists every stated and implied fact in 40 random passages (951 facts), each with a device
label; a blind grader checks each against the stored index. The sparse layer missed 59 %
(implicit 67 %). The dense prompt with an implicit section (`claims-step-implicit.md`,
inferred facts marked) cuts that to 23 % (implicit 38 %). Causes, ellipsis and
rhetorical questions stay the hardest for the small model; the large model on 4 chapters
misses 7 % (implicit 15 %).

## Round 10: linguistics for the gaps, and upper layers

The writer asked to apply known linguistic techniques and to think of the Index as layers:
direct facts at the bottom; scenes, arcs, rhythm and tone above, computed ahead so that
advice is cheap.

**Discourse relations and event status** (`discourse-step.md`, after the Penn Discourse
Treebank and FactBank). One small-model call per chapter lists the links between facts
(cause, purpose, condition, contrast, concession, time order, reaction, evidence, motive),
stated or implicit. It also gives each event whose reality is not plain a status (dream,
plan, wish, lie, belief, rumour, memory, hypothetical, negated…) and a holder. On the 4
hardest chapters of the phenomena audit (411 facts, `run18/discourse/`, same blind grader):

| Stored | Missing, all | Missing, implicit | Missing, implication devices |
|--------|--------------|-------------------|------------------------------|
| small model, implicit claims | 21 % | 41 % | 46 % |
| + discourse pass (small model) | 12 % | 25 % | 21 % |
| large model, implicit claims | 7 % | 15 % | 15 % |

Two small-model passes get most of the way to one large-model pass. Event status is
stored but not yet measured: it needs trap passages (a dream or a lie later contradicted).

**Scene layer** (`scene-step.md`, after Swain, McKee and Genette). One small-model call per
chapter splits it into scenes and records mode (scene, summary, sequel, description,
letter, dream, flashback), point of view, time, place, people present, summary, goal,
conflict, outcome ("yes", "no", "yes, but", "no, and"), value shift, tension 1–5, pace,
tone, emotions, turning point, and questions opened and closed. German book: 36 calls,
271 scenes (`run18/scenes/`).

**Code over scenes** (`layers.py` → `layers.json`, `profile.md`, no model call). Per scene,
chapter and book: words, sentence length and spread, words per paragraph, share of
dialogue, questions and exclamations, tension curve, point-of-view and tone counts. Craft
signals with their scenes: flat scenes (no outcome, no value shift), monotony (4+ scenes at
the same tension and pace), long calm (6+ calm scenes without a turning point), characters
absent for 8+ chapters. The signals are for judgment: in a quiet novel, long calm can be
the intent.

**Hard questions by layer** (`run18/exam/`). An examiner with the whole book wrote 24
questions, 4 per level: L1 fact, L2 link (cause, motive, who knew), L3 scene (goal,
conflict, change, pace, tone), L4 arc, L5 book (theme, structure, rhythm, tension peaks),
L6 craft advice. Three answerers, one blind grader (0–2 each, max 8 per level):

| Sources | L1 | L2 | L3 | L4 | L5 | L6 | Total /48 |
|---------|----|----|----|----|----|----|-----------|
| Index, lower layers (claims, structure, story) | 8 | 6 | 6 | 7 | 7 | 7 | 41 |
| Index + scene layer + profile | 8 | 7 | 8 | 8 | 7 | 8 | **46** |
| Whole book | 8 | 8 | 8 | 8 | 8 | 7 | 47 |

The scene layer closes the scene and arc questions (L3 6 → 8, L4 7 → 8) and the craft
advice (L6). The remaining gap is one cause (L2) and one theme (L5). This book is short
(51k words), so the whole book fits a model's context; the Index's advantage grows with
length and with each question asked. Here the answerers browsed the stored files freely;
a fixed small package per question is the next measurement.

**Answers from a small package** (`ask.py`, `plan-step.md`). The answerers above browsed
the stored files freely. A question should instead get a small package. Two ways were
tried, with all four answer sets graded together, blind (`grades16c.json`):

| Sources | L1 | L2 | L3 | L4 | L5 | L6 | Total /48 |
|---------|----|----|----|----|----|----|-----------|
| Index + scene layer, free browsing | 8 | 8 | 8 | 8 | 7 | 8 | 47 |
| Package by code only (names, chapters, cue words; ≤ 16k chars) | 5 | 4 | 8 | 4 | 3 | 5 | 29 |
| Package from a small-model plan (map → chapters, people, keywords in the book's language; ≤ 22k chars) | 6 | 3 | 5 | 4 | 5 | 6 | 29 |
| Whole book | 8 | 8 | 8 | 8 | 8 | 8 | 48 |

A one-shot package loses a third of the points. The free-browsing answerer looked things
up in several steps: it read the profile, then the scenes of a chapter, then grepped the
claims for a detail it had just learned the name of. That loop is what the question needs.
So question time should be a short loop over the Index (map → fetch → read → fetch again),
with a cap on steps, rather than one package. A second grader moved one set by 4 points,
so differences under ~4 are noise.

**A short loop over the Index** (`look.py`). Question time as tools a model calls: `map`,
`chapter cNN`, `person NAME`, `knowledge NAME`, `grep WORD…`, `why WORD…` (discourse
relations), `status WORD…` (event status), `profile`, `issues`; at most 8 calls per
question, each output ≤ 6,000 chars and logged (`run18/exam/look*-log.jsonl`). Graded
blind with the whole-book answers (`grades16e.json`):

| Sources | L1 | L2 | L3 | L4 | L5 | L6 | Total /48 | Read per question |
|---------|----|----|----|----|----|----|-----------|-------------------|
| Loop, no `why` | 8 | 5 | 7 | 7 | 7 | 8 | 42 | ~19k chars |
| Loop + `why`/`status` (discourse on all 36 chapters) | 8 | 7 | 7 | 6 | 7 | 8 | 43 | ~10k chars |
| Whole book | 8 | 8 | 8 | 8 | 8 | 8 | 48 | ~330k chars |

The loop reads 3–6 % of the book per question and keeps ~90 % of the score. `why` lifts
the cause questions (L2 5 → 7) and halves what is read. Misses left: a trigger told in
one line of dialogue, a pace judged from the prose itself, and one character's final view
of the book's theme. Some discourse relations came out in English for a German book;
`why` searches then miss them (the prompt says "language of the book"; enforce it in code).

**Event status on a trap text** (`run18/factuality/`). Another model wrote two original
chapters (Spanish, 3.9k words) hiding 14 events whose reality is not plain (2 dreams, 2
lies, 2 plans, 2 wishes, a rumour, a hypothetical, a false belief, a negated event, a
memory, a story told by a character), 3 real contradictions and 4 apparent ones (one side a
dream, a lie, a rumour or a false belief). Small model for claims and discourse; large
model for the contradiction check.
- Status: 12 of 14 events got the right status. Both lies were missed (stored as a
  question and as a future event): a lie is only visible when a later passage exposes it,
  which a one-chapter pass cannot see. That needs a cross-chapter step: when a later fact
  contradicts what a character said, mark the earlier line as a lie.
- Contradictions: 3/3 real found and 0/4 apparent flagged, both with claims only and with
  claims + status. The implicit claims prompt already records who says or believes what,
  which is enough here. The test is too easy to show a difference; harder traps next
  (a dream told without any hint until much later, a lie never exposed in words).
- Again, part of the discourse output came out in English for a non-English book.

**Motifs by code** (`motifs.py`, no model). Chapter keywords by TF-IDF, recurring images by
residual IDF (Church & Gale: words in fewer chapters than their count predicts), and echoes
(words in the first and last tenth of the book, rare in between). Stopwords are the book's
own 150 most frequent words, so it works in any language. On the German book the echoes
list finds the caterpillar episode recalled at the end and "Schönheit" framing the book,
both in the exam's reference answer for the opening/ending question; the motif list is
noisier (verbs of motion, pronoun forms) and needs lemmas or a small-model filter to be
useful as a layer. Output: `run18/motifs.md`.

**Lie step** (`lie-step.md`, Haiku, once per book). The trap test showed lies are invisible to
a one-chapter pass. One call over the stored claims and statuses of all chapters marks a
character's words as `lie`, `false belief` or `unclear` when a stored fact shows them false.
On the trap text: both lies found (each with the paragraph that exposes it), the false
belief found, 1 false alarm (a character's account that is only loosely true). The first
version also marked a real contradiction between two narrated facts as "unclear", which
would have hidden an error; the prompt now says narration is never a lie, and the second run
kept that contradiction out. Results: `run18/factuality/lies-v1.json`, `lies-v2.json`.

**Language check** (`langcheck.py`, code). Flags stored text fields whose words are mostly
outside the book's own vocabulary (words used 3+ times), so it needs no language list. German
book: discourse 7 %, structure 8 % in English (re-run), scenes 0 %; Spanish trap text:
discourse 48 % in English. Small models drift to English on non-English books often enough
that every step's output should pass this check before it is stored, with a re-run of the
flagged chapters.

**Naming the language.** The step prompts already say "write in the language of the book",
yet the small model wrote 48 % of one Spanish chapter's discourse in English. Adding one line
that names the language ("the book is in Spanish; every text field in Spanish") brought it to
0 % (`run18/factuality/lang/`), and 0/282 fields on two more chapters. The runner should detect
the book's language once (or ask at setup) and name it in every step call; `langcheck.py`
stays as the guard.

**Hard traps** (`run18/factuality-hard/`). Another model wrote two new chapters (Spanish)
with cases a careless index gets wrong: 2 lies nobody calls lies (only narration in the other
chapter shows them false), a dream with no hint except that a dead woman talks, a character
knowing something he could not know yet, 3 real contradictions said in passing (an age, a
day, who was present), and 3 apparent ones (a forgetful old man, "I've told you a thousand
times", irony). Small model for claims, discourse and the lie step; large model for the
final check (reads only the stored index).
- Real errors: 3/3 contradictions and 1/1 knowledge error found; 0/3 apparent flagged.
- Lies: 2/2 found with the paragraph that shows them false. The lie step also marked three
  white lies the key did not list (a daughter shielding her forgetful father), which the text
  supports, and the old man's slips as false beliefs. No wrong lie.
- Dream: the small discourse pass stored it as a "belief"; the large-model check found it
  (a dead woman cannot talk). The lie step now also enters narrated events that stored facts
  make impossible (a dead person acting, a destroyed thing used) as `unreal`; with that line
  the small model found the dream too (`lies-unreal.json`), and kept "a thousand times" as
  unclear rather than a lie.

### Run 19: the question loop on a second book (French, held out)

Same method as run 18 on *La meilleure part* (31 chapters, 45k words): scene and discourse
layers by the small model, now four calls of eight chapters each with the book's language
named (0 % of 3,600 text fields in another language); a new exam of 24 hard questions (L1–L6)
written by another model that read the book; two answer sets, graded blind against the key.

| Sources | Score /48 | Read per question |
|--|--|--|
| Whole book | 48 | ~283k chars |
| `look.py` loop over the index | 43 | ~11k chars (~4 %) |

Per level the loop lost points only on fine details and secondary points (L1 6/8, L4 6/8,
L5 7/8); links, scenes and craft advice were 8/8. Same gap as the German book (43 vs 47–48),
so the result holds on a second book and language. The lost points are omissions, not
errors: the loop stopped before reaching a detail the index has. Next: a "check the
reference list" step (each answer lists what it did not look up), or a larger call budget
for L1/L4. Files: `run19/` (exam key next to the results, never in a work folder during the run).

One overrun: Q11 used 9 calls, one over the budget of 8 (`run19/look-log.jsonl`); it scored
2/2. Scored as 1/2 the loop would be 42/48; the conclusion does not change.

**Errors in the small model's layers (found by review).** An outside review of `run19/discourse`
and `run19/scenes` found about 40 wrong records out of ~3,600 fields (~1 %). The files are kept
exactly as produced, because the scores above were measured on them. The errors share a few
patterns, worth a fix in the step prompts or a code check:

| Pattern | Example (placeholders) | Count |
|--|--|--|
| `a`/`b` swapped in cause, purpose, condition | "A so that B" stored as "B so that A" | ~20 |
| Wrong subject in a status event | holder X says "I will…", event names Y | ~7 |
| Hypothetical, plan or wish stored as done | "X could have called" → "X called" | ~6 |
| Scene question left open after the scene answers it | `open` instead of `closed` | 2 |
| Paragraph outside every scene span | gap between two scenes | 1 |

Code fixes made here: `layers.py` now counts a short name as the one longer name that starts
with it (and drops notes in brackets), so main characters are no longer reported "absent";
the outcome list in `profile.md` counts only the outcome kind, so the chapter table and the
signals fit in what `look.py profile` returns (6k chars). `run19/profile.md` is regenerated;
`run18/profile.md` was made before these fixes.

**Fix for swapped relations: a reading per type** (`run19/direction/`). `discourse-step.md` now
gives each relation type a reading ("a, so b"; "a, in order that b"; "if a, then b") and asks
the model to say it before writing and swap a and b if it reads false. Tested on the five
French chapters with the most review findings: small model, new prompt vs the run 19 output,
one blind judge (larger model, chapter text) on every cause, purpose and condition relation
and every status entry, ids shuffled across both versions.

| Records | Old prompt ok | New prompt ok |
|--|--|--|
| Relations (cause, purpose, condition) | 54/72 (75 %) | 78/83 (94 %) |
| Status entries | 61/84 (73 %) | 25/77 (32 %) |

The tested prompt also had a status rule (keep the holder's subject and the "could", "if",
"no" inside the event). It backfired: the model wrote bare statements ("X goes home") and
left the modality to the label, which the judge marked as stated as done (49 of 77). The
status rule was replaced; the relation reading is kept. One seed, one judge: a direction
signal, not a precise rate.

Second status rule (`run19/direction/status/`): "write the event as a sentence that stays true
read alone, with the holder and the verb of wishing, planning, fearing, doubting inside it,
never the bare event". Same five chapters, status only, judged blind mixed with the old output:

| Status entries | Old prompt | New prompt |
|--|--|--|
| Right | 54/84 (64 %) | 125/132 (95 %) |
| Stated as done | 22 | 2 |
| Wrong person | 3 | 2 |

More entries too (132 vs 84). Kept in `discourse-step.md`. The old prompt scores 73 % and
64 % under two judges: the ±9 points are judge variance, the gap is far larger.

Whole final prompt (both rules, both parts, `run19/direction/full/`), same five chapters,
third blind judge mixed with the old output:

| Records | Old prompt ok | Final prompt ok |
|--|--|--|
| Relations (cause, purpose, condition) | 54/72 (75 %) | 68/77 (88 %) |
| Status entries | 48/84 (57 %) | 76/93 (82 %) |

Both gains hold when the rules run together, smaller than in the separate tests (94 % and
95 %): one seed per test, so the true gain is likely between the two readings. Remaining
status misses are still mostly bare events (14 of 93).

**Self-check before answering** (`run19/exam/ans-look3.txt`). The answerer splits the question
into its parts and makes one more call for each part not yet backed by a paragraph id. Graded
blind side by side with the first loop: 45/48 vs 43/48 (L4 8 vs 6, L5 8 vs 7, L1 6 vs 7),
reading ~14k chars per question instead of ~11k. A small gain, inside the ±4 grader variance
seen before, so keep it as cheap and likely useful, not proven.

### Top layer: the whole book on one page (`book-step.md`)

First "fractal" upper layer: one small-model call reads only the layers below (profile,
scenes, story, issues; never the book) and writes `book.md`, about 12k characters: premise,
themes, character arcs, subplots with gaps, structure and time, pace and tension, tone,
motifs, craft notes. Test: the 12 arc, book and craft questions (L4–L6) of both exams,
answered from `book.md` plus the chapter map only (~18k chars for all twelve), graded blind
with the loop and the whole-book answers (`run18/top/`, `run19/top/`).

| Book | Top page only | Loop | Whole book |
|--|--|--|--|
| German (run 18) | 18/24 | 21/24 | 24/24 |
| French (run 19) | 14/24 | 23/24 | 23/24 |

The page alone gives partial answers, never empty ones: it names the right arcs and
stretches but loses the specific turns and images (and once confused two characters), and
its craft advice rests on index scores rather than evidence. So the top layer is a cheap
first answer and the starting point for the loop, not a replacement for it. Better pages
need the large model or more room per arc; worth testing as "start the loop from book.md".

**Loop that starts from the top page.** `look.py` got a `book [SECTION]` call, and the
answerer is told to start arc, book and craft questions there, then check the turns it names
with the other calls. German book, same 12 questions, graded blind against the earlier loop
and the whole book (`run18/top/grades16k.json`): loop + page 23/24, loop alone 21/24, whole
book 24/24, reading ~19k chars per question (the whole book is ~330k). The top page is worth
keeping: on its own it gives the outline, and as the first step of the loop it closes most of
the remaining gap on the hardest questions.

**Large model for the top page?** The French page rewritten by the large model
(`run19/top/book-sonnet.md`), same 12 questions from the page alone, graded blind with the
small-model page and the whole book: 17/24 vs 16/24 (whole book 24/24). No real gain: the
limit is how much a 12k-character page can hold about each arc, not who writes it. Keep the
small model for this layer and let the loop fetch the detail.

### Rhythm, tension, tone and voice from the upper layers (`run19/tone/`)

A new exam of 12 craft questions on the French book (3 each on pace, tension, tone, voice),
written by a larger model that read the whole book, with key points and evidence ids. Two
answer sets by the same larger model, graded blind (labels shuffled):

| Sources | Score /24 | Read per question |
|--|--|--|
| Whole book | 24 | ~283k chars |
| `look.py` loop, starting from `book` | 21 | ~13k chars (~5 %) |

Per kind: tone 6/6 for both; pace, tension and voice 5/6 for the loop. The three lost points:
- **Pace (dialogue share)**: `layers.py` counted 6 % dialogue for a book that is about half
  dialogue, because this edition marks speech with `--`. The answerer noticed the number looked
  wrong and said so. Fixed: the dialogue check now accepts `--`; the profile now says 53 %. Older
  profiles of books with the same mark (plain-text editions in Spanish and French) were
  undercounted too.
- **Tension peaks**: the loop named the main peak but missed two secondary ones; the scene
  layer has the tension numbers, so this is a search miss, not a missing fact.
- **Voice (free indirect style)**: needs quoted examples of the narrator slipping into a
  character's idiom. No layer keeps style samples, so the loop could only describe it in
  general. Next: a small "voice samples" layer (a few quoted sentences per voice device per
  chapter, chosen by the scene step).

Upper layers answer tone and most rhythm questions at ~5 % of the reading; style questions
need quoted samples stored below them.

### Typography per language (`typo.py`)

The dialogue bug above was one case of a general problem: each language and each edition
marks speech and sentences its own way (dash lines in Spanish, Portuguese, Italian and French
editions, written `--` in plain-text ones; « » for speech in French and Italian but for
quotes inside narration in Spanish; » « and „ “ in German and Dutch; ’ as an apostrophe in
l’, dell’, ’t; ¿ ¡ never ending a sentence; abbreviations such as Sr., Mme., z.B.). `typo.py`
holds these rules per language, guesses the language from common words, and gives
`is_dialogue` and `sentences`; `layers.py` now uses it. Code only, no model.

Test: paragraphs from seven books in seven languages, labelled "holds direct speech or not"
by a small model that saw only the text.

| Sample | Old check right | `typo.py` right |
|--|--|--|
| Tuning sample, random paragraphs (175) | 128 (73 %) | 170 (97 %) |
| Held-out sample, 30 random per book (210) | 157 (75 %) | 206 (98 %) |

The rules were adjusted once on the tuning sample (short cries like «Peccato!», a speech
that ends a paragraph after starting in an earlier one), then frozen before the held-out
sample was drawn. Largest gains: Spanish 8 → 30 of 30, French 12 → 30, Portuguese 22 → 30.
Language guessed right on all ten books tried. Files: `typo-test/`. `run18/profile.md` and
`run19/profile.md` regenerated with it.

### Voice samples layer (`voice-step.md`, `look.py voice`)

The style gap above, closed with a small layer: one small-model call per 8 chapters keeps
short exact quotes of how the book is told (free indirect, interior monologue, narrator
comment, irony, register shift, idiom, summary jump, image), each with paragraph id and
whose voice it is. On the French book: 183 samples in 4 calls, 182 quotes found verbatim in
the cited paragraph (code check). `look.py voice [DEVICE|NAME]` returns them.

The three voice questions of the craft exam, answered again with the new call and graded
blind next to the two earlier answer sets (`run19/tone/voice-rerun/`):

| Sources | Voice questions /6 | Read per question |
|--|--|--|
| Loop without voice samples | 4 | ~13k chars |
| Loop with voice samples | 6 | ~18k chars |
| Whole book | 6 | ~283k chars |

With it the craft exam would be 23/24 for the loop vs 24/24 for the whole book. The
answer prompt also now starts from `book SECTION` (a bare `book` only lists sections).

Held-out check on the German book (`run16/tone/`, `run16/voice/`): a new 12-question craft
exam written by a model that read the book, the three answer sets graded blind with shuffled
labels. Voice samples: 152 in 4 small-model calls, 149 found verbatim.

| Sources | Whole exam /24 | Voice questions /6 | Read per question |
|--|--|--|--|
| Loop without voice samples | 21 | 5 | ~23k chars |
| Loop with voice samples | 21 | 6 | ~16k chars |
| Whole book | 23 | 6 | whole book |

The voice gain holds (smaller: 5 → 6), and the loop reads less with the samples. The loop's
other losses are omitted examples (a stall in a summary chapter, a recurring image), the
same kind as on the French book.

## Detail layer: objects, habits, places, small ties (2026-12-29)

The misses left after round 8 were small physical facts: a desk's wood, a window kept open
or shut, a villa's town, who held an object, a husband's name. `detail-step.md` (small
model, 6 chapters per call) lists every such detail as a row `para | kind | subject |
attribute | value` (kinds: thing, holder, place, habit, relation, saw). `details.py` (code)
sorts the rows so rows about the same thing or person sit together (`WORK/details.md`) and
cuts the groups that span 2+ chapters into ~15k-char files (`details-multi-N.md`). A strong
model then judges the whole table once (`detail-judge-step.md`) and each group file
(`+ detail-judge-groups.md`).

Cost per book (~80-100k words): 12-13 small-model calls, then 1 + 3 strong calls on
70-85k chars. Rows: 971 (German), 1,159 (Dutch), 1,064 (Italian).

| Book | Both sides of a seed in the rows | Seeds found, details only | Before (full path) | Full path + details |
|--|--|--|--|--|
| German (run 16), not held out | 18/20 | 14/20, whole table only | 16/20 | 19/20 |
| Dutch (run 17), not held out | — | 10/20, whole table only | 14/20 | 16/20 |
| Italian (run 18, new, held out) | 16/20 | 11/20, 2 of 3 traps flagged as unsure | not run | — |

Not held out: the German and Dutch misses were known when `detail-step.md` was written,
and its examples (open/closed, kind of picture) echo two of them. Run 18 is a new book
(Farina, *Mio figlio!*, 1881, GITenberg 64810, 82k words, 70 chapters) with 20 seeds and 3
traps planted by an examiner who did not know the tool (`run18/examiner-call.txt`); the
detail prompts were fixed before it. One group-pass example list written after looking at
run 18's misses was thrown away; the scored run uses the neutral wording now in
`detail-judge-groups.md` (`run18/score.json`).

Run 18 by kind: object 2/3, habit 2/3, place 2/3, knowledge 1/3, event 1/2, minor names
1/2, numbers 1/3, kinship 1/1. The rows held both sides of 16 seeds, so the loss is in the
comparison: the two judge passes vary (the same prompt found 9, 10 and 12 seeds on three
runs) and their union is better than either. Of the 9 other flags, several are
inconsistencies already in the original (`run18/examiner-notes.md`: smoking, rooms,
ages). Knowledge ("who saw what") stays the weakest kind: a row says who saw something,
but not who was absent, so the judge cannot tell.

**Stable comparison: union, then verify.** The judge passes miss different seeds, so run 18
took the union of three clean passes (whole table, the table cut in 4 chunks, the group
pass: 28 distinct candidate pairs, 12 seeds and 2 traps among them) and gave it to one more
strong call that reads both paragraphs of each candidate in the book
(`detail-verify-step.md`: real / explained / wrong). Kept as real: **12 of 20 seeds, 0 of 3
traps, 0 false alarms**, plus 1 inconsistency already in the original (four rooms vs five).
The verifier dropped both traps (a hair dye the text explains, a dream) and 6 misreadings
(`run18/flags/candidates.json`, `verdicts.json`). Cost: 5 strong calls in all, the last one
reading ~2 paragraphs per candidate.

**Who knew what.** The detail rows say who saw something but rarely who did not, so a
separate small pass, `know-step.md` (Haiku, 10 chapters per call, 271 rows for run 18),
lists `private` events (who was there or told, who was not) and `shows` rows (someone
mentions, asks or remembers an event). One strong call over all rows in book order
(`know-judge-step.md`, 31k chars) flags anyone showing knowledge they cannot have: 4 flags,
the 2 knowledge seeds the detail layer had missed among them, 0 traps
(`run18/know/`). The verifier first explained one seed away ("she may have learned it
since", `verdicts-1.json`); with the rule already used in the story step since round 5,
written into `detail-verify-step.md` ("may have heard it off-page" is not an explanation,
only a shown telling is), it kept both seeds and dropped the other 2 flags
(`verdicts-2.json`). That rule was added after seeing this miss, so the second verdict is
not held out.

Run 18 (held out) with details + who-knew: **14 of 20 seeds, 0 of 3 traps, 0 false
alarms** (13 with the first verdict). By kind: knowledge 3/3, place 2/3, object 2/3, habit
2/3, kinship 1/1, event 1/2, minor names 1/2, numbers 1/3. The full path (claims, sweep,
story) was not run on this book, so how much the two layers add to it there is not measured.

## One general fact shape instead of lists of kinds (2026-12-29)

The owner's concern: each fix so far named its cases (flashback, dream, lie, habit,
window, holder...), and a book will bring cases nobody listed. So the detail layer was
rebuilt around one shape that does not enumerate anything:

`entity · property · value · when · account` (`fact-step.md`). `when` is the story time the
fact holds for, as the text gives it. `account` is whose account the fact belongs to:
`story` when the narration states it as true, otherwise the chain of whose words, mind or
document it lives in and how, described in the model's own words ("X remembers", "X's
letter", "narrator guesses", "X lies to Y"); there is no list to pick from. Flashbacks,
dreams, lies, plans, letters, rumours and whatever a book invents are all just accounts and
times. The judge (`fact-judge-step.md`) applies one rule: two rows clash only if same
entity and property, overlapping times, incompatible values, and both accounts claim to
describe the book's world; a row whose account could not exist (someone knows what no
earlier row lets them know) is flagged too, so knowledge falls out of the same rule.

Run 18 (Italian, same seeds; the generic prompts were written after the run-18 results
above but name no case from it):

| | Seeds | Traps flagged before verify | After verify (seeds, traps) |
|--|--|--|--|
| Detail layer (lists of kinds), 3 judge passes | 12 | 2 | 12, 0 |
| Generic facts, 1 extraction pass, whole + groups | 10 | 0 | 10, 0 |
| Generic facts, 2 extraction passes, groups only + pass 1 | 13 | 0 | **13, 0** |

The general shape found kinds the lists never did (a habit reversed, a hair colour, two
amounts, a memory of words never heard) and missed others the lists caught (kinship,
minor names). With no trap list it flagged no trap even before the verifier. After the
verifier, 6 other pairs were kept as real: 3 are inconsistencies already in the original
(rooms, ages, in `examiner-notes.md`), 3 are unchecked. Union of everything (generic, lists,
who-knew): 18 of 20 seeds.

Cost of the 2-pass version: 24 small-model calls (two chapter splits, 920 and 991 rows)
and 8 + 5 strong calls on ~190k chars of multi-chapter groups, then one verify call.
`details.py` now also reads `WORK/facts*/` (one folder per pass). Evidence:
`run18/generic/`. Next: the same on a book none of these prompts has seen.


### Held-out check on a Spanish book (run 20)

Coloma, *Pequeñeces*, books I–II (66k words, 19 chapters). An independent examiner planted
20 seeds and 3 traps; no prompt changed after the book was picked.

| Path | Seeds after verify | Traps kept | Rows hold both sides |
|------|-------------------:|-----------:|---------------------:|
| General fact shape (2 passes, group judge) | 8/20 | 1 | 18 |
| Lists of kinds (whole table + groups) | 11/20 | 0 | 17 |
| Who knew what (know step + judge) | 2/3 knowledge | 0 | – |
| Union | 15/20 | 1 | – |

- On this book the lists did better than the general shape; on the Italian book it was the
  other way round (13 vs 12). Neither alone is enough, and the union gains on both.
- The rows hold both sides of 17–18 seeds: the judge is still the bottleneck, not extraction.
- Kept trap: a dream paragraph paired with a planted "alive again" seed; the verifier read the
  dream as story.
- After this run the fact judge's time rule changed (review finding): differing `when` values
  only excuse a change when the times do not overlap (`always` overlaps every scene). Runs 18
  and 20 used the older wording.

### Grouping by linked names (after run 20)

Both books showed the same generic cause of misses: the two sides of a clash sat under
different names ("<Nick>" in one row, "<Title> of <Surname>" in the other; a place as its own
entity in one row and as a value of its owner in another), so they landed in different groups
and no judge saw them together. `details.py` now groups by names, not by first word:

- a row joins the group of every capitalised name in its subject **and in its value**;
- names written together in one subject ("<Nick> (<Title> of <Surname>)") join one group;
- a name seen beside many different names (a title, "Mister", "Countess") links nothing;
- a subject with no name keeps its first-word group.
- detail-step rows (lists of kinds) use the same grouping now; that path was not re-run.

Code-only check (both sides of a seed in one judge file): Spanish 12 → 15, Italian 14 → 14.
One judge pass (5 group files per call, judge wording as in run 20) + verify:

| Book | Old grouping | Linked names | Traps | Other kept pairs |
|------|-------------:|-------------:|------:|-----------------:|
| Spanish (run 20, held out) | 8/20 | 11/20 | 0 | 0 |
| Italian (run 18) | ~10/20 (1 pass, before verify) | 11/20 | 0 | 3, all real (in examiner notes) |

Cost: ~1.4× rows in the group files (a row with two names appears twice). Evidence in
`run20/generic-alias/` and `run18/generic-alias/`.

### Main characters and names in the property (after run 20, second step)

The misses left after linked names had one shape: two different people holding the same
role towards a third ("<A> is <Main>'s godmother" in one chapter, "<B> is <Main>'s godmother"
in another; two husbands of one woman; a parent present and absent). The third person is the
link, but two rules hid it:

- names were read from subject and value only, and the main character was often in the
  property ("relation with <Main>");
- a name seen beside many names was treated as a title and linked nothing, and main
  characters are exactly that.

Change in `details.py`: names are read from the property too, and a name counts as a title
only when it is seldom a subject on its own (titles never are; main characters often are).
Main characters now get one big group (~145k characters on both books, one judge call that
reads it in pieces). Splitting it by property words was tried and lost seeds (synonyms
scatter), so it stays whole.

Code-only check (both sides in one judge file): Spanish 15 → 18, Italian 14 → 15, same total
size. One judge pass + verify (judge wording as in run 20):

| Book | First grouping | Linked names | + property, main characters |
|------|---------------:|-------------:|----------------------------:|
| Spanish (run 20, held out) | 8/20 | 11/20 | 13/20 |
| Italian (run 18) | ~10/20 | 11/20 | 14/20 |

0 traps on both; the other kept pairs (1 Spanish, 2 Italian) are real and in the examiner
notes. Evidence in `run20/generic-v2/` and `run18/generic-v2/`.

### One judge file per call, and where the misses are now (run 20)

Same 9 group files as `run20/generic-v2/`, judged again with one file per call instead of four
or five per call:

| Judge calls | Seeds before verify | After verify | Traps |
|-------------|--------------------:|-------------:|------:|
| 4–5 files per call | 13 | 13/20 | 0 |
| 1 file per call | 15 | 14/20 | 0 |
| Union of both + who-knew-what layer | – | 16/20 | 0 |

Within the usual ±2 of one pass, but the direction matches the earlier lesson (smaller
inputs, better attention), at no extra reading cost. Rule from now on: one judge file per call.

Where the remaining misses sit (code check, no model):
- extraction: only 1 seed of 40 (both books) sits in a paragraph with no fact rows;
- grouping: both sides now share a judge file for 18/20 (Spanish) and 15/20 (Italian);
- same-chapter clashes: 1 seed of 40; the judge files skip groups inside one chapter, which
  real manuscripts will need, but the tests cannot measure it yet;
- so the judge is still the main loss; a second independent pass and the verifier remain the
  cheapest fix.

### Clashes inside one chapter (run 21)

`details.py` sent to the judge only groups with rows from two or more chapters. A group that
lives in one chapter now goes too when its rows are at least 5 paragraphs apart (a writer
can forget a page back). Cost: 86 → 100 groups, same number of judge files.

Test: an independent examiner planted 8 same-chapter errors and 2 traps in four chapters of
the run-20 book (`run21/examiner-call.txt`). One judge file per call, then verify:

| | Same-chapter seeds (run 21) | Run-20 seeds, same files | Traps |
|-|---------------------------:|-------------------------:|------:|
| Judge as before | 5/8 | 12/20 | 1 (a marked lie read as story) |
| Judge told to flag every doubtful pair | 5/8 | 13/20 | 1 |

- 7 of the 8 seeds already had both sides in one group; most single-chapter facts belong to
  people who appear in other chapters too, so their groups were judged before. The new rule
  adds the rest at almost no cost.
- Lowering the judge's bar (`run21/fact-judge-low.md`, wording written after seeing earlier
  misses: disclosed) doubled the candidates (26 → 59) for +1 seed after the verifier (gains
  two, loses one: within the ±2 a single call varies). One delegation doubt in
  `flags-low/x21l-8.json` was merged into candidate C03 and never verified on its own.
  A lower bar surfaced almost nothing new; the trials below point to missing details in the
  rows as the main cause. Dropped.
- Splitting the giant main-character group (1,551 rows) by meaning: one Haiku call put its
  1,012 distinct properties into 30 topics, each row went to its topic's chunk (13 judge
  files instead of 9). Both sides of 22 of the 25 seeds in that group still share a chunk,
  but the judge found no seed the whole group had not given. Not adopted.
- Why: the seeds missed with both sides grouped need a step of reasoning the rows do not
  state: a man shown dead later seen smoking, a relative named differently in two places
  where one row gives only "her daughter", a knowledge clash, an event retold, a habit
  denied in other words; two had the clashing detail missing from the rows (extraction).
  Smaller chunks do not help that.
- Telling the judge to compare consequences too (`run21/consequences/fact-judge-cons.md`,
  one paragraph added; wording written after seeing these misses: disclosed): 31 flags vs
  28, the same seeds before verify on both books. No gain.
- Looking closer, most of those misses lack the clashing detail in the rows: the dead man's
  later scene was stored as "is a dandy", not as an act; the second row gives "her daughter"
  but no name. The next lever is extraction (what a row keeps), not the judge.

### Acts layer (run 21, continued)

`act-step.md` (Haiku, 7 calls of 2–3 chapters) adds one row per person shown present,
acting or somewhere in each paragraph (`does` / `is at`): 1,845 rows on top of the two
fact passes. Wording written after seeing the misses above: disclosed. Same judge, one file
per call, then the verifier (`run21/acts/`):

| | Run-20 seeds | Same-chapter seeds (run 21) | Traps |
|-|-------------:|----------------------------:|------:|
| Facts only (above) | 12/20 | 5/8 | 1 |
| Facts + acts | 13/20 | 3/8 | 1 (same marked lie) |
| Union of both | 15/20 | 5/8 | 1 |

- Gains are the cases the layer was made for: a man dead and later seen acting, a retold
  scene, a habit, a relative. Losses: the main character's group grows from 193 k to 367 k
  characters in one judge file, and two same-chapter seeds drop out.
- Net 16/28 vs 17/28: within the ±2 a single call varies. As a second pass (union) it adds
  3 seeds for 7 Haiku and 12 Sonnet calls. Not adopted alone; worth it only if the giant
  group can be judged in parts without losing seeds (topic split above kept 22/25).

## Run 22: Catalan, held out (L'escanya-pobres)

Narcís Oller, *L'escanya-pobres* (1884, Project Gutenberg, 22k words, 11 chapters, 375
paragraphs), a language not used before. An independent examiner (`run22/examiner-call.txt`)
planted 15 errors and 3 traps; keys stayed outside the work folders until scoring.

Pipeline as it stands after runs 20–21: two fact passes and one acts pass (Haiku, 12 calls),
`details.py`, one judge file per call (Sonnet, 4 calls), verifier (1 call).

| | Result |
|-|-------:|
| Both sides of a seed in one judged group | 15/15 |
| Found by the judge (other side within 3 paragraphs of the key's) | 8/15 + 1 trap |
| Kept by the verifier | **6/15**, 0 traps (6/14 without S04, see below) |
| Second judge pass | a subset of the first |
| Real issues not planted | 0 |

Scoring note (after CodeRabbit's review): an exact-paragraph match undercounted. A flag
whose other side is a neighbouring paragraph, or another place that states the same fact,
is the same clash: S02 (kept as C09) and S04 (flagged as C10 and C16). First count was 5/15
with one "unplanted" issue, which was S02.

- S04 is not a valid seed: "blanch-bragat" means white-bellied, and a black mule can be
  white-bellied. The verifier rejected it for that reason; the key is kept as written.
- Kept: 2 knowledge, 2 habits, 1 event (a dead man signing), 1 number. Missed: 2 places,
  2 minor-relative names, 1 event retold, 1 date, 1 kinship, and 1 object (S03) that the
  judge found but the verifier dropped.
- Grouping is no longer the problem: all 15 seeds are in a judged group. Of the misses I
  looked at, one has the clash in the rows and the judge passes over it, inside one
  89k-character group (an order given at midday in the orchard vs at midnight in bed). In
  another, the clash detail was never extracted ("La Coma cannot see the town" became "far
  from the town").
- Trials since (`run22/judge-trials/`; all wording written after seeing these misses:
  disclosed), scored the same way, each on the same tables:

| Trial | Seeds flagged before verify |
|-|-:|
| Judge as is (two passes) | 7, then 5 |
| Opus instead of Sonnet, big group only | same as Sonnet on that file (6) |
| A character's statement counts as reliable unless marked | 6 |
| "Same thing or event, in any field", not same entity and property | 7 |
| Big group sorted by a Haiku label per row ("the thing it is about") | 4 of that file's 6 (worse) |
| Big group split by those labels | both sides together for 4/14 only: not judged |
| Big group split by shared words (code) | 8/14 at best: not judged |

  No change in wording or model reaches the remaining misses, and every split loses pairs.
  The misses are mostly places, minor names and dates: details that sit in rows about other
  things. The next lever is probably in how rows are written, not in the judge.

## Run 22 follow-up: one row per detail, and one section per name

Both ideas below were written after seeing the run-22 misses; run 20/21 (Spanish) is the
check that was not used to shape them. Scoring as above: a flag hits a seed when one side
is within 3 paragraphs of the planted paragraph and the other within 3 of a paragraph it
clashes with.

**One row per detail** (`run22/things-trial/fact-step-things.md`: fact-step plus "write a
separate row for a detail about another thing"), replacing one of the two fact passes:
7/15 after the verifier: the six seeds kept before plus the date S14 (first counted 6/15;
CodeRabbit showed that E05 is the same pair as S02's C09). The rows were not the problem: for the missed place, relative-name and kinship seeds,
both sides were already in the rows of both the old and the new pass. The judge passed
over them inside large groups.

**One section per name** (`names.py`): every row that mentions a name, as its own short
section; names with more than 150 rows (main characters) are left to the `details.py`
pass; only names whose rows span 2+ chapters or are 5+ paragraphs apart. Same judge
(one file per call) and verifier.

| Run | Extra text | Calls | Found by the judge | Kept by the verifier | New seeds kept |
|-|-:|-:|-|-|-|
| 22 (Catalan) | 74k | 7 + 1 | 6 | 5 (S02, S07, S11, S12, S13) | +3: a place, two relatives' names |
| 20 (Spanish) | 341k | 27 + 1 | 7 | 6 | +1 (S13) |
| 21 (same-chapter seeds) | same calls | | 6 + 1 trap | 5, trap dropped | 0 |
| 18 (Italian, generic facts) | 123k | 9 | 6, all already found by the generic passes | not run | 0 |

- Run 22, existing pipeline plus the name pass: **9/15** kept (S01, S02, S05, S06, S07,
  S09, S11, S12, S13), 0 traps, 0 unplanted issues; with the one-row-per-detail trial as
  well, 10/15 (adds S14).
- Run 20: 10/20 → 11/20 kept, against the run-21 candidates of the same work folder.
  Seven other kept flags are other sides of planted seeds (the same fact stated elsewhere)
  or one doubtful pair (a child's name); none is a trap.
- Over the two books not used to shape it (runs 18 and 20), the gain is +1 seed for 464k
  extra characters. On the book it was shaped on, +3.
- Cost grows with the number of minor names: 74k on a 22k-word book, 341k on a ~100k-word
  one. A cap of 60 rows halves run 20's text but keeps both sides of only 9 of 23 seeds
  (17 at 150).
- Next: try a cheaper form (only names that are held by a relation to another name, or
  only rows whose subject is not the name itself), and a new held-out book.
