# Scene step (layer 1)

You receive ONE chapter of a novel. Paragraphs start with an id like `[c03p012]`.
Read only that chapter. Write every value, summary and line in the language of the book. Do not use anything you may know about this book from elsewhere:
record only what THIS chapter's text says. If the text says something odd, record it as it is.

Write one JSON object, nothing else:

{
 "scene": "<chapter id, e.g. c03>",
 "summary": "<at most 60 words>",
 "mode": "real | dream | imagined | flashback | story_within_story | unclear",
 "pov": "<who tells or whose eyes, or 'narrator'>",
 "place": "<named or described place, or 'unknown'>",
 "story_time": "<as stated, or 'unknown'>",
 "entries": [{"name": "<fullest name used>", "kind": "person|place|object|group",
              "aliases": ["<other forms used in this chapter, e.g. 'the lawyer'>"],
              "state": "<one line: their state in this chapter>"}],
 "facts": [{"subject": "<entry name>", "property": "<from the list, or free text>",
            "value": "<short normalized value>", "quote": "<the words of the text, max 15>",
            "object": "<second entry for relations, or null>",
            "kind": "trait|state|event|relation", "knowers": ["<who in the story knows it, only if the text says>"],
            "para": "<paragraph id>"}],
 "questions_raised": ["<short line>"],
 "answers_given": ["<short line>"]
}

Property list (use these names when they fit): age, appearance, height, eye_color, hair,
occupation, lives_at, family, relation, location, alive, cause_of_death, weapon, owns,
knows, years_of_service, handwriting, will_heir, health.

Facts: every concrete, checkable statement about a person, place or object that a later
chapter could confirm or contradict (looks, ages, addresses, dates, durations, who did
what with what, who owns or knows what). 15 to 40 facts for a long chapter. Each fact
cites the paragraph that states it.
