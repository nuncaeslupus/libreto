# Index proof of concept, run 2 (2026-12-27)

A long, little-known Spanish novel, so memory cannot answer: Armando Palacio Valdés,
*El maestrante* (1893, public domain; Project Gutenberg #30425 through the GITenberg
mirror, Latin-1 converted to UTF-8, Gutenberg header and footer removed). 15 chapters,
1,757 paragraphs, ~88k words (~135k tokens), 3.5 times run 1.

Changes from run 1, decided before or while building the Index: an independent examiner
(a model that read the clean book) wrote the 40 questions and their keys (`exam.json`) and
planned 20 contradictions of 10 kinds plus 3 traps that only look like contradictions
(`seeds-planned.json`); grading by a separate model with the key, answers anonymised and
shuffled (`results/grades.json`, `results/grade-labels.json`); the scene step writes in
the book's language; `join.py` no longer merges on a shared last word (Spanish families
share surnames), no longer treats another entry's own name as an alias, and joins a short
name that begins exactly one longer name.

Layer 1 ran as one small-model call per two chapters (three for the last one), so each
card may have seen the chapter before it.

## Results

| Measure | Index | Whole book | Memory only |
|---|---|---|---|
| Exam, 40 questions (12 fact, 12 across chapters, 8 who knows what, 8 whole book) | 40/40 | 40/40 | 2/40 |
| Planted contradictions found by the check (20) | 5 | 19 | — |
| Traps flagged as contradictions (3) | 0 | 0 | — |
| Other contradictions flagged | 0 | 0 | — |
| Text sent to the model per question | ~1.2k tokens (199k chars over 179 commands for 40 questions) | ~135k tokens (540k chars) | — |

- **Questions: the Index works.** On a book the model does not know, answers from the
  Index alone match a whole-book reading on every question, with about 1 % of the text.
- **Contradictions: the Index check does not work yet.** It found 5 of 20; the whole-book
  reading found 19. Where it fails, in order: the scene step never extracted 7 of the 20
  planted sentences as facts (it writes 15 to 40 facts per chapter and these chapters run
  to 120 paragraphs); name merging split or fused people, so facts about one person were
  not compared; and plain code only pairs facts with the same property name.
- **Name merging** was the weakest part: with last-word merging, father, son and
  daughters with the same surname became one person.

## Blind test

`prueba-a-ciegas-maestrante.html` shows each question with the two answers (Index and
whole book) as A and B in random order. The key is `results/blind-key.json`.
