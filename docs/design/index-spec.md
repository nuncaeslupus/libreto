# Libreto: the Index, specification v2

**Status**: (v3) v3 draft (proposed, not yet reviewed). Previous: v2 approved (2026-12-10, revision 2) without annotations on revision 2; revision 1 notes in `reviews/13-index-spec-v1/libreto-index-spec-v1-2026-12-10-0129-notes.md`
**Revision**: 2

The Index is Libreto's local, continuously updated knowledge of one book and its
Notebook. The Canon is a view of it, the Prompter answers from it, and Pending is fed by
it. This document specifies what the Index holds, how it is built and kept fresh, what
it costs, and how we prove it works. It is a new design. literary-critic was read for
ideas only; no code or format is reused.

Inputs: what existing systems teach (1.1), the decisions of the four d9 rounds (`core-rethink-d9.md` to `core-rethink-d9-r4.md`,
part B1 of rounds 2, 3 and 4 above all), `storage.md` and `app-type.md`.

Rules are numbered `IX-n` so tests, code and later documents can point at them.

### What changed in v2

v1 got 22 notes (reviewed copy: `reviews/13-index-spec-v1/libreto-index-spec-v1-2026-12-10-0029-reviewed.md`).
Each answer below points to the section that now carries it.

| Note | Answer | Where |
|---|---|---|
| IX-4: decisions cannot come from the text | Right: decisions are the writer's data, kept in the book. The Index does not hold them; it reads them on every build. Rule reworded. | 2 |
| When the AI needs more, a second turn or a tool? | A tool call inside the same answer. Each round trip is one more model call, counted; at most three per answer. | 11.1 |
| Does every hash change when a paragraph changes? | The hashes up the chain do (microseconds of plain code). What matters is what is remade, and that is decided by each record's own inputs, which stop early. | 3.2, 6.2 |
| "—You're right —he told her." | One paragraph, a dialogue line. Plain code stores the text and that it is dialogue; the scene step says who speaks and to whom, and who "he" and "her" are. | 4.2 |
| Undefined places, dreams | Place can be named, described or unknown; each scene has a mode (real, dream, imagined, flashback, story within the story). Facts from dreams are not compared as true. | 4.2, 9.1 |
| What does "merged" mean? | Reworded: each scene keeps its own line; they are not combined into one description. | 4.2 |
| Flashbacks and time jumps | Story time is kept apart from book order; states close in story order, never in book order when story time is unknown and the scene is a flashback. | 4.2, 4.3 |
| A scene that only says "him" | The scene step receives a short hand-over from the previous scene: point of view, place, time and who was present. Still one scene of text per call. | 6.1 |
| "Lena was blonde in earlier versions" | New: a journal of fact changes, with dates. | 6.6 |
| Idle | No typing or clicking for two minutes; in the background for two minutes, not one second. | 6.5 |
| Dates with a portrait | Dates are kept as story time now; "moments" as Canon entries come with the timeline module. | 8.2 |
| Misspelled names | Yes: a form one or two letters away from a confirmed name becomes a point "Possible typo", fixed in one click. | 8.7 |
| A character renamed by hand | Noticed: same paragraphs, old name gone, new name there. Libreto offers to move the entry. | 8.8 |
| "Are Jackson and the inspector the same person?" | Yes, as a quiet question in Pending, only when the model is unsure. | 8.4 |
| Two entries with the same name | Allowed: entries have ids, names are not unique. | 8.9, 11.1 |
| Gold index made by hand | Agreed; it is now the core of the quality tests, with its cost. | 15.3 |
| Derived data not backed up? | The database is not; paid model answers now are, inside the book, unless the writer turns it off. | 12 |
| Notice of large updates | Yes. | 14 |
| Questions 1–4 | Auto; option kept (and conversations apart); `knowers` yes; portraits as proposed. | 8.3, 12, 4.3, 7 |

## 1. Purpose and scope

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

### 1.1 What existing systems teach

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

## 2. Ground rules

These rules hold for every part of the Index. Each has a test in section 15.

| # | Rule |
|---|---|
| IX-1 | **The writer's data and the derived data are kept apart.** The writer's data is kept in the book's files and is never changed by the Index. Derived data can be thrown away and made again at any time. |
| IX-2 | **Nothing derived is ever patched.** When an input changes, every derived record that rests on it is thrown away and made again, whole. |
| IX-3 | **Growing step by step gives the same Index as a full pass**, given the same model answers (section 6.4). |
| IX-4 | **The writer's decisions survive every rebuild.** They are not in the Index: they are the writer's data, kept in the book, and every build reads them. A dismissed point stays dismissed; a confirmed name keeps its picture. |
| IX-5 | **Without any AI, the Index still works**: search, names (as candidates), mentions, counts and appearances. |
| IX-6 | **The AI never reads the book whole to answer.** It gets a short pack and asks for more through Libreto's commands. |
| IX-7 | **Rules decide by structure, not by words.** Which model answers, what is out of date and what is a candidate never depend on the language of the book. |
| IX-8 | **Everything stays on the computer** except the package of a call to the AI provider the writer chose (section 13). |
| IX-9 | **Upgrades only add.** A new version of Libreto may add to the book's files after a backup; it never rewrites the writer's data. |
| IX-10 | **The writer sees the cost before it is spent**, for any job above a small threshold, and a monthly limit is never passed. |

## 3. What the Index reads

### 3.1 The writer's data (inputs)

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

### 3.2 Units and identities

- **Paragraph.** Every paragraph has a stable id, kept in the scene file, that survives
  edits, moves and reordering. A new paragraph gets a new id; splitting one keeps the id
  on the first half. Each paragraph has a **content hash** (of its normalized text).
- **Scene.** The unit of AI work. Its id comes from storage. Its hash is the hash of the
  list of its paragraph hashes, in order.
- **Chapter and book.** Their hashes are made from the scene hashes beneath them, in
  binder order.
- So one edited paragraph changes the hashes of its scene, chapter and book. That is
  plain code and takes microseconds. It does not mean everything is remade: each derived
  record has its own inputs, and the chapter summary, for example, rests on the scene
  cards, not on the text. If the new scene card equals the old one, nothing above it is
  remade (6.2, early cutoff).
- A scene with no explicit breaks is the whole chapter. A chapter longer than 6,000
  words without breaks is cut, for the Index only, into slices at paragraph boundaries
  of about 3,000 words, so no AI step receives an oversized input. Slicing depends only
  on the chapter's text, so it is the same in both build modes (IX-3).

(v3) **The chapter as the unit of the AI call.** The proof of concept (`spikes/index-poc/`)
made one small-model call per chapter, not per scene. Plain code first prepares the
chapters: it splits on chapter lines (roman or arabic numerals, alone or after a chapter
word in a few languages), drops tables of contents, keeps a book's parts, numbers every
paragraph and trims the licence text that public-domain editions carry. Whether this
replaces the scene as the unit of 3.2 and 6 is open (17).

## 4. What the Index holds

Every derived record carries the same envelope:

| Field | Meaning |
|---|---|
| `id` | Deterministic: made from the record's kind and its defining inputs (never a counter), so both build modes give the same ids. |
| `inputs` | The fingerprint: a hash of every input it was made from, the producer's version, and for AI results the model and the instructions version. |
| `layer` | 0, 1 or 2 (section 5). |
| `sources` | The paragraphs it rests on. |
| `made` | When it was made. Not compared by the equality test. |

### 4.1 Text records (layer 0)

| Record | Content |
|---|---|
| Search index | Full-text index of paragraphs and notes, accent- and case-insensitive. |
| Name candidate | A form that looks like a name (section 8.1), with its count. |
| Mention | Entry or candidate, paragraph, offset, the form used (name, alias, title). |
| Appearance | Entry, scene, number of mentions, whether it speaks, whether it is the point of view (when known). |
| Counts | Words per scene, chapter and book; mentions per entry per chapter. |

### 4.2 Scene card (layer 1)

One per scene (or slice):

- A summary of at most 60 words.
- **Mode**: real, dream, imagined, flashback, story within the story, or unclear. A
  flashback is real, only told out of order: its facts are compared like any other,
  placed by story time. Facts from a dream, an imagined scene or a story within the
  story are kept but marked, and not compared as true (9.1).
- **Point of view.**
- **Place**: a named place (an entry), a described one ("a white room"), or unknown.
- **Story time**: absolute ("May 1987"), relative to another scene ("ten years
  before"), or unknown. It is kept apart from the scene's place in the book, so
  flashbacks and time jumps are ordered by story time.
- **Dialogue lines.** A paragraph is a dialogue line when plain code sees the marks of
  speech (dash, quotes). For each, the scene step records who speaks and to whom, by
  entry: in "—You're right —he told her.", that "he" is Kit and "her" is Lena. Plain
  code stores the paragraph and that it is speech; the speaker, the listener and the
  people meant by pronouns come from the model, with the paragraph as source.
- The entries present, and new name candidates with their proposed kind.
- For each entry present, one line on its state in this scene ("Lena, wounded, hides
  that she knows Kit"). Each scene keeps its own line; the lines are not combined into
  one description that would lose the earlier ones. So the Canon can show how a
  character changes along the book (1.1, E²RAG).
- The facts the scene states (4.3).
- Open questions the scene raises and answers it gives, as short lines tied to
  paragraphs. These feed chapter summaries and wish checks.

(v3) **Structure card.** Beside the facts, the chapter call records how the chapter works.
Every entry rests on paragraphs:

| Field | Content |
|---|---|
| modes | Stretches that are not plain present action: memory, dream, wish, fear, imagined, told, letter, hypothetical, alternate |
| when | The time words of the text, and before, after or during what |
| names | Every name, nickname or description used for someone, and who it is if the chapter says |
| knowledge | Who learns, knows, does not know or acts on what |
| secrets | Acts done alone or out of sight, with `seen_by`: everyone the text puts there |
| states | A change that lasts: dies, leaves for good, is lost, destroyed or sold, marries |
| recalls | An earlier scene as a character remembers or retells it here |
| threads | What is opened (promise, appointment, debt, question, object shown with care) and what is shown settled |
| unshown | Events the text refers to as already told that may never be shown |
| voice | How a character speaks |
| draft | Writer's notes, version markers, cut sentences, typos, repeated passages |

(v3) The card also keeps the point of view and where it slips, and passages that reveal
something that changes how earlier ones read.

### 4.3 Facts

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
`until` is derived, so it is remade with everything else. States close in story order
when story time is known. When it is not, book order is used, except for scenes marked
flashback or with a relative time, whose states close nothing.

`knowers` exists because mysteries, and Libreto's game modules later, turn on who
knows what. It is filled only when the text says it; it is never guessed.

(v3) **Claims, as tested.** The chapter call writes dense claims: one per checkable
statement, with no upper limit (a long chapter may give 150 to 300), including facts said
in passing and relations that imply a fact about someone else. Each claim has `subject`,
`text` (a short self-contained statement), `quote` (the words of the text), `said_by`
(narrator, or the character who says or believes it), `kind` (trait, state, event,
relation, time, count, place, cause, object, knowledge) and its paragraph. The POC
compared claims as sentences and used no property list. v3 proposes claims as the stored
form of a fact, with `property`, `value` and `until` filled only where the Canon needs
them. Several chapters in one call lost facts; keep one chapter per call.

### 4.4 Summaries and portraits (layer 2)

- **Chapter summary**: made from its scene cards, never from the text. At most 120 words.
- **Book card**: about one page. Premise, cast in one line each, chapter list with one
  line each, count of pending points. It opens every conversation (section 11).
- **Portrait**: the Canon page of an entry. A few paragraphs of prose with links to the
  scenes; every sentence rests on one or more facts or scene cards, and its sources are
  kept so the writer can jump to them. Made from facts and scene cards, never from the
  text.

### 4.5 Findings (layers 0 to 2)

| Finding | Made by | Shown in |
|---|---|---|
| New name? | Layer 0 candidate, typed by layer 1 | Quietly in the text and the Canon |
| Possible contradiction | Layer 0 narrows, layer 2 judges | Pending |
| Wish state (open, looks done, at risk) | Layer 2, when its scenes change | Pending and the note |
| Note filing (About, Where) | Layer 1 | The note, with one line and Undo |

A finding is not a decision. If the writer dismisses it, a decision is written to the
book (section 10) and the finding stops showing.

### 4.6 Context pack

Made by plain code in milliseconds, for wherever the writer is (section 11.2).

## 5. The three layers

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

## 6. How the Index is built and kept fresh

### 6.1 Two steps

Everything derived comes from two pure steps.

1. **Scene step.** `scene_step(scene text, hand-over, confirmed names, decisions that
   touch names, versions) → scene result` (mentions, appearances, candidates, scene
   card, facts). It reads the text of one scene and nothing else.
   The **hand-over** is a few lines taken from the previous scene's card: point of view,
   place, story time and who was present at its end. It solves scenes that only say
   "him". It is an input like any other, inside the fingerprint, so both build modes
   stay equal. Because it changes rarely, editing one scene seldom reaches the next
   (early cutoff). What a scene still cannot resolve is recorded as unresolved ("a man,
   not named") and the join step matches it with the scenes around it.
2. **Join step.** `join(all scene results in book order, confirmed names, decisions,
   versions) → entries, summaries, book card, portraits, findings`. It never reads the
   text.

Inside each step, every record is a function of its inputs only: no clock, no random
choice, no dependence on which scene was processed first. Sets are sorted before use.
Ids are made from content (section 4).

### 6.2 Fingerprints decide what is out of date

Each record stores the fingerprint of its inputs. When anything changes, Libreto
recomputes fingerprints from the bottom up (paragraph, scene, chapter, book; entry from
its scene results) using plain code. A record whose stored fingerprint differs from the
new one is out of date and is remade whole (IX-2). Records whose sources disappear are
dropped with them; there is nothing to clean afterwards.

This is the same method build systems and code editors use (1.1, Salsa): work is reused
only when its inputs are identical, so reuse can never change a result. Two refinements
from the same source:

- **Early cutoff.** When a record is remade and comes out equal to the old one, nothing
  above it is remade. Fixing a comma changes the paragraph's text, so plain
  code updates its offsets and search at once; but if the text sent to the model is the
  same once spaces and typographic quotes are normalized, the stored model answer is
  reused and no call is made. Punctuation that can change meaning (a comma, a question
  mark) is part of the model's input. A scene edit whose new scene card equals
  the old one costs one small call and no chapter, book or portrait call.
- **Durability.** Inputs are grouped by how often they change: the text (every
  keystroke), notes, decisions and confirmed names (a few times a day), settings and
  versions (rarely). A keystroke only checks what depends on the text.

**Small edits wait.** When the words of a scene changed by less than 2 % and no name
changed, its new scene step waits for idle or the end of the session instead of running
on leaving the scene. The scene card is marked "slightly out of date" meanwhile. Once
the queue is empty the Index is again exactly what a full pass would give (IX-3); in
between, it is a little behind, never wrong in a different way.

### 6.3 Model answers are remembered by fingerprint

Model answers are not deterministic: asking twice may give different words. So every
AI result is stored under the fingerprint of what was sent. Asking again with the same
fingerprint reuses the stored answer instead of calling the model. This is what makes
IX-3 hold with a real model, and it is also the largest saving of tokens: undoing an
edit, or editing a scene and putting it back, costs nothing.

### 6.4 Growing step by step equals a full pass

Given 6.1 to 6.3, the Index built by any sequence of edits equals the Index built in
one pass over the final text, record for record, ignoring only the `made` time. Two
cases differ on purpose, and both are visible to the writer:

- **"Rebuild the Index, asking again"** (Tools) forgets stored model answers and asks
  anew. Results may be worded differently. The cost is shown first.
- **A new version** of a producer or of the instructions changes fingerprints, so the
  affected records are remade (section 14).

The test that proves IX-3 is in section 15.1.

(v3) **Measured chain update (proof of concept).** Each product records the hashes of what
it was built from. After an edit, plain code lists what is stale: the chapter calls of the
changed chapters; new cast names, joined by code to the one entity that already holds the
name (only the rest go to the large model); and, for the sweep, a delta: per changed
entity, its new claims, the old claims that share a word with them, and those pairs as
"same topic" groups. Old contradiction flags on changed chapters are dropped and remade.
On a 19,000-word book with one chapter edited, the sweep read 36,000 characters in 2 calls
instead of 295,000 in 11, and found the same contradictions on that chapter. Rebuilding a
whole entity's file would not do: the main character's file changes on almost any edit.
The delta resolve call and a delta story pass are not built yet.

### 6.5 Ordering, idle work and interruptions

- Work is queued by priority: what the writer is looking at, then the scene they just
  left, then summaries above it, then the rest of the book in reading order.
- Idle means no typing or clicking for two minutes, or the window in the background for
  two minutes. A quick switch to another window is not idle.
- Every job checks, before saving, that the fingerprint of its inputs is still the
  current one. If the scene changed while the model was working, the result is stored
  under its own fingerprint (it may be useful after an Undo) but not shown, and the
  scene is queued again.
- Each scene result and each join record is saved in its own transaction. A crash
  loses at most the job that was running; on restart, the queue is rebuilt from the
  fingerprints.
- Libreto also compares the Index with the text when idle (round 4). A mismatch is
  logged and fixed by remaking the records involved.

### 6.6 A journal of changes in the book

Each time a scene step replaces a scene's facts, plain code compares the old and new
facts and writes what was added and removed to a journal, with the date and the History
snapshot it belongs to. It costs no AI. History itself (the snapshots of the text) is
Libreto's, part of the writer's data; the Index only reads it and points at it. So the Prompter can answer "Lena was blonde in
earlier versions; she is brunette since May 5", and Pending can say when a fact that a
note relies on disappeared. The journal is kept with the stored model answers (12). If
it is lost, it can be remade from History snapshots, at the AI cost shown first.

### 6.7 The book pass as tested (v3)

(v3) The join step of 6.1, as the proof of concept ran it:

| # | Step | Who |
|---|---|---|
| 1 | Prepare the chapters (3.2) | Plain code |
| 2 | One call per chapter: claims (4.3) and structure card (4.2) | Small model |
| 3 | Cast input: every name of every chapter with its forms and a few claims | Plain code |
| 4 | One cast for the whole book | Large model |
| 5 | One dossier per entity; claims are linked by subject, by relation ("the wife of X" reaches X) and by mention ("X struck Y" reaches Y). Each dossier opens with a list of same-topic groups across chapters | Plain code |
| 6 | A same-detail dossier (rare words shared by claims of different entities) and a time and counts dossier | Plain code |
| 7 | Sweep: find every contradiction, one call per batch of about 30,000 characters of dossiers | Large model |
| 8 | Checks: writer's notes left in the text, repeated paragraphs, name spellings | Plain code |
| 9 | Pairs to compare: what follows a change of state, a secret's later appearances, a retelling and its scene | Plain code |
| 10 | One story pass: story order, versions, identities, threads, portraits and the list of issues | Large model |

(v3) The story pass keeps every sweep flag as an issue unless quoted paragraphs show that
the facts agree, and leaves out what it checked and found consistent. Unlike 4.4, the
sweep and the story pass may read single paragraphs on demand (never the whole book,
IX-6).

(v3) **Principle: code finds candidates, models judge.** Code picks what to compare by
names and by how rare words are in this book, with no word lists, so it does not depend
on the language. The POC's plain checks still carry a short list of common words and
note markers (as 8.1 does); product code keeps such lists out of candidate finding where
it can. Instructions to models use placeholders only (cNN, "X", "Y"), never content from
a real book.

## 7. What is refreshed when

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

## 8. Names and the Canon

### 8.1 Finding candidates (layer 0)

Plain code notices a **candidate**: a capitalized word or group of words that appears
at least twice and not only at the start of sentences, or any form already in the
confirmed list. The only language-dependent part is a short list of common words per
language (articles, weekdays, months) that are never candidates. Plain code does not
decide what a candidate is (round 4).

### 8.2 Typing them (layer 1)

The scene step proposes, for each candidate in the scene, a kind (character, place,
object, group, other, or not a name) and possible links (alias of, same as). It also
finds names without capitals, such as "the golden cross", when the text treats them
as names. Until the writer or the rules confirm one, it shows quietly as "new name?".

Dates are not entries in v1: they are kept as story time (4.2) and found by search.
"Moments" as Canon entries, with their own page, come with the timeline module.

### 8.3 Confirming

A name becomes confirmed when the writer confirms it, or automatically when it is
proposed with the same kind in three or more scenes and the writer has not said
otherwise (settled in v1 review), with a quiet line and Undo. Confirmed names, their aliases, kind and picture are the
writer's data (IX-1).

### 8.4 Merging and separating

"Same as" and "not the same as" are decisions (section 10). Aliases are matched as
whole words, longest form first. A title ("the inspector") counts as a mention only in
scenes that also name the entry, or where the writer linked the title to it.

When the scene step is unsure whether two names are one person ("Jackson" and "the
inspector"), Libreto asks, as a quiet question in Pending: "Are Jackson and the
inspector the same person?" Yes / No / Not yet known. The answer is a decision. It asks
only when unsure, and at most a few at a time.

### 8.5 Listed and folded

Each entry gets a weight from plain code: mentions, scenes it appears in, scenes where
it speaks or is the point of view. The Canon lists entries by weight and folds the rest
under "Minor (n)". The cut is the smallest of: the top 30, or the entries that together
hold 90 % of all mentions. The writer can pin a minor entry up or send a listed one down;
both are decisions. Every entry, listed or folded, is found by search and by clicking it
in the text.

### 8.6 Gone from the book

When no mention of a confirmed name is left, its entry moves to "No longer in the book"
with its picture and aliases, and comes back intact if the name is written again.

### 8.7 Misspelled names

Plain code compares every candidate with the confirmed names. A rare form one or two
letters away from a frequent confirmed name ("Lnea", "Lean" beside "Lena") becomes a
point "Possible typo: Lnea → Lena", with one-click fix as a suggestion. Real near-pairs
(Lena and Elena) are settled with "Not a typo", a decision.

### 8.8 A character renamed by hand

If the mentions of a confirmed name disappear and a new candidate appears in the same
paragraphs, at the same places, plain code sees a rename. Libreto offers "Did you
rename Kit to Kip?"; yes moves the entry, its picture, aliases and decisions to the new
name. Renaming with Libreto's own command does this directly.

### 8.9 Two entries with the same name

Allowed: two characters can both be "Juan", or both "the policeman". Entries have ids,
and names are not unique. In the Canon and in answers they are told apart by a label:
"Policeman 1", "Policeman 2" by default, which the writer can change ("the young
policeman"). The label is the writer's data; the text is not touched. When the writer says there are two (a "not the same" decision, splitting the
entry), the scene step tells which one each mention is, from context; unclear mentions
are left to the writer as a quiet question.

## 9. Facts, contradictions and wishes

### 9.1 Possible contradictions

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

(v3) **Change proposed to steps 1 and 2.** Pairing only facts with the same property missed
contradictions stated under different properties (the cause of a death against the object
used). The tested path replaces the narrow pairing with the dossier sweep and the pairs of
6.7: code gathers everything about an entity, a shared topic or a rare detail, and the
large model compares within it. A finding names the entity, the paragraphs, one line of
explanation and a confidence. Step 3 stands.

### 9.2 One character, two names

Beyond typos (8.7), a character may be called by two different full names in
different places: the lawyer is "Arturo Gómez" in chapter 2 and "Rogelio Sánchez" in
chapter 11. Plain code narrows the candidates: two entries that share a role that only
one person should hold (the same `occupation` with the same `object`, as "lawyer of
Lena", or the same family relation, as "Lena's father"), that never appear in the same
scene, and whose scenes do not overlap. The large model then reads both with their
scenes and answers: same character, different characters, or cannot tell. "Same
character" becomes a point in Pending quoting both places, with "Use one name" as a
suggestion. The answer is a decision, so a "different characters" never comes back. The
gold index (15.3) seeds cases of this kind.

(v3) Two characters may share a name. Before a clash between them is reported as an error,
surname, role and family are checked, and a use that could be either is asked about. This
is still a weak kind (15.3).

### 9.3 Wishes

A wish is a note with a To do about the text ("By chapter 10 the reader must know that
Lena fears water"). When a scene changes that mentions what the wish is about, the large
model reads the wish with the relevant scene cards and facts and answers: still open,
looks done (with the paragraphs), or at risk (with the reason). "Looks done" marks the
To do done with a one-line notice and Undo (round 2, notes that look after themselves).

## 10. The writer's decisions

Kept in `canon/decisions.yaml`, one entry each, with its date:

| Decision | Recorded as |
|---|---|
| Confirm a name, set its kind | In `canon/names.yaml`, with a stable entry id; the name and label are only for display |
| Alias of, same as, not the same as | Pair of entry ids |
| Pin up, send down | Entry id and choice |
| Dismiss a point | Subject (entries involved, property) and kind |
| Don't suggest this kind of thing | Kind, optionally limited to one entry |
| Wish done or reopened | Note id |

**How a dismissal is matched.** A new point is hidden if a dismissal exists with the
same kind and the same subject: the same entries and the same property, whatever the
values and wording. Dismissed points are visible again only from Pending ▸ Dismissed,
where a dismissal can be undone.

Decisions are inputs of the join step (and of the scene step, for those about names),
so they are applied again after every rebuild (IX-4).

## 11. Answering the writer

### 11.1 The package of each question

Every question sends a fresh, short package (round 4): the book card; Libreto's own
summary of the conversation so far; the last few exchanges; the context pack; and the
question. The provider's session is discarded afterwards. The model can ask for more
through Libreto's commands. These are tool calls inside the same answer, not a new turn
of the conversation: the writer sees one answer. Each round trip is one more model call,
counted in the cost; an answer may make at most three, and the pack is built so that
most answers need none.

| Command | Returns |
|---|---|
| `search(words)` | Paragraphs and notes, with their place |
| `entry(name or id)` | Entry, aliases, appearances, facts, portrait; all of them if the name is shared |
| `scene(id)` | Scene card |
| `paragraphs(ids)` | The text of those paragraphs |
| `facts(subject, property?)` | Facts with sources |
| `notes(about?)` | Notes and their To do state |
| `pending(kind?)` | Open points |

Every command result has a size limit and says when it was cut.

### 11.2 The context pack follows the writer

The pack holds: the current scene's card, the entries it mentions (one line each plus
their facts in this scene), the notes and pending points about them, and the paragraph
or selection under the cursor.

Round 3 asked whether the pack should follow every paragraph. The answer is yes, because it
costs nothing: the pack is built by plain code from the Index in milliseconds and no
model is involved until the writer asks. The scene part is prepared on changing scene;
the paragraph part is added at the moment of asking. Target: pack ready in under 50 ms
(section 12). The measurement in the technical test confirms or corrects this.

### 11.3 Which model answers

The rules look at what a question touches, never at its words (IX-7). As in LightRAG
(1.1), a question is answered at one of two levels: specific (entries, scenes,
paragraphs) or broad (chapter summaries, the book card).

- **Small model** if the pack and one command round can answer it: one entry, one
  scene, a lookup.
- **Large model** if it touches several chapters or the whole book, asks for a
  judgement, or the small model hands over (it may answer "I need the large model").
- The writer can always pick the large model for one question.

Most questions are answered in one call, and the answer is shown as it is written.

## 12. Storage and performance

**Where.** The Index is a single SQLite database with its full-text search, in the
computer's cache folder, keyed by the book's own id (round 3: the book's identity is
inside its files), as `storage.md` §9 decided. Nothing derived is written into the
book's folder, so cloud backup of the book never copies a database while it changes.

**What is backed up.** The database is not backed up and does not need to be: it is
remade from the book. The paid part is different. Stored model answers (6.3) and the
journal (6.6) are kept **inside the book's folder**, in `.libreto-ai/`, as files that
are only ever added to, one per scene and kind. Files that only grow are safe for cloud
backup, so they travel with the book: another computer or a restored backup does not
pay again. A Book setting, "Keep AI work with the book", is on by default; off, they stay
only on this computer and out of the one-file copy. Conversations are a separate
choice: "Include conversations in the copy", off by default.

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

## 13. Cost, limit and privacy

### 13.1 Calls per action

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

(v3) **Cost per book, as measured in the proof of concept.** A full pass is one small call
per chapter, one large call for the cast, one large call per sweep batch and one large
story call. Code steps cost nothing.

| Book | Small calls | Large calls | Dossiers swept |
|---|---|---|---|
| About 20,000 words (14 chapters, 108 entities) | 14 | 13 (cast, 11 batches, story) | 11 batches of about 30,000 characters |
| About 110,000 words, earlier and lighter dossiers | one per chapter | about 12 (cast, about 10 batches, story) | about 300,000 characters |
| 22 chapters, 2,358 paragraphs, 288 entities (word count not recorded) | 22 | 27 (cast, 25 batches, story) | 766,000 characters |

(v3) Cost scales with the number of entities, not only with words: mention links copy a
claim into several dossiers. The large-model estimate of 13.1 (about 100,000 tokens) is
too low for this path; the sweep of the third book alone is roughly 200,000 input tokens
(estimated from characters). Token use and money were not measured.

### 13.2 The monthly limit

- The writer sets a monthly limit in Book settings, in tokens or, for pay-per-use, in
  money. Libreto counts every call it makes.
- Any job estimated above 5 % of the limit (or a first full Index) shows its estimate
  and waits for a yes.
- At 80 % a quiet notice appears. At 100 %, every remote AI call stops, questions
  included, until the writer raises the limit or the month ends; the notice offers
  "Raise the limit" in one click. Layer 0, and layer 1 on a local model, go on as always.
- The cost of each answer is visible on hover.

### 13.3 What leaves the computer

Only the package of a call, sent to the provider the writer chose. With a local model,
layer 1 sends nothing. The first full Index with a remote model sends the whole book
scene by scene, so its confirmation says so in plain words.

## 14. Versions and upgrades

- The database carries a schema version; a Libreto that finds an older one rebuilds
  the Index from the book, reusing stored model answers whose fingerprint still
  matches, which is all of them unless instructions changed.
- Each producer (layer 0 code, layer 1 instructions, layer 2 instructions) has a version
  inside the fingerprint. A new version makes its records out of date.
- Out-of-date records that cost AI are remade little by little, as scenes are visited,
  or all at once if the writer asks; if that costs AI use, Libreto says how much first
  (round 4).
- When an upgrade, or a change of AI, leaves more than a tenth of the AI work out of
  date, a one-line notice says so, with the cost: "Update now", "Little by little" or
  "Later".
- The book's files are changed by an upgrade only to add (a new folder, a new field),
  after a backup (IX-9).

## 15. Proof

### 15.1 Tests of the rules (run in CI, no AI needed)

The model is replaced by a deterministic stand-in whose answer is a function of what it
receives.

| Test | Proves |
|---|---|
| **Same result**: build the test book by random sequences of edits (type, delete, move scenes, split and merge, undo) and build the final text in one pass; compare every record except `made` | IX-3 |
| **No leftovers**: delete every mention of an entry, or a whole chapter; nothing derived refers to a missing paragraph | IX-2 |
| **Decisions survive**: dismiss, confirm, pin; throw the Index away; rebuild; same decisions applied, same points hidden | IX-4 |
| **Files untouched**: hash the writer's files (text, notes, `canon/`, reviews, settings) before and after any Index operation; `.libreto-ai/` may only gain files | IX-1 |
| **No AI**: with no model, search, candidates, mentions and counts are complete | IX-5 |
| **Language**: the same routing and staleness on the Spanish and English test books | IX-7 |
| **Limit**: a simulated month of use never passes the limit; jobs above 5 % wait | IX-10 |
| **Interrupted**: kill the process during each kind of job; restart; result equals a clean build | 6.5 |

The test books are public-domain novels, one Spanish and one English, with their scenes
marked, plus a short invented book with known names, facts, seeded contradictions and
wishes.

### 15.2 Speed

The targets of section 12, measured on the reference laptop at each release.

### 15.3 Quality (needs a model; run in the technical test and before each release)

**The gold index.** For two public-domain novels (one Spanish, one English) and the
invented book, a reference Index is made by hand: the large model works slowly, in
several passes, with the whole book, and a person checks a sample. This is a one-off
cost of roughly 1 to 2 million tokens per novel. Libreto's own Index is then compared
with it, record by record; every gap becomes a test or a change in the instructions,
and new ideas go to the backlog. It is redone when the instructions change a lot.

Measured against the gold index:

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

(v3) **Measured so far**, held-out first runs only (a book or novel not looked at before
the run). The pipeline changed between rows, so rows are not directly comparable. Extras
are issues beyond the planted ones, graded real / arguable / false.

| Book and path | Planted contradictions found | Traps flagged | Extras |
|---|---|---|---|
| Published novel A, sweep only, early version | 7 of 20 | 0 of 3 | none |
| Published novel B, sweep | 12 of 20 | 0 of 3 | 1 / 0 / 0 |
| Published novel C, sweep | 15 of 20 | 0 of 3 | 2 / 0 / 1 |
| Published novel C, full path | 18 of 20 | 0 of 3 | 11 / 3 / 5 |
| Published novel D, sweep | 15 of 20 | 0 of 3 | 1 / 1 / 0 |
| Published novel D, full path | 15 of 20 | 0 of 3 | 2 / 6 / 9 |
| Published novel E (English, unknown to the model), full path, one call per chapter | 15 of 20 | 1 of 3 | 17 / 12 / 12 |
| Trap novel, 19,000 words, full path, one call per chapter | 18 of 18 | 1 of 6 | 4 / 7 / 1 |

(v3) Three other trap novels scored every planted case, not only contradictions:

| Trap novel | Found / partial / missed | False alarms and extras |
|---|---|---|
| F (35 entries, 3 of them traps) | 29 / 4 / 1 | 1 false alarm on the key; 7 extras, 3 real, 4 false |
| G (67 entries) | 55 / 9 / 3 | 1 extra, real, in the writer's list |
| H (35 entries, 4 of them traps; structure and story steps only) | 30 / 1 / 0 | no trap flagged; 2 false alarms |

(v3) Later re-runs of novels D and E and of the 19,000-word trap novel, after fixes, are
not held out and are not listed. The targets above are not yet shown to be met: false
points per 100 pages and fact accuracy were not measured, and the gold index was not made.

(v3) **Weak kinds**: knowledge timing (who knows what, and when), retellings, trait
reversals, names of minor relatives, and two characters with one name.

(v3) **Knowledge ledgers.** Plain code lays out, per person and in book order, where they
are, what they say (with the quote), learn, know and witness; one large-model call per
batch of ledgers checks whether each person could know what they say or act on, and
searches the book for where the fact first appears. In the POC this found 6 of 9
knowledge errors in three books (Portuguese, French, Italian) that the sweep had missed,
with no false flag; the held-out Italian book went to 16 of 20 with all 3 knowledge
errors found.

(v3) **Sweep kinds and no silent drops.** The sweep must be told which word facts to
compare (habits and traits, who did what, two names for one role, materials, arrivals,
places), or it compares numbers only. Every flag reaches the writer unless a later step
dismisses it with quotes, checked by code. Italian 16 → 19 and French 11 → 16 of 20,
no trap flagged (not held out: these books showed the gap). Held-out German book after the
change: 16 of 20, no trap, no false alarm.

(v3) **Variance.** One large-model call varies by about 2 of 20 either way, so a quality
claim needs repeated runs; one run per book cannot tell 15 from 17.

### 15.4 Proof method (v3)

(v3) How a quality claim is proved:

- Use public-domain books the model does not know: it must fail a self-quiz on the book.
- An independent examiner plants errors (seeds) and traps (things that look like errors
  and are not), and writes the key before the run.
- Also use trap novels written blind by another model, with their keys.
- Every claim rests on held-out books. A fix made after looking at a book's misses is
  measured again on a new book.
- Graders are blind: they see only the output and the key.
- Issues beyond the key are graded real, arguable or false.
- Instructions carry no content from any test book. Early runs that did were inflated and
  do not count.

## 16. What other parts of Libreto get from it

The Index is a package of its own (`libreto-index`), with no dependency on the app's
interface, its own tests and its own version. It lives in the libreto repository while
v1 is built and can move to its own repository unchanged when another program needs it.
It is used by the app, the command line and Connect Claude alike:
`search`, `entry`, `scene`, `paragraphs`, `facts`, `notes`, `pending`, `pack`,
`estimate(job)`, `rebuild(ask_again?)`, `status` (queue, what is out of date, spending).
The app shows the Canon, search, Pending and the Prompter from these calls only.

## 17. Questions for the reviewer

(v3) v2 added none: the four questions of v1 were answered in the review and are now part
of the text (8.3, 12, 4.3, 7). v3 opens the ones below.

### Open questions (v3)

- (v3) **Batch size against cost.** Batches of 30,000 characters did better than 60,000 on
  one book (measured together with another change), but the sweep is most of the large-model cost. Where is the balance? (Reuse after an edit:
  see the chain update in 6.4.)
- (v3) **Long books.** Does one call per chapter hold for 400-page books with long
  chapters, or must chapters be cut (3.2)? With chapters as the unit, what does a
  one-paragraph edit cost?
- (v3) **Local model.** Can a local model do the chapter call (dense claims and structure
  card) well enough? Not tested.

