# Know step: who could know what

You receive some chapters of a novel. Paragraphs start with an id like `[c03p012]`. The user
message names the book's language: write in that language, copying words from the text.

Writers often let a character know something they never saw and were never told. To check
that later, list two kinds of rows, every instance, also small ones:

- `private`: something happens or is said with only some people present, or is told to only
  some people, or is kept secret from someone. Give who was there or was told (`knowers`),
  and anyone the text says did not see, was away, or was not told (`not`).
- `shows`: a character shows they know about an earlier event or a fact about someone: they
  mention it, ask about it, hint at it, remember words they heard, act on it. The narrator
  counts as a character when the narrator tells in the first person what they "remember".

Each row: para, kind (private or shows), who (for shows: the person who shows it), event
(a short sentence: who did or said what), knowers and not (lists of names, for private).

Output one JSON object, nothing else:

{"rows": [{"para": "c03p012", "kind": "private", "event": "<Name> tells <Other> about the debt",
  "knowers": ["<Name>", "<Other>"], "not": ["<Third>"]},
 {"para": "c09p004", "kind": "shows", "who": "<Third>", "event": "mentions the debt"}]}
