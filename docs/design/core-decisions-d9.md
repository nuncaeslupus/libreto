# Libreto: core decisions for draft 9

**Status**: draft for discussion

This page gathers what was agreed in the four rounds of questions that followed the
notes on the draft 8 screens (`core-rethink-d9.md` and its rounds 2 to 4, each with its
reviewed copy). It is the base for the Index specification, the harness specification
and the draft 9 screens. Where it differs from an earlier page, this one holds, **except where the table below says a later round replaced it.**

## 0. Replaced since this page was written

After the notes on revision 1 of the draft 9 screens, four more rounds
(`concepts-d9/notes-rethink-d9.md` to `-r4.md`) changed several points below. The
sections are left as they were agreed, so the record stays; this table says what holds
now. The full account is at the top of `concepts-d9/screens-d9.md`.

| Section | Was | Now | Agreed in |
|---|---|---|---|
| 1 | The switch at the top left; Text · Board in the toolbar | The switch in the middle of the top bar; Text · Board, Preview and zoom in the status bar | notes rethink r4, B1 |
| 2 | Themes as folders; Libreto files notes and looks after them; Jot; notes kept from conversations by Libreto | A plain notes app: list, search, pin, archive. Libreto never edits or files a note. "Note for the Notebook" box. Keep on each answer | r4, B4 |
| 2, 3 | Wishes: notes with a To do that Libreto watches | **What Libreto remembers**, and reminders as comments. **Compare my notes with the book** when asked | r4, B5 |
| 3 | Pending: one list with states, "Done recently" and Dismissed | One thing on the text, the **comment**; the open comments are what is pending. Resolve, or Not a problem | r4, B2 |
| 4 | Two buttons on every entry; "From your notebook" on the entry | No buttons; "4 notes mention Lena"; the Canon gains Story | r4, B5 |
| 6 | A label shows what it is looking at; the result is an answer, a note or a suggestion; it may open one thing in the Inspector | No label. What you ask is done with Undo; what it proposes waits; it teaches. It opens nothing by itself | r4, B7 |
| 7 | Pending has one selector | The Comments column has it | r4, B2 |
| 8 | The right panel is the Inspector; Split is two editors | No Inspector. **Comments** column and **Split**, which shows a second place (a scene, the Notebook or the Canon) | r4, B1 to B3 |
| 12.5 | A message leaves when its ✕ is pressed | Three kinds of message: comment, notice (leaves by itself, with Undo), tip | r4, B6 |

**Proposed in revision 3 of the screens and not reviewed yet** (each is a question at the
end of `concepts-d9/screens-d9.md`): how far "done at once" goes; text that is read is
never a request; what a copy for a reader carries; link previews on request; the limit
at 100 %; "This is not right" on a portrait; an entry page without AI; when a comment
closes by itself; the technical test before the final specification.

The rule above all others: **easy, predictable, useful, intuitive**, for a writer who
is not technical.

## 1. The three places

| Place | What it holds | Who writes it |
|---|---|---|
| **Book** | The manuscript | The writer |
| **Notebook** | Everything else the writer keeps: ideas, plans, wishes, research, pictures, what was kept from conversations | The writer, and Libreto on the writer's behalf |
| **Canon** | What the book says: people, places, things, as portraits with links. Read-only | Libreto, from the Index |

- The switch Book · Notebook · Canon is the first level, at the top left of the window.
- Text · Board is the second level, in the toolbar above the text, only when the Book
  is open.
- A series comes later; the files are made ready for it.

## 2. Notes

- The writer makes one kind of thing besides text: a **note**. A note with a title is a
  page. Each is one plain file in the Notebook's folder; a theme is a folder.
- Libreto looks after every note: what it is about, where it applies, and whether it is
  a wish. The writer sees the effect and can correct it.
- Two ways to write one. A note on a passage: from the selection bar or the margin. A
  quick note ("Jot", in Spanish *nota rápida*): one fixed button in the toolbar and one
  key, for an idea that belongs to no passage.
- Libreto files notes by theme and says so in one line with Undo. "Tidy the Notebook"
  does it for all. A note placed by hand is never moved.
- From a conversation, Libreto keeps what the writer decided or cared about, shows
  "Added to Notebook: 2 · Undo", and the note carries the lines it came from.

## 3. Pending

One list of everything waiting: the writer's wishes and tasks, what Libreto or the
Prompter found, and the open points of each review.

- A point closes itself when the text settles it, and moves to "Done recently" with the
  passage and Undo. When Libreto is not sure, it asks.
- A dismissed point stays dismissed: the dismissal is kept with the book and new points
  on the same subject and of the same kind are not shown. "Don't suggest this kind of
  thing" exists. Dismissed points are seen only from Pending ▸ Dismissed.
- It shows as a count in the status bar, as a hollow mark in the margin where a point
  applies, as context for the Prompter, and on the card at the start of a session.
- Pending must be defined with great care; draft 9 gives it its own screens.

## 4. The Canon

- An entry is a **portrait** of a few paragraphs with links to the key scenes, written
  from the Index. Around it: relations, places, a strip of chapters, sections that open
  (timeline, growth by chapter, history of a thing), and "From your notebook".
- "Worth a look" at its foot lists what seems missing or thin; these are Pending points.
- Every entry has two buttons: write a note, and ask the Prompter about it.
- An optional picture belongs to the confirmed name, so it survives if the character
  leaves the text and returns.
- The list shows the entries that matter and folds the rest under "Minor (n)"; every
  name is found by search and from the text.
- A word the small model judged not to be a name is remembered quietly and looked at
  again when it appears in new scenes. The writer can make any word an entry from the
  right-click menu.

## 5. The Index

The Index is the heart of the app and gets its own specification. Agreed shape:

- **Three layers.** Plain code, always and free: search, mentions, counts, what changed.
  A small model, on leaving a changed scene and when idle: the scene's facts and
  summary, the type of new names, filing of notes. The large model, on demand and when
  idle within a budget: summaries above the scene, portraits, verdicts, conversation.
  Libreto offers a local small model when the computer can run one.
- **The writer's and the derived are kept apart.** The writer's: text, notes, confirmed
  names with pictures, decisions, reviews. Derived: mentions, facts, summaries,
  portraits, unseen findings. Derived things can be rebuilt at any time and a rebuild
  changes nothing of the writer's.
- **Never patched.** Each derived thing is made again whole from its inputs. Growing
  scene by scene gives the same Index as one full pass; the specification carries that
  as a test.
- **The AI never rereads the book.** Each question gets a short package: the book card,
  Libreto's own summary of the conversation, the last exchanges, and what plain code
  fetched for wherever the writer is.
- Cost per action and a monthly limit set by the writer are part of the specification.
- A new version of Libreto changes the book's files only by adding, after a backup, and
  remakes the Index little by little.

## 6. The Prompter

- The AI is **the Prompter** (*el Apuntador*), with a name and a small mark, no face.
- It lives in one bar at the foot of the center column, the same everywhere. Enter
  asks. A label shows what it is looking at. Folded it is one line; the conversation
  rises as a sheet that can be resized and made small, and never covers the line being
  written.
- **One continuous conversation per book.** Libreto keeps it light: a small model folds
  older exchanges into a summary every so often, not on every question. "New subject"
  starts clean; earlier subjects are listed and searchable.
- A long job runs apart, shows as a sign beside the bar, and delivers to Pending.
- Whatever it does, the result is an answer, a note, or a suggestion in the text.
- It may open one thing in the Inspector per answer; other things are links offering
  "Show in Inspector" and "Show in text".

## 7. Suggestions and reviews

- **One suggestion for any size**: old words struck through, new words tinted, Accept
  and Reject. A new scene is the same with nothing struck through.
- Typing inside one makes it the writer's text, with Keep and Restore original; it is
  kept for you on leaving the scene. An untouched one never closes by itself.
- **A review** is one pass by one reader (a person, the Prompter, or yourself). A
  reader's comments are bubbles in the margin; a reader's edits are suggestions in the
  text. Small edits can be accepted together. Bringing in a review never changes the
  text.
- Pending has one selector: everything, or one review. Book ▸ Reviews lists, hides and
  removes them.

## 8. The window

- Three kinds of surface: the main window; a **workspace** that takes the whole window
  with its own header and Back (Design & export, History, Statistics, Settings); a
  **dialog** over a dimmed window.
- Pages is not a view: it is the workspace Design & export.
- The right panel is the **Inspector**: the notes and pending points of what is open,
  or an entry beside the text. It has its own Back.
- **Split** divides the center into two editors that both edit. It touches nothing
  else unless the window is too narrow.
- The **selection bar** (Italic, Bold, Style, Note, Ask) appears on any selection, by
  mouse or keyboard, as small as stays readable.
- Undo and Redo buttons are in the toolbar, apart from Back and Forward.

## 9. History and the file

- Full copies of changed scenes, thinned as Time Machine does; named versions are kept.
  Differences are computed when shown, with moved paragraphs seen as moved.
- "Story of this paragraph", from the right-click menu, is History for one paragraph.
- Restore works per change: take the old, keep the new, or edit.
- The book is a folder while you work. A `.libreto` file is a copy to send or keep; it
  never replaces a book and is never unpacked into a folder that holds one. Each book
  carries its identity in its own files.
- Opening a copy of a book you already have first says whether it is the same as yours
  or how many passages differ, and then offers "See what is different" or "Open as a
  separate copy". Two copies of a book are compared this way; there is no separate
  tool for it.
- Free up space is offered when the history of text passes 50 MB, a figure to confirm
  in the first build. Pictures are counted apart.

## 10. Styles and settings

- **Everything about styles lives in the book.** Libreto saves no styles elsewhere. To
  reuse, point at another book or at a `.libreto` copy. Libreto ships starting books
  (Novel, Paper, Article) and a ready-made list to add from.
- The app keeps only: light or dark, text size on screen, and "always write in my font".
- Two windows: **Settings** (the app) and **Book settings** (this book).
- Goals are off until the writer sets one.

## 11. Connecting the AI

In order: Sign in with ChatGPT; Claude through Claude Code, marked experimental;
a local model; pay per use through OpenRouter or a key; and Connect Claude for those
who prefer to talk in Claude Desktop. One "Set up the AI" assistant handles every
download and sign-in with no terminal. No embedded browser in version 1. The first
technical test uses Claude and a local model.

## 12. Rules for every screen

1. Frequent tasks take two steps where possible and three at most, from a control that
   is visible. Draft 9 carries a table of tasks with their steps counted.
2. The twelve rules of use listed in round 3, section B10.
3. Keys appear in tooltips and in the Keys list, never on buttons.
4. One set of controls everywhere.
5. Things appear and leave with a short fade; a message leaves when its ✕ is pressed.
6. Every change to the interface updates Help in the same change.
7. Typing help and spelling per language without AI; "Tidy up" in Tools, and offered
   before export and before sending a copy; grammar without AI as an optional download.
8. The AI share of a book is a record the writer declares, not proof.
9. A first-start tutorial of two minutes, done by the writer on a sample chapter.
10. Text of the interface is translated by its intention, not word for word.

## 13. Where each point comes from

Most points are the last answer given in the notes exports of the four rounds. Three
kinds are not, and are marked here so that a later specification does not take them
for more than they are.

- **Asked for after round 4, in the project thread:** "Tidy up" offered before sending
  a copy; a copy saying whether it differs from your book.
- **Proposed in answer to the round 4 notes and not yet reviewed:** a word judged not
  to be a name is remembered and looked at again (section 4); the conversation summary
  made by a small model every so often (section 6); styles copied from a `.libreto`
  copy (section 10); the 50 MB figure (section 9).
- **Facts about AI providers** in rounds 1 and 2 are dated December 2026 and are
  checked again in the technical test.

## 14. What follows

1. The Index specification, in its own thread.
2. The technical test of the AI connection.
3. Draft 9 with all screens, each opening with "What changed".
4. The harness specification.
