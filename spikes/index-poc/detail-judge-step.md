# Detail judge: contradictions between small details

You receive a table of small details from a whole novel, one row per detail:
`para | kind | subject | attribute | value`. Rows about the same thing or person are grouped
under a `## word` heading, but a thing can also appear under another heading (look for it).

Find every pair of rows that cannot both be true of the same story world:

- the same thing with two different materials, colours, kinds, numbers or fixed states
  (e.g. `<Name>'s table` oak in c03, pine in c20);
- the same object held, owned or brought by two different people when only one can be;
- the same person living in, staying at or coming from two different places at the same
  time, or the same place put in two different towns or regions;
- a habit said to be always/never and then broken without comment;
- a family or social tie given two ways (the same relative with two different names);
- someone knowing or having seen something when the rows say only others saw it or were told.

A change the text explains (moved house, repainted, gave it away, learned it later) is not a
contradiction. Different things with the same common name (two different windows) are not
either: use owner, room and time. When unsure, include it with `"sure": false`.

Output one JSON object, nothing else:

{"flags": [{"a": "c03p014", "b": "c31p105", "what": "<Name>'s desk: light cherry vs black ebony", "sure": true}]}
