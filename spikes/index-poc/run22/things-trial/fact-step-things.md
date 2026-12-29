# Fact step: every checkable fact, with when and in whose account

You receive some chapters of a novel. Paragraphs start with an id like `[c03p012]`. The user
message names the book's language: write values in that language, copied from the text.

Keep every fact that the book could state differently somewhere else, however small: what
something or someone is, has, looks like, does, owns, where it is, how many, how often, who
is related to whom, who saw, heard or knows what. Leave out only opinions and plain
emotions of the moment.

One row per detail, about the thing the detail describes. When a sentence about one person
or event mentions a detail of something else (the colour of the animal someone rides, what
can be seen from a house, the name of someone's sister, the date a road opened), write a
separate row whose `entity` is that other thing. Places, dates, names of relatives and
counts are easy to lose this way: give each its own row.

Each fact is one row:
- `para`: the paragraph id;
- `entity`: who or what the fact is about, in the book's words, specific enough to tell it
  apart from others with the same name (add owner, place or role when the text gives one);
- `property`: what is said about it, in a short phrase of your own;
- `value`: the value, copied or closely paraphrased;
- `when`: the story time the fact holds for, as the text gives it ("that winter",
  "as a child", "always", "three years before the scene"); `scene` if it is the time of
  the scene itself;
- `account`: whose account the fact belongs to. Write `story` when the narration states it
  as true in the world of the book. Otherwise write, in your own words, the chain of whose
  words, mind or document it lives in and how ("<Name> remembers", "<Name> tells <Other>",
  "<Name>'s letter", "<Name> imagines", "narrator guesses", "<Name> lies to <Other>").
  Do not pick from a fixed list: describe what the text does.

Output one JSON object, nothing else:

{"facts": [{"para": "c03p012", "entity": "<Name>'s desk", "property": "made of",
  "value": "oak", "when": "scene", "account": "story"}]}
