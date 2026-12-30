# Entity resolution (one call per book)

You get a JSON list of every subject name that an earlier step wrote while reading one book, in
any language, as the rows wrote them: `[name, row count, first para, last para, samples]`, where
`samples` are a few `property: value` pairs about that name.

Many names stand for the same person (a first name, a surname, a title, "her mother", "the
widow", "Mrs X"). Give every name ONE id so that all names of the same person share it:

- The id is the person's fullest plain name as the list gives it (`Ana Ruiz`), without titles.
- A role or relation ("the doctor", "his wife", "the countess") gets the id of the one person it
  means in this book when the samples, the paragraphs and the other names make that clear. When
  two or more people could be meant (two countesses), keep the name as its own id.
- Groups, places, objects, animals and abstract things keep their own name as id; merge only
  spellings of the same thing.
- Never merge two people because they share a surname or a title.

Decide by reading the list yourself; do not use a script or string rules to decide merges.

Output: a JSON object `{"<name exactly as given>": "<id>"}` with every name of the list. Write it
with python3 to the path you are given and check that it loads and has one entry per name.
