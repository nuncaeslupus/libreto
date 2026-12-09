# Libreto core d9 r4 — Specification

> Reviewed copy of the specification: the document as reviewed, with 8 notes under the sections they are about. Generated 2026-12-09. The annotatable version is [`libreto-core-rethink-d9-r4-v1-2026-12-09-1647-reviewed.html`](libreto-core-rethink-d9-r4-v1-2026-12-09-1647-reviewed.html).

## Preamble & scope

**Status**: draft for discussion

This page answers the 23 notes on round 3. Part A lists what round 3 settled. Part B
answers each remaining note with a rule. Part C has the two questions left. After this
round the decisions of all four rounds are gathered into one page, which becomes the
base for the Index specification and for draft 9.

## Part A. Settled in round 3

1. The name is **Canon**: Book · Notebook · Canon.
2. One continuous conversation per book.
3. The technical test starts with Claude through Claude Code and with a local model.
4. The Index specification starts now, in its own thread. It is a new design;
   literary-critic is read for ideas only and nothing is reused from it.
5. The writer's data is kept apart from what Libreto derives, and survives any rebuild.
6. The twelve rules of use, with two steps as the aim and three as the limit.

## Part B. Answers

### B1. The Index

**Minor characters.** The Canon's list shows the entries that matter, ordered by how
much they appear, and folds the rest under one line, "Minor (23)". Every name is found
by search and by clicking it in the text, whether listed or folded. The writer can pin
a minor one up or send a listed one down.

**Does growing step by step leave the Index dirtier?** No, because nothing in the Index
is ever patched. Each derived thing is made again, whole, from its inputs: when a
paragraph changes, the facts of its scene are thrown away and made again; when a
paragraph is deleted, its facts go with it. There are no leftovers to pile up. Libreto
also checks the Index against the text when idle, and Tools has "Rebuild the Index" for
the rare case.

**How does plain code know that Alberta is a person?** It does not. Plain code only
notices a candidate: a capitalized word that repeats and is not at the start of every
sentence. The small model then reads the sentences and decides what it is, and it is
also the one that finds things without capitals, such as "the golden cross". Until
then the name shows quietly as "new name?".

**Is it cheap to keep up?** Most of the table in round 3 is plain code and costs
nothing. The model is called about once each time you leave a scene you changed, with
that scene only, and a few small calls follow for the summaries above it. With a local
model that costs nothing; with a paid one, a day of writing three scenes is a handful
of small calls. The specification will carry a table of calls and cost per action, and
a monthly limit the writer sets.

**Context that follows you.** Agreed in principle: Libreto keeps a pack ready for
wherever you are (this scene's summary, the entries it mentions, the notes and pending
points about them), made by plain code. The proposal is to refresh it when you change
scene and to add the paragraph or selection at the moment you ask. Whether following
every paragraph is worth it is decided in the specification, with measurements.

**New versions of Libreto.** The book's files are changed only when a version needs it,
after a backup, and only by adding. When a version reads the text better, the Index is
made again little by little as scenes are visited, or all at once if the writer asks;
if that would cost AI use, Libreto says how much first.

> [!NOTE]
> **Review note** on _“How does plain code know that Alberta is a person? It does not. Plain code only notices…”_
>
> What if the model discards it? It will be added by Libreto again? It could be that the word makes sense as an element later...

### B2. A dismissed point stays dismissed

A dismissal is one of the writer's decisions and is kept with the book. It records what
the point was about (Lena and Kit, their relationship) and its kind. Before Libreto
shows a new point, it compares it with the dismissed ones, and one on the same subject
of the same kind is not shown. The dismiss menu has a second choice, "Don't suggest
this kind of thing". Dismissed points can be seen again only from Pending ▸ Dismissed.

### B3. Notes, the selection bar, the Inspector, Split

- **Two ways to write a note, each for one purpose.**
  A note on a passage: from the selection bar or the margin, as before.
  A quick note (Jot): for an idea that belongs to no passage. One button in the
  toolbar, always in the same place, and one key. It has no "about" line; Libreto works
  out later what it is about. Its tooltip in Spanish is "Nota rápida".
  It is in the toolbar and not floating, because a floating button covers text.
- **The selection bar** is the small bar that appears when you select words with the
  mouse, as in draft 8: Italic, Bold, Style, Note, Ask. It sits just above the selected
  words, or just below when there is no room above, and covers one line of other text
  while it is there. It appears when the mouse button is released and goes when you
  type or click elsewhere. It never appears while selecting with the keyboard, where
  the keys do the same.
- **The Prompter and the Inspector.** At most one thing is opened in the Inspector per
  answer. Other things are links inside the answer, each offering "Show in Inspector"
  and "Show in text". The Inspector's Back returns to what it showed before. Links and
  buttons are a normal part of any answer.
- **Split** divides the center column in two and touches nothing else. The Inspector
  stays as it is. Only if the window is too narrow for two readable columns of text
  does Libreto fold the Inspector, and it puts it back when Split closes.

> [!NOTE]
> **Review note** on _“The selection bar is the small bar that appears when you select words with the mouse, a…”_
>
> Ok, but let's try to cover the minimum text while being readable. Selecting with the keyboard should show it too, I think.

### B4. The story of a paragraph, and History

They are the same record seen through two doors. History shows the whole book through
time. "Story of this paragraph" shows only that paragraph: each state it had, when, and
who made it (you, a suggestion from the Prompter, Marta's review). Clicking a state
opens History at that moment.

### B5. A reader who also edited the text

Marta's copy holds two kinds of thing and they look different:

- Her **comments** are bubbles in the margin, as notes.
- Her **edits** are suggested changes inside the text, tinted, with her initial.

Both are listed under "Marta's review". Small edits can be taken together: "Accept the
41 spelling-size changes from Marta" leaves only the ones that change meaning to look
at one by one.

### B6. Styles, simpler

You are right that libraries of saved styles are a dark place. New proposal:

**Everything about styles lives in the book. Libreto saves no styles anywhere else.**

- A book holds its styles: their names, how each looks while writing, and how each
  looks in Print, Manuscript and Ebook.
- The app holds only three things about looks, in Settings ▸ Appearance: light or dark,
  the size of text on screen, and, if wanted, "always write in my font".
- **To reuse styles, you point at a book.** "New book ▸ With the styles of…" and "Book
  settings ▸ Styles ▸ Copy from another book…" both ask for a book and copy from it.
  There is no "my styles", no saved themes, nothing that disappears when Libreto is
  removed.
- Libreto ships with a few starting books (Novel, Paper, Article). They are part of the
  program and are used the same way: a new book copies its styles from one of them.
- "Add a style" still offers the ready-made list (Code, Letter, Message, Poem, Sign,
  Quotation, Thought).

So the answer to "where is it stored?" is always the same: in the book.

> [!NOTE]
> **Review note** on _“To reuse styles, you point at a book. "New book ▸ With the styles of…" and "Book settin…”_
>
> Will it also accept a libreto zipped version?

### B7. Space

500 MB was too high. The offer to free up space appears at 100 MB of history by
default, changeable in Book settings. Pictures are counted apart and shown apart.

> [!NOTE]
> **Review note** on _“500 MB was too high. The offer to free up space appears at 100 MB of history by default…”_
>
> If pictures are apart, then 100 MB of text must be too much yet.

### B8. The conversation and the AI's own memory

Libreto does not depend on how Claude or any other AI shortens long conversations. On
every question Libreto sends a fresh, short package: the book card, its own summary of
the conversation so far, the last few exchanges, and what it fetched for this question.
The AI's session is thrown away afterwards. So it works the same with every provider,
never grows, and nothing has to be coordinated with Claude's compaction.

> [!NOTE]
> **Review note** on _“Libreto does not depend on how Claude or any other AI shortens long conversations. On e…”_
>
> How and when is that summary done? It may take good tokens.

### B9. A long job, explained

Example: you type "Review chapter 3". That takes two minutes. Instead of the
conversation being busy for two minutes:

1. The Prompter answers at once: "Reviewing chapter 3. I will tell you when it is done."
2. A small sign beside the bar reads "Reviewing chapter 3…". You go on writing, or ask
   something else.
3. When it ends, the sign reads "Review of chapter 3: 8 points". Clicking it opens
   Pending on that review.

> [!NOTE]
> **Review note** on _“When it ends, the sign reads "Review of chapter 3: 8 points". Clicking it opens Pending…”_
>
> Ok. So a review is not a conversation but part of the app, a list of Pending items. Looks good. We need to define Pending very carefully.

## Part C. Questions

**Question C1.** Styles: everything in the book, nothing saved in the app, reuse by
pointing at another book. Agreed?

**Question C2.** Notes: a note on a passage from the selection bar or margin, and a
quick note from one fixed button in the toolbar. Agreed?

If both are yes, the next steps are, in this order: the page that gathers all decisions
of the four rounds; the Index specification in its own thread; the technical test; and
draft 9 with all screens.

> [!NOTE]
> **Review note** on _“Question C1. Styles: everything in the book, nothing saved in the app, reuse by pointin…”_
>
> Yes.

> [!NOTE]
> **Review note** on _“Question C2. Notes: a note on a passage from the selection bar or margin, and a quick n…”_
>
> OK.
