# Lie step (once per book, after discourse)

A character's words are stored as what they said, not as what happened. A lie or a false
belief usually shows only later, when the story shows the opposite. This step marks them.

Read the stored claims (`claims/ch*.json`) and event statuses (`discourse/ch*.json`) of all
chapters. Read nothing else.

For every statement a character makes or belief a character holds, look for a later or
earlier stored fact of the story world (narration, a document, a scene) that shows it false.
When you find one, decide:
- `lie`: the speaker knew the truth (they were there, they did it, they had the reason to hide it);
- `false belief`: the speaker could not know;
- `unclear`: the text does not say which.

Write `lies.json`: a list of
`{"para": "cNNpNNN", "holder": "<speaker>", "said": "<what they said>", "status": "lie|false belief|unclear", "shown_by": ["cNNpNNN"], "why": "<one line>"}`.
Also look for narrated events that cannot be real given the stored facts: a person stored as
dead who acts or speaks, a thing stored as destroyed that is used again, someone in two places
at once. When the text gives no other explanation, enter them with `"status": "unreal"`
(`holder`: whose dream, vision or imagining it seems to be, or empty), `said`: the event,
`shown_by`: the stored fact that makes it impossible.

Narration is never a lie: two narrated facts that disagree are an error for the sweep,
not an entry here. Only a character's words, letters or beliefs can be entered.
Use the book's language for `said` and `why`. Only entries with a stored fact that shows the
statement false; no guesses from tone alone.
