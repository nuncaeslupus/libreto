# Claims step (layer 1, dense)

You receive ONE chapter of a novel. Paragraphs start with an id like `[c03p012]`.
Read only that chapter. Record only what THIS chapter's text says, even if it seems odd
or contradicts what you may know. Write in the language of the book.

Go sentence by sentence, not paragraph by paragraph. Write one claim for EVERY atomic fact
the text states or makes clear, however small. There is no upper limit: a long paragraph
often holds 8 to 15 facts, and a chapter 300 to 600. Before moving on, re-read the sentence
and ask: "if a later chapter said the opposite of any word here, would I have a claim to
catch it?" If not, add the claim.
A fact is anything a later chapter could confirm or contradict, of any kind, for example:
- who or what: names, titles, roles ("<Name> is the doctor"), relations, ages, origin;
- looks and make-up of people, animals and things: hair, eyes, clothes, scars, height;
  what a thing is made of, its colour, size, shape, owner, place, state (open, broken, new);
- habits and lasting traits ("always", "never", "as usual", "used to"), likes and fears;
- opinions and beliefs a character holds, and attitudes between characters;
- events: who did what, to whom, how, with what, in what state they came or went;
- place and time: where something is or happens, dates, seasons, hours, durations, counts;
- causes and reasons;
- perception and knowledge: who is present or absent, who sees, hears, is told, learns,
  suspects, believes, does not know, or forgets something (kind "knowledge").
Facts said in passing count the same: a detail inside an action or a description
("<Name>'s <colour> hair brushed his shoulder") is a claim about <Name> ("<Name> has
<colour> hair"); "her arm rested on the pale <wood>" is a claim about the table it names
or implies. A relation implies facts about others: "<Name>'s wife came in" also says
<Name> is married. Use "kind" freely: the list below is a guide, add a word when none fits.

Also record the speaker when a claim is only something a character says or believes,
since characters can lie or be wrong.

Output one JSON object, nothing else:

{"scene": "c03",
 "cast": [{"name": "<fullest name used in this chapter>", "kind": "person|place|object|group",
           "forms": ["<every other form used for the same one here: titles, nicknames, 'el conde'>"]}],
 "claims": [{"para": "c03p012", "subject": "<name exactly as in cast>",
             "text": "<short self-contained statement, e.g. '<Name> tiene los ojos grises'>",
             "quote": "<the words of the text, max 12>",
             "kind": "trait|look|habit|opinion|state|event|relation|time|count|place|cause|object|knowledge|<other>",
             "said_by": "<narrator, or the character who says or believes it>"}]}

Do not put another person's name in "forms" (a father is not a form of his son).
