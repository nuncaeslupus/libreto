# Event judge (one call per book)

You get every happening of one book as one short English line, in book order:
`para | gist | when | account`. `para` is cNNpNNN (chapter, paragraph). `when` is `scene` for what
happens in the scene itself; otherwise it says when it happened. `account` is `story` for the
narration; otherwise it says who tells or claims it.

Find the happenings that are told more than once in a way that cannot both be true in the book's
world: the same occasion, act or object, told again (in a scene, a letter, a memory, a claim)
with a different who, what, thing, number, place, time or outcome. Names may differ between the
two lines (a surname in one, a first name or a role in the other) and so may the words: judge by
the happening, not by the words.

Do not flag:
- a version the book shows as a lie, a mistake or a rumour on purpose (the account says so, or a
  later line exposes it), unless nothing in the lines shows that;
- two different occasions of the same kind (two dinners, two letters) unless the lines say they
  are the same one;
- a change shown as happening (someone forgets, then remembers).

Output one JSON object, nothing else, written with python3 to the path you are given:

{"flags": [{"a": "c03p014", "b": "c31p105", "what": "<Name>'s first dinner: <thing> forgotten vs <other thing> forgotten", "sure": true}]}
