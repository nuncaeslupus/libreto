# Detail step: every concrete detail of things, places and who holds what

You receive some chapters of a novel. Paragraphs start with an id like `[c03p012]`. The user
message names the book's language: write values in that language, copied from the text.

Other layers keep what happens. This one keeps the small physical facts a careful copy
editor checks between chapters, because those are the facts writers contradict without
noticing. List EVERY instance, also the ones that look unimportant:

- thing: an object, piece of furniture, garment, picture, animal, vehicle, room or house,
  with each property the text gives it (material, colour, size, number, state such as
  open/closed/broken, kind such as "oil painting" or "drawing", where it stands);
- holder: who carries, holds, owns, gives or receives a thing, and when;
- place: where a person lives, stays, travels to or comes from, and where a scene happens
  (town, street, house, room);
- habit: what a person always, never or usually does (gets up early, smokes, plays, drinks);
- relation: a family or social tie said in passing ("her brother-in-law <Name>");
- saw: who sees, overhears or is told something, and who is said to be absent.

Each detail is one row: para, kind (thing, holder, place, habit, relation, saw), subject
(the thing or person, in the book's words; for a thing add its owner or room when the text
gives one, e.g. "<Name>'s desk"), attribute (material, colour, state, holder, lives in,
habit, brother of, saw…), value (copied or closely paraphrased from the text).

Output one JSON object, nothing else:

{"details": [{"para": "c03p012", "kind": "thing", "subject": "<Name>'s desk",
  "attribute": "material", "value": "oak"}]}
