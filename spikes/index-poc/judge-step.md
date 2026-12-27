# Judge step (layer 2)

Input: `joined.json` (entities and contradiction candidates found by plain code) and the
scene cards `cards/ch*.json`. You never read the book's text, except the paragraphs that a
candidate cites, through `python3 ix.py <work> paragraphs <ids>`.

1. For each candidate decide: `contradiction` (the book states two incompatible things),
   `change` (a state that legitimately changed, or a different point in time),
   `same_person_two_forms` (one character under two names or shapes), or `not_a_problem`
   (different things, vague wording, a figure of speech, an extraction error).
   Precision comes first: call it `contradiction` only when a reader would agree.
2. Write `verdicts.json`: a list of {"entity", "property", "paras": [a, b], "verdict", "why" (one line)}.
3. Write `bookcard.md` (about one page) from the scene cards only: premise, cast one line each,
   chapters one line each (id and title-like line), open points.
