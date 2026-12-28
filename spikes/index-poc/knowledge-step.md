# Knowledge step (layer 2, per batch of ledgers): who knows what, and how

Input: ledgers, one file per person, built by code in book order. Each line is
`<chapter or paragraph> | <what>`:
- `cNN | present`: the person is in chapter cNN (anywhere in it).
- `cNNpNNN | says: ...`: something the person says, with its quote.
- `cNNpNNN | learns / knows / does not know / acts on: ...`: from the chapter records.
- `cNNpNNN | sees (secret): ...`: a secret act the person witnessed.
You do not read the book; when a line needs context, read paragraphs with
`python3 <repo>/spikes/index-poc/ix.py <work> paragraphs <ids>` (at most 6 ids a call), or
find where a fact first appears with `python3 <repo>/spikes/index-poc/ix.py <work> search <words>`.

For every line where the person knows, says, asks, refers to or acts on a fact, ask:
1. **Could they know it?** The fact must come from a scene where they are present, from a
   line where they learn it, or from a scene where someone tells them. If the fact happened
   in a chapter where they are not present and no line shows them told, flag it. Search for
   the first place the fact appears, and check who is there.
2. **Do they ignore what they were told?** A person who asks for, doubts or denies a fact an
   earlier scene told them or showed them, with no sign of forgetting or pretending, is an
   issue too.
3. **Do they know it too early?** Learning it after they already act on it.

Not an issue: what the narrator knows, what is public in the story's world (told to a
crowd, in a newspaper, common gossip the text mentions), a guess the text marks as a guess,
a lie or pretence the text marks. Precision first: quote the paragraphs that show the
person absent or told.

Write a JSON list, one object per issue:
`{"entity": "<ledger name>", "paras": ["<where they know it>", "<where the fact is>"],
 "what": "<one sentence: who knows what, and why they cannot>", "confidence": "high|medium"}`
An empty list is a valid answer.
