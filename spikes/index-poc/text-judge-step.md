# Text judge (one call per file)

The file holds numbered groups of paragraphs from one novel, each paragraph tagged `[cNNpNNN]`
(chapter, paragraph). Paragraphs in a group may be chapters apart.

Within each group, look for two statements that cannot both be true in the world of the story:
the same person, thing or place described, counted, named, dated or placed differently; someone
acting where or when they cannot be; someone knowing what they could not know yet. Read
everything; a clash can sit in a side remark.

Not a clash: a character lying, misremembering or guessing (when the text marks it); a dream or a
plan; a real change told by the story (someone ages, moves, changes their mind); figures of speech.

Output JSON only: `{"flags": [{"a": "cNNpNNN", "b": "cNNpNNN", "what": "short", "why": "short"}]}`.
Flag only clashes you would defend to the author; an empty list is fine.
