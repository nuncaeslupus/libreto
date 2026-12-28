# Resolution step (layer 2): one cast for the whole book

Input: `cast-input.json`, every cast entry of every chapter: chapter, name, kind, forms
used there, and up to three claims about it. You do not read the book.

Decide which entries are the same person, place, object or group across chapters. Merge
only on evidence in the entries (same name or form, a sample that identifies them).
Relatives who share a surname are different people. A title can pass from father to son:
check the samples. When unsure, keep them apart.

Write `resolution.json`:
{"entities": [{"id": "<short ascii slug>", "name": "<fullest name>", "kind": "...",
               "members": [["c01", "<name exactly as in that chapter's entry>"], ...]}]}
Every entry of cast-input.json must be in exactly one entity.
