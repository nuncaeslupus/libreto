# Detail verify step: is each candidate a real contradiction?

You receive candidate contradictions found in a table of small details of a novel, each with
two paragraph ids (`a`, `b`) and a short description. Read both paragraphs in the book
(`book/chNN.txt`, ids like `[c03p012]`; read a few paragraphs around each for context) and
decide for each candidate:

- `real`: both cannot be true of the same story world, and the text gives no explanation;
- `explained`: the text explains it (a change over time, a lie or joke marked as such, a
  dream, a guess, a different person or thing with the same name);
- `wrong`: the description misreads the text.

For knowledge (someone knows what they did not see), "they may have heard it off-page"
or "time has passed" is not an explanation: only a line or scene that shows them being told
or seeing it is.

Output one JSON object, nothing else:
{"verdicts": [{"id": "F01", "verdict": "real", "why": "one line"}]}
