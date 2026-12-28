# Slot judge step (layer 2): decide which slot groups hold a contradiction

Input: `slot-candidates.md`, built by code (`slots.py`). Each `## <entity> · <attribute
family, or "all">` group lists what different chapters say about one person, place, thing or
event, in book order: `- <paragraph>: [<attribute>:] <value> — <claim>`. Code grouped them;
most lines agree or add detail. Compare every line with every other line in its group,
whatever the attribute: the same fact can sit under two attribute names. You do not read
the book.

For each group in your batch, decide whether two of its lines cannot both be true in the
story: a different name for the same role or relative, a different owner, material, colour
or count of the same thing, a different date or duration of the same event, someone who
knows or tells what they did not see or hear. Not a contradiction: a change over time,
more or less detail, a character's lie or joke the text marks, two different people or
things that code put together. When unsure, read the paragraphs with
`python3 <repo>/spikes/index-poc/ix.py <work> paragraphs <ids>` (at most 6 ids a call) and
decide from the text. Precision first: a writer forgives a miss more than a false alarm.

Write a JSON list to the output file:
[{"entity": "<entity>", "paras": ["c02p022", "c09p067"], "what": "<one line, in the book's language>",
  "confidence": "high|medium"}]
