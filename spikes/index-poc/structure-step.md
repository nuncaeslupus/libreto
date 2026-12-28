# Structure step (layer 1): how one chapter sits in the story

You receive ONE chapter of a manuscript, often unfinished. Paragraphs start with an id
like `[c03p012]`. Record only what this chapter shows; write in the language of the book. Every free-text
value (`what`, `change`, `of`, `says`, ...) is in the book's language and reuses the chapter's own
words for names, objects and places: code looks for those words elsewhere in the book.
Facts (ages, places, objects) are another step's job: here you record how the chapter
works. Leave a list empty when nothing applies.

Output one JSON object, nothing else:

{"chapter": "c03", "title": "<first line as written>",
 "pov": "<who narrates or whose eyes; 'first person: <name>'>",
 "pov_slips": [{"para": "...", "what": "<a paragraph that knows or sees what the POV cannot>"}],
 "segments": [{"paras": "c03p001-c03p009", "mode": "real|memory|dream|wish|fear|imagined|told|letter|hypothetical|alternate",
               "note": "<what marks it: 'she wakes up in c03p010'>"}],
 "when": {"anchor": "<the time words the text gives: '<N> days before <event>', 'day <N>'>",
          "relative": ["<this chapter happens before/after/during WHAT, and why you think so>"]},
 "names": [{"name": "<a name, nickname or description used for someone: 'the man with the umbrella'>",
            "who": "<who it refers to if this chapter says or strongly implies it, else 'unknown'>",
            "para": "..."}],
 "reveals": [{"para": "...", "what": "<a revelation that changes how earlier scenes read>"}],
 "knowledge": [{"para": "...", "who": "...", "act": "learns|knows|does not know|acts on",
                "what": "..."}],
 "secrets": [{"para": "...", "what": "<an act done alone, in secret or out of sight>",
              "seen_by": ["<everyone the text puts there>"]}],
 "states": [{"para": "...", "who": "<person, animal or object>",
             "change": "<dies|leaves for good|is lost|is destroyed|is sold|marries|...>"}],
 "recalls": [{"para": "...", "who": "<who remembers or retells>",
              "of": "<the earlier scene, as this chapter tells it>", "says": "<what happened in it, by this telling>"}],
 "threads": [{"para": "...", "act": "opens|closes", "what": "<a promise, a object shown, a question>"}],
 "unshown": [{"para": "...", "what": "<an event the text refers to as already told or shown, e.g. 'as at the <place>'>"}],
 "voice": [{"who": "...", "traits": "<how this character speaks: register, tics, dialect>"}],
 "draft": [{"para": "...", "what": "<writer's notes, a version marker, a sentence cut off, a typo, a repeated passage>"}],
 "oddities": [{"para": "...", "what": "<anything that looks like an error: wrong name, impossible time, a character who knows too much, a voice that changes>"}]}

Knowledge: record every time a character shows they know a secret, a name, a past event
or another character's plan (they say it, hint it or act on it), and every time one finds
out. Threads: record as `opens` every promise, plan, appointment, debt, threat, question
left unanswered, object described with care or person said to be coming; as `closes`
only what this chapter shows settled.

Dreams, fears and wishes: mark them even when the text does not say "dream" (a scene that
ends with waking up, or that cannot be real). A chapter titled as a version or a final
("version 2", "alternative ending") is `alternate`.
