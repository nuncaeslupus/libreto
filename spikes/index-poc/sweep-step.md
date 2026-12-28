# Sweep step (layer 2): find every contradiction

Input: dossiers, one file per person, place, object or group, plus `tiempo-y-cifras`
(every date, duration and count). Each line is one claim from the book:
`paragraph | statement | «quote»`, with `[dice: X]` when only a character says it.
The lines are in book order. You do not read the book.

A dossier may open with "Same topic in different chapters": groups of paragraphs whose
claims share a rare word (code found them, not a model). Check every group first, one by
one, then compare the rest.

Find EVERY pair (or group) of claims that cannot both be true in the story. Compare each
claim with every other one in the same dossier, whatever kind of fact it is: age with age
and with dates, birthplace with a later mention of where someone comes from, a cause with what is
found later, a family size with the relatives named, a count with a list.
Numbers are the easy part; the misses are words. Give the same care to:
- a habit or trait ("always", "never", "used to", "as usual") and any claim of the opposite;
- who did something, against another account of who did it;
- a name for a role or a relation (a servant, a doctor, someone's mother) and another name
  for the same role;
- what a thing is made of, its kind, colour, size or owner, told twice;
- how and in what state someone arrived or travelled (vehicle, weather, clothes, wounds);
- where a place is, or where someone lives, told twice.

Not a contradiction: a change over time (something that wears out or is replaced, a new job), something a
character says that the narrator shows false or that is clearly a lie or a joke, a figure
of speech, two vague statements that can both hold, two different people with the same
title. When unsure, read the paragraphs with
`python3 <repo>/spikes/index-poc/ix.py <work> paragraphs <ids>` (at most 6
ids a call) and decide from the text. Precision first: a writer forgives a miss more than
a false alarm.

Write a JSON list to the output file:
[{"entity": "<dossier>", "paras": ["c02p022", "c09p067"], "what": "<one line, in the book's language>",
  "confidence": "high|medium"}]
