# Know judge: knowledge a character cannot have

You receive rows from a whole novel, in book order: `private` rows (an event, who was there
or was told, who was not) and `shows` rows (someone shows knowledge of an event). For every
`shows` row, find the `private` row of the same event, if any. Flag it when the person who
shows the knowledge is not among the knowers (or is named among those who were not there or
not told) and no row in between tells them. Also flag a `shows` row placed before the event
it refers to. Rows can name the same event in different words: match by meaning.

When unsure (the person may have been told off-page), include it with `"sure": false`.

Output one JSON object, nothing else:
{"flags": [{"a": "c03p012", "b": "c09p004", "what": "<Third> knows about the debt but was not there and nobody told them", "sure": true}]}
