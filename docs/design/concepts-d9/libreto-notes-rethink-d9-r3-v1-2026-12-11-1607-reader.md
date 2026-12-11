# Libreto — Specification

> Readable copy of the specification: the document and its pictures. Generated 2026-12-11. The annotatable version is [`libreto-notes-rethink-d9-r3-v1-2026-12-11-1607-reader.html`](libreto-notes-rethink-d9-r3-v1-2026-12-11-1607-reader.html).

## Preamble & scope

**Status**: draft for discussion
**Revision**: 1

This page answers the 34 notes on round 2. Part A lists what round 2 settled. Part B
is the help you asked for on the right panel, with four sketches. Part C answers the
long note on a Libreto that knows everything about the book. Part D cuts the kinds of
notice from five to three. Part E covers Center, lists and spaces. Part F has the
questions. The sketches are structure only: gray boxes, no real design.

## Part A. Settled in round 2

1. **The Notebook is a notes app without folders**: list, search, pin, archive. The
   first line is the title; a note that starts with a long paragraph shows its first
   words in the list, and "Add a title" is offered on it.
2. **Where text came from** is recorded per paragraph and not shown.
3. **A link** shows as a small preview (title, a line of description, a picture when
   the page offers one), as chat apps do. It is read from the page's own description:
   one small fetch, no AI. "Keep a copy" of the whole page stays on request.
4. **PDF** is one more thing a note can hold, with a small viewer inside Libreto. Its
   text is searchable like any note.
5. **Names** are the link between Canon and Notebook. Clicking a name in a note is
   allowed; it is only worth it if the entry is good.
6. **One line of summary per note**, written by a cheap pass when the note changes,
   at idle. The Prompter receives the summaries of the promising notes and opens the
   ones it needs.
7. **Comparing notes with the book** is a button, not a constant watch. It can take
   all the notes, a selection or one note. It returns comments on the text plus a
   short report page. Running it at idle comes later, once we measure how often it is
   right and what it costs.
8. **A note from the book**: a small box titled "Note for the Notebook" with Save and
   Cancel; on Save it flies to the Notebook button so you see where it went.
9. **"Copy to notebook"** in the selection bar is dropped: cut text already has "Set
   aside". **"For later"** on comments is dropped.
10. **Preview** shows the chapter you are in, with "Whole book" on request.
11. **Keeping from a conversation**: each answer has a small Keep sign beside Copy,
    always there, so nothing is asked on every turn. The Prompter may offer in words to
    keep something at most once in a conversation, when a decision was reached.
12. **The harness** will be built as separate skills, each loaded only when needed and
    not tied to one AI provider. It gets its own specification.

## Part B. The right side

### B1. Why it kept failing

We asked one panel to be three different things: a list of work to do (comments), a
reference book (Canon) and a writing place (Notebook). Tabs were the only way to fit
them, and you have rejected tabs three times. The panel also repeated Canon and
Notebook, which already have their own places. The way out is to stop having a panel.

### B2. Two things, each with its own look and its own button

**Comments** belong to the text. They are a column on the paper itself, at the right of
the page, with no frame and its own scrollbar. It is the list of things to fix
(Pending), each tied to its paragraph: click a comment and the text goes there; move
in the text and the column follows. A filter on top: All, Mine, Marta · March,
Libreto. One button shows or hides it: **Comments 7**.

**Beside** is not a panel. It is the Split we already agreed, made narrow: a second
place next to the book. It has the same switch as the top of the window, **Book ·
Notebook · Canon**, so Canon and Notebook are not "in two places": they are the same
places, shown twice only when you ask. One button opens or closes it: **Beside**.

Nothing else lives on the right. There is no Inspector.

### B3. Four sketches

**1. Just writing.** Both closed. A small balloon marks a commented paragraph.

![Sketch 1: both closed](libreto-notes-rethink-d9-r3-v1-2026-12-11-1607-img/01-b3-four-sketches.jpg)

**2. Comments open.** The column sits on the paper, with its own scrollbar.

![Sketch 2: comments column](libreto-notes-rethink-d9-r3-v1-2026-12-11-1607-img/02-b3-four-sketches.jpg)

**3. Notebook beside the book.** A second place with its own switch and a close mark.
Comments fold back to balloons while there is no room for both.

![Sketch 3: Notebook beside](libreto-notes-rethink-d9-r3-v1-2026-12-11-1607-img/03-b3-four-sketches.jpg)

**4. A name clicked, and a tip.** With nothing beside, clicking "Lena" shows a small
card at the name, with "Open beside" and "Open in the Canon". The dashed box is a tip
from Libreto (Part D).

![Sketch 4: card and tip](libreto-notes-rethink-d9-r3-v1-2026-12-11-1607-img/04-b3-four-sketches.jpg)

### B4. The rules

- Nothing on the right opens, closes or changes by itself. I would not hide it after
  some time either: you dislike timers, and a thing that leaves on its own has to be
  found again. A writer who only wants to write presses **Just the text** (F11) once.
- Text · Board, Preview and the zoom sit together at the right of the status bar:
  they are ways of looking at the book.
- On a narrow window, Comments and Beside cannot both be open; the last one opened
  wins and the other folds.

## Part C. A Libreto that knows the book

Your note asks for three things. I take them one by one.

### C1. The right questions

Libreto needs a tested list of the questions a good editor asks: who knows what,
what contradicts what, the timeline, each arc, how a character grows, "too much of
this", "not enough of that", "this is missing". Each kind of text (novel, article,
podcast script) has its own list. This belongs to the harness specification, with a
test: every question on the list must be answerable from the Index on the sample
books. **Review my book** in the Book menu runs a chosen part of that list; "Compare
my notes with the book" is one item of it.

### C2. What Libreto remembers

Today the Prompter has the Index (what the book says) and a summary of the
conversation. What is missing is a memory of **the writer's side**. Proposal: one
short page, kept by Libreto, called **What I remember**:

- **What this is**: kind of text, premise, tone. It starts from "What is it about?" in
  New book and changes as the book does.
- **What you want**: intentions found in conversations, comments and notes ("Lena
  funnier at the start").
- **Decisions**: what was settled, and when.
- **Open threads**: things we talked about that are not in the book yet.
- **How you like to work**: "short answers", "never rewrite my sentences".

It is updated at the end of each conversation from the summary Libreto already makes,
so it adds almost no cost. Its short form goes in every package. "Remember this" from
the writer writes a line here; if it names a place, it also becomes a reminder there.
That is what is left of wishes.

One condition I would hold: **the writer can open this page and correct it**. It opens
from the Prompter ("What do you remember?" or a small sign in the conversation), each
line can be removed or fixed, and "that is wrong" in the chat fixes it too. A memory
nobody can see is a memory nobody trusts, and when it is wrong the writer has no way
to know why the answers went strange.

It does not replace the Notebook. The Notebook is the writer's own words and research,
kept as written. The memory is Libreto's short understanding of them.

### C3. Speaking first without bothering

"Do you want to talk about how bartenders work?" needs Libreto to notice a moment, not
to read your mind. The moments can be found with plain signals, no AI:

- you arrive at a place that has a reminder or an open thread;
- you are in a scene with a person or place that has notes you have not opened in a
  long time;
- you have rewritten the same paragraph many times, or stopped for long in it.

Then one line appears beside the paragraph (a tip, Part D), with **Talk about it**,
**Not now** and **Don't offer this again**. Only "Talk about it" spends tokens. Rules I
would set: at most one offer in a writing session unless you accept one; never while
you are typing; and one switch in Settings to turn offers off.

## Part D. Three kinds of message, not five

You said five may be too many and that above the Ask bar is not the place. Merging the
card and the hint gives three, plus dialogs, which are another thing:

| It is about | Kind | Where | How it leaves |
|---|---|---|---|
| The text | **Comment** by Libreto | Comments column | Resolve |
| What you just did | **Notice** with Undo | Bottom left, floating | By itself, gone for good |
| How to work with Libreto | **Tip** | Beside the thing it is about: a paragraph, a button, a place | Dismiss · Not again · No tips at all |

A tip is the Clippy you describe, done politely: a small dashed box with Libreto's
sign, one or two lines, and when it can, an action: **Do it** and **Show me where**.
A tip is never in the Comments list and never comes back once dismissed. We write the
tips; plain counting triggers them. Examples: first scene break; indenting with
spaces or Tab; centering with spaces; many notes and the Notebook never opened.

A tip can change a setting ("Indent first lines automatically? · Do it").

## Part E. Center, lists and spaces

- **Buttons the writer knows, styles underneath.** A **Center** button exists. It
  applies a built-in style, "Centered", so export stays clean and the style chooser
  shows what happened. Same for lists: the button applies "Bulleted" or "Numbered".
- **A "+" button** in the toolbar, the same in Book and Notebook, for things you
  insert: scene break, list, checklist (Notebook only), picture, link.
- **First-line indent** belongs to the body style and is on by default for a novel.
- **Several spaces in a row.** I agree they should never exist: the second space is
  not typed. The first time, a tip says why and offers what you probably wanted
  (indent, centered line). Tab at the start of a paragraph does the same.

## Part F. Questions

### F1. The right side (Part B)

a) Comments column plus Beside, no Inspector. **(my pick)**
b) Comments column only; Canon and Notebook are reached by going to their place or
   by the small card.
c) Something else (draw on the sketches if it helps).

### F2. Hiding by itself

a) Never; **Just the text** hides everything at once. **(my pick)**
b) Comments and Beside hide after a time without use.

### F3. "What I remember" (C2)

a) Yes, visible and correctable, opened from the Prompter. **(my pick)**
b) Yes, but hidden; the writer only sees its effects.
c) Not in version 1.

### F4. Offers to talk (C3)

a) Yes, with the three signals, one per session, a switch to turn them off. **(my pick)**
b) Only at reminders and open threads; no "you seem stuck".
c) Not in version 1.

### F5. Three kinds of message (Part D)

a) Yes. **(my pick)**  b) Change something (tell me).

### F6. Labels in the Notebook

Without folders, the list needs a way to narrow besides search.

a) Automatic only: a row of chips above the list with the names found in the notes
   (Lena, the harbour) and what a note holds (links, pictures, PDF, from the
   Prompter). Free, no AI. **(my pick)**
b) Also topic labels proposed by the cheap pass that writes the summaries.
c) Also labels the writer types by hand.

### F7. Center and "+" (Part E)

a) Both, as described. **(my pick)**
b) "+" only; Center is found in the style chooser.

### F8. Several spaces

a) Never typed, with a tip the first time. **(my pick)**
b) Allowed, with a tip that offers to clean them.

### F9. What next

a) I redraw the screens these three rounds touch (window, comments, Notebook,
   Prompter, tips, Canon with Story) as revision 2 of draft 9, changes marked, and
   you go on reading from S15 there. **(my pick)**
b) You first finish reading revision 1 from S15, then I redraw everything at once.
