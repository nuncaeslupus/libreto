# Claims step (layer 1, dense)

You receive ONE chapter of a novel. Paragraphs start with an id like `[c03p012]`.
Read only that chapter. Record only what THIS chapter's text says, even if it seems odd
or contradicts what you may know. Write in the language of the book.

Go paragraph by paragraph. For EVERY paragraph that states something checkable, write one
claim per checkable statement. There is no upper limit: a long chapter may give 150 to 300
claims. Checkable = a later chapter could confirm or contradict it: names and titles,
ages, looks (hair, eyes, height, build), birthplace, where someone lives or studied or
served, profession and past professions, family (parents, siblings, children, how many,
marriages), dates, seasons, durations ("N years in..."), counts, causes (of death,
of illness, of injury), objects and their kind (a medal, a ring), who owns what,
who knows what, what happened to whom.
Facts said in passing count the same: a detail inside an action or a description
("<Name>'s <colour> hair brushed his shoulder") is a claim about <Name> ("<Name> has
<colour> hair"). So is a relation that implies a fact about someone else: "<Name>'s
wife came in" also says <Name> is married.

Also record the speaker when a claim is only something a character says or believes,
since characters can lie or be wrong.

Output one JSON object, nothing else:

{"scene": "c03",
 "cast": [{"name": "<fullest name used in this chapter>", "kind": "person|place|object|group",
           "forms": ["<every other form used for the same one here: titles, nicknames, 'el conde'>"]}],
 "claims": [{"para": "c03p012", "subject": "<name exactly as in cast>",
             "text": "<short self-contained statement, e.g. '<Name> tiene los ojos grises'>",
             "quote": "<the words of the text, max 12>",
             "kind": "trait|state|event|relation|time|count|place|cause|object|knowledge",
             "said_by": "<narrator, or the character who says or believes it>"}]}

Do not put another person's name in "forms" (a father is not a form of his son).
