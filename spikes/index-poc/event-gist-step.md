# Event gist (one call per list)

You get a JSON list of fact rows written by an earlier step that read a book:
`[index, para, entity, property, value, when, account]`. Rows are in the book's language, or mixed.

For every row that tells something that HAPPENED or was DONE (an act, a meeting, a meal, a gift, a
trip, a death, a quarrel, a promise made, something lost or forgotten), write a short English gist
that would come out the same if the same happening were told again by someone else, years later,
in other words:

- 4 to 10 words, plain English, present tense: `who · does what · to/with what · at which occasion`.
- Name people by surname or first name only, as the rows name them most often (no titles).
- Name the occasion when the row gives one (`first dinner at C's house`, `ball at the club`).
- Keep the concrete thing (`fish`, `fan`, `letter`, `ring`), not a summary of its meaning.
- The same for scenes shown and for things retold, remembered, claimed or denied: the gist says
  what happened, not who tells it.

Skip rows that are not happenings (looks, traits, ages, jobs, opinions, places someone lives).

Write every gist yourself from reading the row; never make gists with a script or keyword rules.

Output: a JSON object `{"<index>": "<gist>"}` for the rows you kept. Write it with python3 to the
path you are given and check it loads.
