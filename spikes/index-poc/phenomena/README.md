# Phenomena audit: what kinds of sentence does the Index lose?

The writer asked how to find every way a book can say something, not only the ones we have
thought of. The method is to read real text at random and count what the Index misses, by
the language device a reader needs to get the fact.

1. `passages.json`: 40 random passages (8 sentences with context, 8 paragraphs and 4 scenes
   of 12 paragraphs, from each of the German run 16 and the Dutch run 17), seed 29.
2. `A.txt`: a strong model lists every fact each passage states **or implies**, one atomic
   fact per entry. It does not see the Index. Each fact has `explicit` and a free `device`
   label (pronoun, ellipsis, group membership, irony…). Output: `A0`–`A3.json`, 951 facts.
3. `B.txt`: a blind grader checks each fact against the stored claims and structure of the
   default (sparse) Index: covered, partial or missing. Output: `B0`–`B3.json`.

| Facts | Covered | Partial | Missing |
|-------|---------|---------|---------|
| all 951 | 26 % | 15 % | 59 % |
| explicit 521 | 37 % | 11 % | 52 % |
| implicit 430 | 14 % | 19 % | 67 % |

By device (51 labels; top ones, missing share): plain statement 239 (49 %), pronoun 80
(57 %), implication 67 (79 %), inference from context 60 (70 %), reported speech 56 (54 %),
title or role for a name 49 (43 %), speech act 41 (61 %), metaphor 36 (64 %), perception 30
(60 %), implicature 27 (74 %), free indirect thought 26 (58 %), irony 26 (73 %), group
membership 20 (40 %), implied presence 19 (74 %), ellipsis 19 (68 %), negation 16,
habitual tense 14, rhetorical question 13 (85 %), time jump 11, causal link 8 (88 %).

Reading:
- Storage loses even plain statements, which confirms the round 7 audit. The dense prompt
  fixes most of these (89 % of atomic facts).
- The new finding is the implicit layer. Implication, implied presence, irony, rhetorical
  questions and causes are missed 70–88 % of the time.
- These devices are the catalogue to work through, most frequent first. Each fix gets a
  trap passage that tests it.

## Round 2: dense prompt with implicit devices

`../claims-step-implicit.md` = the dense prompt plus a section on implicit facts, each
written with `"inferred": true`: pronouns, ellipsis and titles resolved; implied presence
and absence; group members, one claim each (a crowd holds only the people the text places
there); who now knows what; the speech act and what a rhetorical question or irony means;
causes, shown attitudes, free indirect thought, time order. One small-model call per
chapter on the 30 chapters behind the passages (`implicit/extract.txt`): 8,319 claims, 695
of them inferred. A new blind grader (`implicit/grader.txt`) checked the same 951 facts
against them (`implicit/B0`–`B3.json`).

| Facts | Covered | Partial | Missing | Missing before |
|-------|---------|---------|---------|----------------|
| all 951 | 58 % | 19 % | 23 % | 59 % |
| explicit 521 | 79 % | 10 % | 12 % | 52 % |
| implicit 430 | 32 % | 30 % | 38 % | 67 % |

Missing share by device, before → after: plain statement 49 → 11 %, pronoun 58 → 12 %,
reported speech 54 → 5 %, free indirect thought 58 → 4 %, perception 60 → 13 %, speech act
61 → 20 %, title or role 43 → 24 %, implication 79 → 34 %, irony 73 → 35 %, group
membership 40 → 35 %, implied presence 74 → 32 %, implicature 74 → 44 %, rhetorical
question 85 → 54 %, inference from context 70 → 57 %, ellipsis 68 → 58 %, causal link
88 → 75 %.

Reading:
- Most of the gain on explicit facts is density, as in round 7.
- Implicit facts halve their missing share, but 38 % are still missing and 30 % only
  partial. Causes, ellipsis, inference from context and rhetorical questions stay hard for
  a small model reading one chapter.
- Cost: like the dense layer of round 7, several times the claims of the sparse layer.

**Small or large model?** The same prompt with the larger model on the 4 chapters with
the most implicit misses (411 facts, `implicit/sonnet/`):

| Claims by | Missing, all | Missing, implicit 158 | Missing, hard devices 84 |
|-----------|--------------|-----------------------|--------------------------|
| sparse layer | 53 % | 63 % | 69 % |
| small model, implicit prompt | 21 % | 41 % | 46 % |
| large model, implicit prompt | 7 % | 15 % | 18 % |

Hard devices: causes, ellipsis, rhetorical questions, inference from context, implicature,
implication, irony. The rest is mostly a model limit, not a prompt limit. The large model
costs more per chapter, so a mix is worth testing: the small model for the dense layer, the
large one for an implicit pass only.

Next:
- Give the hard devices trap passages, then run the contradiction tests with these claims.
