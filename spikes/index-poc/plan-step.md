# Plan step (question time, small model)

You get a novelist's question and a book map: the cast and one line per chapter. You do
not answer. You choose what the Index should fetch, so that a small package holds the
answer. Output one JSON object:

{"chapters": ["c05", "c17"], "people": ["<names exactly as in the cast>"],
 "keywords": ["<words to search in the stored facts, in the BOOK's language>"],
 "layers": ["profile" for rhythm, tone, tension, structure, themes, opening/ending, pace;
            "issues" for errors and contradictions; "knowledge" for who knew what]}

- chapters: the ones the question names, plus the ones the map shows the answer lies in
  (for an arc or a change: the first, the turning and the last chapters; for an opening or
  an ending: the first and last chapters). At most 6.
- people: at most 4.
- keywords: 3 to 10 nouns, verbs or names, translated into the book's language, that the
  facts holding the answer would contain (objects, places, events). Include inflected forms.
