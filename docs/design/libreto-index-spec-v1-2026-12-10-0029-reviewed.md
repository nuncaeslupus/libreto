# Libreto — Specification

> Reviewed copy of the specification: the document as reviewed, with 22 notes under the sections they are about. Generated 2026-12-10. The annotatable version is [`libreto-index-spec-v1-2026-12-10-0029-reviewed.html`](libreto-index-spec-v1-2026-12-10-0029-reviewed.html).

## Preamble & scope

**Status**: draft for review

The Index is Libreto's local, continuously updated knowledge of one book and its
Notebook. The Canon is a view of it, the Prompter answers from it, and Pending is fed by
it. This document specifies what the Index holds, how it is built and kept fresh, what
it costs, and how we prove it works. It is a new design. literary-critic was read for
ideas only; no code or format is reused.

Inputs: what existing systems teach (1.1), the decisions of the four d9 rounds (`core-rethink-d9.md` to `core-rethink-d9-r4.md`,
part B1 of rounds 2, 3 and 4 above all), `storage.md` and `app-type.md`.

Each section ends with what it asks of the reviewer, when it asks anything. Rules are
numbered `IX-n` so tests, code and later documents can point at them.

## §1 Purpose and scope

**What the Index is for.** Answering, in milliseconds and without the writer's help:
who and what is in the book, where each appears, what the text says about them, what
each scene, chapter and the whole book are about, which notes concern what, which
wishes are still open, and where the text may contradict itself. And packing exactly
that knowledge for the AI, so that a question costs one short call.

**In scope (v1):**

- Search over the text and the Notebook.
- Names: candidates, their kind, mentions, appearances per scene and chapter.
- Facts the text states, in a form that can be compared.
- Scene cards, chapter and book summaries.
- Canon portraits.
- Possible contradictions, and the state of wishes.
- Filing of notes (what and where they are about).
- Context packs for the Prompter.
- Cost estimate and monthly limit for the AI work it starts.

**Out of scope (v1):** story timeline and maps, the game modules (node model, ink,
translations), series (several books sharing one Canon), style or grammar analysis
(LanguageTool is a separate component), sync between computers, and any embedding or
vector search (settled in the requirements).

**Who sees it.** The writer never sees the Index as such. They see the Canon, search
results, the Prompter's answers, the notes filed by themselves and the points in
Pending. The words "Index", "layer", "fact" and "fingerprint" are internal; screens use
the writer's words (rule 2 of the rules of use).

### §1.1 What existing systems teach

Several systems build a knowledge base from text with language models. None fits a
book that is being written, but each teaches something. This section says what we take
and what we leave; the rest of the document applies it.

| System | What it is | We take | We leave, and why |
|---|---|---|---|
| [GraphRAG](https://arxiv.org/pdf/2502.09891) (Microsoft) | Entities and relations from chunks, grouped into "communities", each summarized by a model | Summaries built from summaries, never from the raw text | Communities are found by clustering and all their reports are remade on updates: costly. A book already has its hierarchy (scene, chapter, book) for free. |
| [LightRAG](https://arxiv.org/html/2410.05779v3) | Lighter graph; one short profile per entity and relation; new text is merged into the graph | One profile per entity (our portrait); answering at two levels, specific (entries, scenes) and broad (chapters, book); one call per question | Its update only adds: what is deleted from the text leaves traces. A novel is rewritten, not appended to, so we remake from sources instead (IX-3). Needs embeddings. |
| [Graphiti](https://github.com/getzep/graphiti) (Zep) | Graph that grows episode by episode; a fact that stops being true is closed with a date, not erased | Facts with a validity range in story time, so a change in the story is not a contradiction (4.3) | Several model calls per episode, a graph database server, embeddings. |
| [E²RAG](https://arxiv.org/pdf/2506.05939) | Entities and events of a narrative kept per passage, not merged, to keep how characters change | A one-line state of each entry in each scene, so portraits can show change (4.2) | Similarity search over passages; we use the Index's structure instead. |
| [BookNLP](https://www.github.com/booknlp/booknlp) | Classic pipeline for novels: names, coreference, who speaks each line | The list of tasks that matter in fiction: names, aliases, speakers, point of view | English only, Python, no model calls to control. |
| [Salsa](https://rustc-dev-guide.rust-lang.org/salsa.html) (rust-analyzer) | Incremental computation used by code editors to stay fresh on every keystroke | Fingerprints, **early cutoff** (if a remade record equals the old one, nothing above it is remade) and **durability** (inputs that rarely change are not checked on every keystroke) (6.2) | It is a library for Rust; we take the method. |
| [GLiNER](https://github.com/urchade/GLiNER) | Small multilingual model (hundreds of MB, Apache 2.0) that tags names by kind on a normal CPU, without generating text | Candidate to type names for free and offline before any language model (5) | To be measured in Spanish in the technical test. |
| [ConStory-Bench](https://arxiv.org/html/2603.05890) | 2026 benchmark of contradictions in long stories | Realistic targets: a good model checker finds about 55 % of contradictions with about 88 % precision, quoting the text. So precision first, every point quotes its evidence (9.1, 15.3) | — |

**Conclusion.** The parts are known; the combination is not. What no system does, and
what Libreto needs, is: anchoring to paragraphs of a text that keeps changing; the
writer's decisions surviving every rebuild; the same result step by step as in one
pass; and a strict cost budget. That is what this specification adds.

**No vectors, no graph database.** The Index is a graph (entries, facts and relations
are linked), but a book fits in tables of one SQLite file, so no graph server is needed.
Vectors (embeddings) serve searches by vague meaning over large collections; in one book,
names, full-text search and the summaries find what is asked, and the model covers the
rest. If the quality tests (15.3) show questions that fail for want of them, vectors can
be added later as an optional layer, without changing anything else (IX-9).

**Reusable beyond novels.** Only two things are specific to fiction: the instructions
of the layer 1 and 2 steps, and the list of fact properties. Both form a **profile**.
v1 ships the novel profile; other profiles (screenplay, essay or paper, where entries are
concepts and facts are claims and figures) are added as data, not code, when Libreto's
templates for those texts arrive.

## §2 Ground rules

These rules hold for every part of the Index. Each has a test in section 15.

| # | Rule |
|---|---|
| IX-1 | **The writer's data and the derived data are kept apart.** The writer's data is kept in the book's files and is never changed by the Index. Derived data can be thrown away and made again at any time. |
| IX-2 | **Nothing derived is ever patched.** When an input changes, every derived record that rests on it is thrown away and made again, whole. |
| IX-3 | **Growing step by step gives the same Index as a full pass**, given the same model answers (section 6.4). |
| IX-4 | **The writer's decisions survive every rebuild.** A dismissed point stays dismissed; a confirmed name keeps its picture. |
| IX-5 | **Without any AI, the Index still works**: search, names (as candidates), mentions, counts and appearances. |
| IX-6 | **The AI never reads the book whole to answer.** It gets a short pack and asks for more through Libreto's commands. |
| IX-7 | **Rules decide by structure, not by words.** Which model answers, what is out of date and what is a candidate never depend on the language of the book. |
| IX-8 | **Everything stays on the computer** except the package of a call to the AI provider the writer chose (section 13). |
| IX-9 | **Upgrades only add.** A new version of Libreto may add to the book's files after a backup; it never rewrites the writer's data. |
| IX-10 | **The writer sees the cost before it is spent**, for any job above a small threshold, and a monthly limit is never passed. |

> [!NOTE]
> **Review note** on _“# Rule IX-1 The writer's data and the derived data are kept apart. The writer's data is…”_
>
> Isn't IX-4 out of the Index? If it is rebuilt from text, that part can't come from there.
> IX-8: So if the user asks a question to the AI, the AI has some context extracted from the index, conversation and so. But if then the AI needs to query the index, is it a second turn or a tool use?

## §3 What the Index reads

### §3.1 The writer's data (inputs)

| Input | Where it lives in the book | Notes |
|---|---|---|
| Text | `manuscript/<id>.md`, order in `binder.yaml` | Units: part, chapter, scene, paragraph. |
| Notebook notes | `notes/<id>.md` | One kind of note: About, Where, To do. |
| Confirmed names | `canon/names.yaml` (new) | Name, aliases, kind, picture, pinned or folded. |
| Decisions | `canon/decisions.yaml` (new) | Section 10. |
| Reviews and their open points | `reviews/<id>.yaml` | As settled in round 2 (reviews are objects). |
| Book settings that matter | `libreto.yaml` | Language of the book, monthly limit, local model on or off. |

`canon/` is a new folder in the layout of `storage.md` §4. It holds only the writer's
data about the Canon; nothing derived is ever written there (IX-1).

### §3.2 Units and identities

- **Paragraph.** Every paragraph has a stable id, kept in the scene file, that survives
  edits, moves and reordering. A new paragraph gets a new id; splitting one keeps the id
  on the first half. Each paragraph has a **content hash** (of its normalized text).
- **Scene.** The unit of AI work. Its id comes from storage. Its hash is the hash of the
  list of its paragraph hashes, in order.
- **Chapter and book.** Their hashes are made from the scene hashes beneath them, in
  binder order.
- A scene with no explicit breaks is the whole chapter. A chapter longer than 6,000
  words without breaks is cut, for the Index only, into slices at paragraph boundaries
  of about 3,000 words, so no AI step receives an oversized input. Slicing depends only
  on the chapter's text, so it is the same in both build modes (IX-3).

> [!NOTE]
> **Review note** · §3.2 Units and identities
>
> So hashes of everything changes when a paragraph changes?

## §4 What the Index holds

Every derived record carries the same envelope:

| Field | Meaning |
|---|---|
| `id` | Deterministic: made from the record's kind and its defining inputs (never a counter), so both build modes give the same ids. |
| `inputs` | The fingerprint: a hash of every input it was made from, the producer's version, and for AI results the model and the instructions version. |
| `layer` | 0, 1 or 2 (section 5). |
| `sources` | The paragraphs it rests on. |
| `made` | When it was made. Not compared by the equality test. |

### §4.1 Text records (layer 0)

| Record | Content |
|---|---|
| Search index | Full-text index of paragraphs and notes, accent- and case-insensitive. |
| Name candidate | A form that looks like a name (section 8.1), with its count. |
| Mention | Entry or candidate, paragraph, offset, the form used (name, alias, title). |
| Appearance | Entry, scene, number of mentions, whether it speaks, whether it is the point of view (when known). |
| Counts | Words per scene, chapter and book; mentions per entry per chapter. |

> [!NOTE]
> **Review note** · §4.1 Text records (layer 0)
>
> Something I don't understand. Let's suppose the next dialog line:
> --You're right --he told her.
> Is this a paragraph? How is determined who is he and who is her? What is stored about this line and how?

### §4.2 Scene card (layer 1)

One per scene (or slice):

- A summary of at most 60 words.
- Point of view, place and story time, when the text makes them clear; empty otherwise.
- The entries present, and new name candidates with their proposed kind.
- For each entry present, one line on its state in this scene ("Lena, wounded, hides
  that she knows Kit"). Kept per scene and never merged, so the Canon can show how a
  character changes along the book (1.1, E²RAG).
- The facts the scene states (4.3).
- Open questions the scene raises and answers it gives, as short lines tied to
  paragraphs. These feed chapter summaries and wish checks.

> [!NOTE]
> **Review note** on _“Point of view, place and story time, when the text makes them clear; empty otherwise.”_
>
> What about undefined places? Or if it is a dream, for example.

> [!NOTE]
> **Review note** on _“For each entry present, one line on its state in this scene ("Lena, wounded, hides that…”_
>
> What do you mean by "merged"?

### §4.3 Facts

A fact is one thing the text states, in a form that can be compared with others.

| Field | Meaning | Example |
|---|---|---|
| `subject` | An entry, or a name candidate | Lena |
| `property` | From a short shared list, or free text when none fits | `eye_color` |
| `value` | Normalized value, plus the words of the text | `green` · "sus ojos verdes" |
| `object` | Second entry, for relations | Kit (for `sister_of`) |
| `when` | Story time if stated, otherwise the paragraph's place in the book | "summer 1987" |
| `until` | For a `state`: where a later fact about the same subject and property replaces it; filled by the join step | "chapter 9" |
| `kind` | `trait` (lasting), `state` (can change), `event` (happens once), `relation` | `trait` |
| `knowers` | Who in the story knows it, when the text says so | Gómez |
| `sources` | The paragraphs that state it | ¶ 4f2a… |

The shared property list starts small (age, appearance, occupation, family and other
relations, where someone is, alive or dead, what someone knows, what someone owns) and
grows by version (IX-9). Free-text properties are kept but take part in contradiction
checks only after the large model has matched them to a listed property or to each
other.

A `state` that a later fact replaces is closed, not erased (1.1, Graphiti): Lena living
in Madrid until chapter 9 and in Barcelona after it is a change, not a contradiction.
`until` is derived, so it is remade with everything else.

`knowers` exists because mysteries, and Libreto's game modules later, turn on who
knows what. It is filled only when the text says it; it is never guessed.

> [!NOTE]
> **Review note** on _“A state that a later fact replaces is closed, not erased (1.1, Graphiti): Lena living i…”_
>
> What about flashbacks an time jumps?

### §4.4 Summaries and portraits (layer 2)

- **Chapter summary**: made from its scene cards, never from the text. At most 120 words.
- **Book card**: about one page. Premise, cast in one line each, chapter list with one
  line each, count of pending points. It opens every conversation (section 11).
- **Portrait**: the Canon page of an entry. A few paragraphs of prose with links to the
  scenes; every sentence rests on one or more facts or scene cards, and its sources are
  kept so the writer can jump to them. Made from facts and scene cards, never from the
  text.

### §4.5 Findings (layers 0 to 2)

| Finding | Made by | Shown in |
|---|---|---|
| New name? | Layer 0 candidate, typed by layer 1 | Quietly in the text and the Canon |
| Possible contradiction | Layer 0 narrows, layer 2 judges | Pending |
| Wish state (open, looks done, at risk) | Layer 2, when its scenes change | Pending and the note |
| Note filing (About, Where) | Layer 1 | The note, with one line and Undo |

A finding is not a decision. If the writer dismisses it, a decision is written to the
book (section 10) and the finding stops showing.

### §4.6 Context pack

Made by plain code in milliseconds, for wherever the writer is (section 11.2).

## §5 The three layers

| Layer | Who does it | Produces | When it runs | Cost |
|---|---|---|---|---|
| 0 | Plain code | Search, candidates, mentions, appearances, counts, hashes, staleness, contradiction candidates, context packs | One second after typing stops | None |
| 1 | Small model: local if available, otherwise the cheapest model of the connected AI | Scene cards and facts, kinds of new names, note filing | On leaving a changed scene; when the computer is idle | None (local) or very small |
| 2 | Large model of the connected AI | Chapter summaries, book card, portraits, contradiction verdicts, wish states, answers in the conversation | On demand; when idle, within the monthly limit | The real cost |

**Fallbacks.**

- No local model and no AI connected: layer 0 only (IX-5). The Canon shows names as
  candidates with their appearances; Pending shows nothing from the Index.
- Layer 1 can always be done by the large model of the connected AI if there is no small
  one, at a higher cost, shown in the estimate.
- Layer 2 jobs are never done by the local model in v1. The technical test measures
  whether a local model is good enough for chapter summaries; if it is, that moves to
  layer 1 by version.

**Typing names without a language model.** A small tagging model of the GLiNER kind
(1.1) can say whether a candidate is a person, a place or an object, on a normal CPU, in
a few hundred MB and without generating text. If the technical test shows it good
enough in Spanish, it types names for free even with no AI connected, and layer 1 only
confirms. The multilingual model (`gliner_multi-v2.1`, 289 M parameters, Apache 2.0) is
built on a base trained on about a hundred languages; it runs on the CPU through ONNX,
which works inside Electron. It is an optional download, off by default.

**Which small model.** The local model is offered as an optional download (3 to 4 GB,
round 2). The technical test picks it by measured quality on Spanish and English
(section 15.3), speed on a reference laptop, and licence.

## §6 How the Index is built and kept fresh

### §6.1 Two steps

Everything derived comes from two pure steps.

1. **Scene step.** `scene_step(scene text, confirmed names, decisions that touch names,
   versions) → scene result` (mentions, appearances, candidates, scene card, facts).
   It reads one scene and nothing else.
2. **Join step.** `join(all scene results in book order, confirmed names, decisions,
   versions) → entries, summaries, book card, portraits, findings`. It never reads the
   text.

Inside each step, every record is a function of its inputs only: no clock, no random
choice, no dependence on which scene was processed first. Sets are sorted before use.
Ids are made from content (section 4).

> [!NOTE]
> **Review note** on _“Inside each step, every record is a function of its inputs only: no clock, no random ch…”_
>
> What if a whole scene only tells about "him"? How reading only a scene can fill all the info?

### §6.2 Fingerprints decide what is out of date

Each record stores the fingerprint of its inputs. When anything changes, Libreto
recomputes fingerprints from the bottom up (paragraph, scene, chapter, book; entry from
its scene results) using plain code. A record whose stored fingerprint differs from the
new one is out of date and is remade whole (IX-2). Records whose sources disappear are
dropped with them; there is nothing to clean afterwards.

This is the same method build systems and code editors use (1.1, Salsa): work is reused
only when its inputs are identical, so reuse can never change a result. Two refinements
from the same source:

- **Early cutoff.** When a record is remade and comes out equal to the old one, nothing
  above it is remade. Fixing a comma changes the paragraph's text but not its
  normalized hash, so nothing at all happens; a scene edit whose new scene card equals
  the old one costs one small call and no chapter, book or portrait call.
- **Durability.** Inputs are grouped by how often they change: the text (every
  keystroke), notes, decisions and confirmed names (a few times a day), settings and
  versions (rarely). A keystroke only checks what depends on the text.

**Small edits wait.** When the words of a scene changed by less than 2 % and no name
changed, its new scene step waits for idle or the end of the session instead of running
on leaving the scene. The scene card is marked "slightly out of date" meanwhile. Once
the queue is empty the Index is again exactly what a full pass would give (IX-3); in
between, it is a little behind, never wrong in a different way.

> [!NOTE]
> **Review note** · §6.2 Fingerprints decide what is out of date
>
> What about Libreto history? Can our index manage old changes, to be able to answer things like "Lena was blonde in previous versions, but she is brunette since May 5"?

### §6.3 Model answers are remembered by fingerprint

Model answers are not deterministic: asking twice may give different words. So every
AI result is stored under the fingerprint of what was sent. Asking again with the same
fingerprint reuses the stored answer instead of calling the model. This is what makes
IX-3 hold with a real model, and it is also the largest saving of tokens: undoing an
edit, or editing a scene and putting it back, costs nothing.

### §6.4 Growing step by step equals a full pass

Given 6.1 to 6.3, the Index built by any sequence of edits equals the Index built in
one pass over the final text, record for record, ignoring only the `made` time. Two
cases differ on purpose, and both are visible to the writer:

- **"Rebuild the Index, asking again"** (Tools) forgets stored model answers and asks
  anew. Results may be worded differently. The cost is shown first.
- **A new version** of a producer or of the instructions changes fingerprints, so the
  affected records are remade (section 14).

The test that proves IX-3 is in section 15.1.

### §6.5 Ordering, idle work and interruptions

- Work is queued by priority: what the writer is looking at, then the scene they just
  left, then summaries above it, then the rest of the book in reading order.
- Idle means no typing for two minutes, or the window in the background.
- Every job checks, before saving, that the fingerprint of its inputs is still the
  current one. If the scene changed while the model was working, the result is stored
  under its own fingerprint (it may be useful after an Undo) but not shown, and the
  scene is queued again.
- Each scene result and each join record is saved in its own transaction. A crash
  loses at most the job that was running; on restart, the queue is rebuilt from the
  fingerprints.
- Libreto also compares the Index with the text when idle (round 4). A mismatch is
  logged and fixed by remaking the records involved.

> [!NOTE]
> **Review note** on _“Idle means no typing for two minutes, or the window in the background.”_
>
> No typing or clicking.
> In the background for some time, it could be just a one second window switch.

## §7 What is refreshed when

The full table. "Changed" means its fingerprint changed.

| Thing | Refreshed when | Layer | Typical calls |
|---|---|---|---|
| Search index, mentions, counts, candidates | 1 s after typing stops, for the paragraphs touched | 0 | 0 |
| Appearances | Same, for the scene touched | 0 | 0 |
| Context pack | On changing scene, and at the moment of asking | 0 | 0 |
| Scene card and facts | On leaving a changed scene; at idle for any changed scene not yet done | 1 | 1 per scene |
| Kind of a new name | With the scene card of the scene where it first appears | 1 | 0 extra |
| Note filing | On closing a note that changed | 1 | 1 small |
| Chapter summary | When a scene card under it changed | 2 | 1 |
| Book card | When a chapter summary changed, at most once per session unless asked | 2 | 1 |
| Portrait | When a fact or scene card it rests on changed, and the entry is listed (not folded); at idle or when the page is opened | 2 | 1 |
| Contradiction candidates | When a fact is added or changed | 0 | 0 |
| Contradiction verdict | When a new candidate pair appears | 2 | 1 per batch |
| Wish state | When a scene changes that mentions what the wish is about | 2 | 1 per batch |
| Whole check of Index against text | At idle, once per session | 0 | 0 |

Batches: layer 2 checks of the same kind are sent together, up to a size limit, when
idle.

> [!NOTE]
> **Review note** · §7 What is refreshed when
>
> I like the queue idea. It can be managed by scripts and only updated when idle or when needed.

## §8 Names and the Canon

### §8.1 Finding candidates (layer 0)

Plain code notices a **candidate**: a capitalized word or group of words that appears
at least twice and not only at the start of sentences, or any form already in the
confirmed list. The only language-dependent part is a short list of common words per
language (articles, weekdays, months) that are never candidates. Plain code does not
decide what a candidate is (round 4).

> [!NOTE]
> **Review note** · §8.1 Finding candidates (layer 0)
>
> Maybe dates could also have a portrait. Or maybe when we add timelines.

### §8.2 Typing them (layer 1)

The scene step proposes, for each candidate in the scene, a kind (character, place,
object, group, other, or not a name) and possible links (alias of, same as). It also
finds names without capitals, such as "the golden cross", when the text treats them
as names. Until the writer or the rules confirm one, it shows quietly as "new name?".

> [!NOTE]
> **Review note** · §8.2 Typing them (layer 1)
>
> Can our system detect misspelled names?

### §8.3 Confirming

A name becomes confirmed when the writer confirms it, or automatically when it is
proposed with the same kind in three or more scenes and the writer has not said
otherwise (see question 1). Confirmed names, their aliases, kind and picture are the
writer's data (IX-1).

### §8.4 Merging and separating

"Same as" and "not the same as" are decisions (section 10). Aliases are matched as
whole words, longest form first. A title ("the inspector") counts as a mention only in
scenes that also name the entry, or where the writer linked the title to it.

### §8.5 Listed and folded

Each entry gets a weight from plain code: mentions, scenes it appears in, scenes where
it speaks or is the point of view. The Canon lists entries by weight and folds the rest
under "Minor (n)". The cut is the smallest of: the top 30, or the entries that together
hold 90 % of all mentions. The writer can pin a minor entry up or send a listed one down;
both are decisions. Every entry, listed or folded, is found by search and by clicking it
in the text.

### §8.6 Gone from the book

When no mention of a confirmed name is left, its entry moves to "No longer in the book"
with its picture and aliases, and comes back intact if the name is written again.

> [!NOTE]
> **Review note** · §8.6 Gone from the book
>
> What if the writer renames a character by hand in all the book? Will the system notice that?

## §9 Facts, contradictions and wishes

### §9.1 Possible contradictions

Models are still poor at finding contradictions in long texts by themselves. So:

1. **Narrow with plain code.** A candidate pair is two facts with the same subject and
   property (and object, for relations), different normalized values, and either kind
   `trait`, or kind `state` with overlapping or unknown story time.
2. **Judge with the large model.** The pair is sent with its source paragraphs and
   their scene cards only. The model answers one of: contradiction, change explained by
   the story, not the same thing, cannot tell. Only "contradiction" becomes a point in
   Pending, and every point quotes both passages, so the writer judges it in one look.
3. **Respect decisions.** Before showing it, the point is compared with dismissed
   points by subject and kind (section 10).

Contradictions that need reasoning across several facts (someone in two places on the
same night) are found the same way when the facts use the shared `where` property with
story time; reasoning beyond that is out of scope for v1.

### §9.2 Wishes

A wish is a note with a To do about the text ("By chapter 10 the reader must know that
Lena fears water"). When a scene changes that mentions what the wish is about, the large
model reads the wish with the relevant scene cards and facts and answers: still open,
looks done (with the paragraphs), or at risk (with the reason). "Looks done" marks the
To do done with a one-line notice and Undo (round 2, notes that look after themselves).

## §10 The writer's decisions

Kept in `canon/decisions.yaml`, one entry each, with its date:

| Decision | Recorded as |
|---|---|
| Confirm a name, set its kind | In `canon/names.yaml` |
| Alias of, same as, not the same as | Pair of names |
| Pin up, send down | Name and choice |
| Dismiss a point | Subject (entries involved, property) and kind |
| Don't suggest this kind of thing | Kind, optionally limited to one entry |
| Wish done or reopened | Note id |

**How a dismissal is matched.** A new point is hidden if a dismissal exists with the
same kind and the same subject: the same entries and the same property, whatever the
values and wording. Dismissed points are visible again only from Pending ▸ Dismissed,
where a dismissal can be undone.

Decisions are inputs of the join step (and of the scene step, for those about names),
so they are applied again after every rebuild (IX-4).

> [!NOTE]
> **Review note** · §10 The writer's decisions
>
> To check if indexing works, we will need to spend good tokens by manually analyzing some novels and creating an index and then running our indexing process and compare both to identify gaps and new ideas.

> [!NOTE]
> **Review note** on _“Decision Recorded as Confirm a name, set its kind In canon/names.yaml Alias of, same as…”_
>
> Will Libreto ask things like "Are Jackson and the inspector the same person?"?

## §11 Answering the writer

### §11.1 The package of each question

Every question sends a fresh, short package (round 4): the book card; Libreto's own
summary of the conversation so far; the last few exchanges; the context pack; and the
question. The provider's session is discarded afterwards. The model can ask for more
through Libreto's commands:

| Command | Returns |
|---|---|
| `search(words)` | Paragraphs and notes, with their place |
| `entry(name)` | Entry, aliases, appearances, facts, portrait |
| `scene(id)` | Scene card |
| `paragraphs(ids)` | The text of those paragraphs |
| `facts(subject, property?)` | Facts with sources |
| `notes(about?)` | Notes and their To do state |
| `pending(kind?)` | Open points |

Every command result has a size limit and says when it was cut.

> [!NOTE]
> **Review note** on _“Command Returns search(words) Paragraphs and notes, with their place entry(name) Entry,…”_
>
> Could two entries have the same name?

### §11.2 The context pack follows the writer

The pack holds: the current scene's card, the entries it mentions (one line each plus
their facts in this scene), the notes and pending points about them, and the paragraph
or selection under the cursor.

Round 3 asked whether the pack should follow every paragraph. The answer is yes, because it
costs nothing: the pack is built by plain code from the Index in milliseconds and no
model is involved until the writer asks. The scene part is prepared on changing scene;
the paragraph part is added at the moment of asking. Target: pack ready in under 50 ms
(section 12). The measurement in the technical test confirms or corrects this.

### §11.3 Which model answers

The rules look at what a question touches, never at its words (IX-7). As in LightRAG
(1.1), a question is answered at one of two levels: specific (entries, scenes,
paragraphs) or broad (chapter summaries, the book card).

- **Small model** if the pack and one command round can answer it: one entry, one
  scene, a lookup.
- **Large model** if it touches several chapters or the whole book, asks for a
  judgement, or the small model hands over (it may answer "I need the large model").
- The writer can always pick the large model for one question.

Most questions are answered in one call, and the answer is shown as it is written.

## §12 Storage and performance

**Where.** The Index is a single SQLite database with its full-text search, in the
computer's cache folder, keyed by the book's own id (round 3: the book's identity is
inside its files), as `storage.md` §9 decided. Nothing derived is written into the
book's folder, so cloud backup of the book never copies a database while it changes.

**Stored model answers** (6.3) are kept in a second file next to it, so that losing the
Index never loses paid work, and "Rebuild the Index" can reuse them.

**Targets** on a reference laptop (to be fixed in the technical test), for a book of
150,000 words:

| Measure | Target |
|---|---|
| Layer 0 after a paragraph edit | under 100 ms |
| Search results | under 100 ms |
| Context pack ready | under 50 ms |
| Canon page opens (stored portrait) | under 100 ms |
| First layer 0 pass of the whole book | under 5 s |
| Scene step with the local model, 3,000-word scene | under 60 s, in the background |
| Index size on disk | under 50 MB, model answers included |

> [!NOTE]
> **Review note** on _“Where. The Index is a single SQLite database with its full-text search, in the computer…”_
>
> Does it mean derived data is not backed up?

## §13 Cost, limit and privacy

### §13.1 Calls per action

Estimates, to be replaced by measurements from the technical test. A Spanish word is
about 1.5 tokens. Scenes of 2,000 words.

| Action | Model | Input tokens | Output tokens |
|---|---|---|---|
| Scene step | small | ~5,000 | ~800 |
| Note filing | small | ~1,500 | ~100 |
| Chapter summary | large | ~3,000 | ~250 |
| Book card | large | ~6,000 | ~800 |
| Portrait | large | ~3,000 | ~500 |
| Contradiction batch (10 pairs) | large | ~8,000 | ~600 |
| A question | small or large | 6,000–12,000 | ~500 |

**First full Index of a 90,000-word book** (45 scenes, 20 chapters, 15 listed entries):
about 300,000 input and 50,000 output tokens; most of it is the scene steps. With the
local model, layer 1 costs nothing and only about 100,000 tokens go to the large model.

**A day of writing** (three scenes changed, ten questions): about 120,000 input and
10,000 output tokens, nearly all from the questions.

**Money, for a rough idea.** At pay-per-use prices of about 1 $ per million input and
5 $ per million output tokens for a small model, and five times that for a large one:
first full Index about 1 to 3 $, a day of writing about 0.30 to 0.60 $. On a
subscription (ChatGPT sign-in, Claude through Claude Code) the same tokens count against
the plan's usage instead of money.

### §13.2 The monthly limit

- The writer sets a monthly limit in Book settings, in tokens or, for pay-per-use, in
  money. Libreto counts every call it makes.
- Any job estimated above 5 % of the limit (or a first full Index) shows its estimate
  and waits for a yes.
- At 80 % a quiet notice appears. At 100 %, idle AI work stops; questions still work,
  each showing its estimate; layer 0, and layer 1 on a local model, go on as always.
- The cost of each answer is visible on hover.

### §13.3 What leaves the computer

Only the package of a call, sent to the provider the writer chose. With a local model,
layer 1 sends nothing. The first full Index with a remote model sends the whole book
scene by scene, so its confirmation says so in plain words.

## §14 Versions and upgrades

- The database carries a schema version; a Libreto that finds an older one rebuilds
  the Index from the book, reusing stored model answers whose fingerprint still
  matches, which is all of them unless instructions changed.
- Each producer (layer 0 code, layer 1 instructions, layer 2 instructions) has a version
  inside the fingerprint. A new version makes its records out of date.
- Out-of-date records that cost AI are remade little by little, as scenes are visited,
  or all at once if the writer asks; if that costs AI use, Libreto says how much first
  (round 4).
- The book's files are changed by an upgrade only to add (a new folder, a new field),
  after a backup (IX-9).

> [!NOTE]
> **Review note** on _“Out-of-date records that cost AI are remade little by little, as scenes are visited, or…”_
>
> A notice about big outdates should be given to the user.

## §15 Proof

### §15.1 Tests of the rules (run in CI, no AI needed)

The model is replaced by a deterministic stand-in whose answer is a function of what it
receives.

| Test | Proves |
|---|---|
| **Same result**: build the test book by random sequences of edits (type, delete, move scenes, split and merge, undo) and build the final text in one pass; compare every record except `made` | IX-3 |
| **No leftovers**: delete every mention of an entry, or a whole chapter; nothing derived refers to a missing paragraph | IX-2 |
| **Decisions survive**: dismiss, confirm, pin; throw the Index away; rebuild; same decisions applied, same points hidden | IX-4 |
| **Files untouched**: hash the book folder before and after any Index operation | IX-1 |
| **No AI**: with no model, search, candidates, mentions and counts are complete | IX-5 |
| **Language**: the same routing and staleness on the Spanish and English test books | IX-7 |
| **Limit**: a simulated month of use never passes the limit; jobs above 5 % wait | IX-10 |
| **Interrupted**: kill the process during each kind of job; restart; result equals a clean build | 6.5 |

The test books are public-domain novels, one Spanish and one English, with their scenes
marked, plus a short invented book with known names, facts, seeded contradictions and
wishes.

### §15.2 Speed

The targets of section 12, measured on the reference laptop at each release.

### §15.3 Quality (needs a model; run in the technical test and before each release)

Measured against the invented book's answer key and a hand-checked sample of the
public-domain ones:

| Measure | First target |
|---|---|
| Names found (recall) / correct (precision) | 95 % / 90 % |
| Kind of name correct | 90 % |
| Facts correct, with the right source paragraph | 85 % |
| Seeded contradictions found / points that are right / false points per 100 pages | 55 % / 85 % / at most 2 |
| Wish states correct | 80 % |
| Questions from a fixed list answered correctly | 85 % |

The contradiction targets follow the best published result on long stories (1.1,
ConStory-Bench: 55 % found, 88 % right). Precision comes first: a writer forgives a
missed point more than a wrong one.

We also run ConStory-Bench's own method (one model reading the whole text) on our test
books as the baseline to beat. Our expected advantage is on long books: comparing stored
facts does not depend on how much text a model can read at once. Our limit is extraction:
a fact the scene step misses is never compared. Both are measured, not assumed.

These numbers are also how we choose the local model and the instructions.

## §16 What other parts of Libreto get from it

The Index is a package of its own (`libreto-index`), with no dependency on the app's
interface, its own tests and its own version. It lives in the libreto repository while
v1 is built and can move to its own repository unchanged when another program needs it.
It is used by the app, the command line and Connect Claude alike:
`search`, `entry`, `scene`, `paragraphs`, `facts`, `notes`, `pending`, `pack`,
`estimate(job)`, `rebuild(ask_again?)`, `status` (queue, what is out of date, spending).
The app shows the Canon, search, Pending and the Prompter from these calls only.

## §17 Questions for the reviewer

1. **Confirming names.** Confirm a name automatically after three scenes with the same
   kind (with a quiet line and Undo), or always wait for the writer? Recommendation:
   automatically, because the Canon is meant to fill itself.
2. **Stored model answers with the book.** Keep them only on this computer (as now), or
   also inside the `.libreto` one-file copy, so another computer does not pay again for
   the first Index? Recommendation: include them in the copy, as an option on by default.
3. **Who knows what.** Keep the `knowers` field in v1? It costs little and matters for
   mysteries and the game. Recommendation: yes.
4. **Portraits.** Made at idle for every listed entry, or only when a page is opened?
   Recommendation: listed entries at idle within the limit; folded ones only when opened.

> [!NOTE]
> **Review note** on _“Stored model answers with the book. Keep them only on this computer (as now), or also i…”_
>
> Ok, but let's add an option, maybe someone does not want to share chats.

> [!NOTE]
> **Review note** on _“Portraits. Made at idle for every listed entry, or only when a page is opened? Recommen…”_
>
> Ok.

> [!NOTE]
> **Review note** on _“Who knows what. Keep the knowers field in v1? It costs little and matters for mysteries…”_
>
> Yes.

> [!NOTE]
> **Review note** on _“Confirming names. Confirm a name automatically after three scenes with the same kind (w…”_
>
> Auto.
