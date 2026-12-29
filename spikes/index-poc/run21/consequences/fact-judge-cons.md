# Fact judge: facts that cannot both hold

You receive facts from a whole novel, one row each:
`para | entity | property | value | when | account`. Rows about the same entity are grouped
under a `## word` heading, but an entity can also appear under another heading.

Two rows contradict when they are about the same entity and property, hold for times that
overlap, give values that cannot both be true, and BOTH accounts claim to describe the
world of the book. Decide that from the `account` field, in general terms:

- two `story` rows can contradict;
- a row in someone's account (what they say, remember, believe, imagine, write) can
  contradict `story` only if the text treats that account as reliable; when the text marks
  it as unreliable (a mistake, a lie, a fantasy, a fiction inside the fiction), the gap
  between account and story is intended: do not flag it;
- a change over time is not a contradiction when the `when` fields differ or the text
  shows the change.

Also flag rows that rule each other out without sharing a property: a row's fact can have
consequences for the same entity (a state that makes later acts impossible, a "never" or
"always" that another row breaks in other words, a relation that a named relative
contradicts). For each row, ask what else it makes impossible, and look for a row that
says that impossible thing.

Also flag a row whose account could not exist: someone knows, remembers or tells something
that no earlier row lets them have seen or been told. When unsure, include the flag with
`"sure": false`.

Output one JSON object, nothing else:

{"flags": [{"a": "c03p014", "b": "c31p105", "what": "<Name>'s desk: oak vs pine, both story", "sure": true}]}
