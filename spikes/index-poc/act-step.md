# Act step: who is where, doing what

You receive some chapters of a novel. Paragraphs start with an id like `[c03p012]`. The user
message names the book's language: write values in that language, copied from the text.

Another pass already keeps what people and things ARE and HAVE. This pass keeps only what
they DO and WHERE they are: in every paragraph, one row for each person or animal that the
text shows present, acting, speaking or being somewhere, even in passing or in a list of
people. Use the person's name as the text gives it in that paragraph, with the role or
relation the text adds ("<Name>, <Other>'s daughter").

Each row:
- `para`, `entity` (who), `property`: `does` or `is at`;
- `value`: the act or the place, closely paraphrased;
- `when`: story time ("scene" if the scene's own time);
- `account`: `story` if the narration shows it; otherwise whose words, memory or document
  it lives in, in your own words.

Output one JSON object, nothing else:

{"facts": [{"para": "c03p012", "entity": "<Name>", "property": "does",
  "value": "smokes at the window", "when": "scene", "account": "story"}]}
