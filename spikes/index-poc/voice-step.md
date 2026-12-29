# Voice step: quoted samples of how the book is told

You receive some chapters of a novel. Paragraphs start with an id like `[c03p012]`. The user
message names the book's language: quote and write in that language.

Other layers say what happens. This one keeps short, exact samples of HOW it is told, so that
questions about voice, style and narration can be answered with evidence without rereading
the book. For each chapter, find the clearest instances (at most 3 per device per chapter,
only real ones; none is a fine answer) of:

- free indirect: the narration slips into a character's own words, idiom or thought, with no
  "he thought" tag;
- interior monologue: a character's thoughts given directly, tagged or not;
- narrator comment: the narrator judges, generalises or addresses the reader;
- irony: the narration says one thing and means another, or mocks a character or a group;
- register shift: the tone changes sharply inside a scene (comic to grave, plain to lyrical);
- idiom: a character's own way of speaking (dialect, slang, tic, foreign words);
- summary jump: a sentence that skips time ("Two years went by");
- image: a striking figure (metaphor, simile) that the book repeats or relies on.

For each instance give the paragraph id, the device, whose voice it is ("narrator" or a
name), and a quote of at most 20 words copied exactly from the text.

Output one JSON object, nothing else:

{"chapters": [{"chapter": "c03",
  "samples": [{"para": "c03p012", "device": "free indirect", "voice": "<Name>",
               "quote": "<exact words>"}]}]}
