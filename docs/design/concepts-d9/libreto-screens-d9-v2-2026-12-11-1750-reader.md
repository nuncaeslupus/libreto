# Libreto — Specification

> Readable copy of the specification: the document and its pictures. Generated 2026-12-11. The annotatable version is [`libreto-screens-d9-v2-2026-12-11-1750-reader.html`](libreto-screens-d9-v2-2026-12-11-1750-reader.html).

## Preamble & scope

**Status**: for annotation
**Revision**: 2

Draft 9 redraws the app on the decisions agreed after the notes on draft 8 (`../core-decisions-d9.md`) and on the Index specification (`../index-spec.md`). It should be one of the last drafts before the final specification. **Read the next section first: it says what revision 2 changed, so the rest can be skimmed.** Revision 2 applies the notes on revision 1 (S01 to S14) and the four rounds of questions that followed (`notes-rethink-d9.md` to `-r4.md`). In the pictures, a magenta dashed outline marks what is new or changed since draft 8; magenta is not part of the app.

The rule above all others: **easy, predictable, useful, intuitive**, for a writer who is not technical.

## Read this first: what changed in revision 2

**In one sentence:** revision 1 had an Inspector, a Pending list, Jot, wishes and a Notebook that filed notes for you; revision 2 has **comments** on the text, a **Comments column**, **Split**, a Notebook that is a plain notes app, a memory you can read, and three kinds of message from Libreto.

### The twelve changes

| # | Revision 1 | Revision 2 | Screens |
|---|---|---|---|
| 1 | Inspector at the right, showing "This scene", entries and Pending | No Inspector. **Comments** (a column on the paper) and **Split** (a second place beside the book) | S01, S04, S11 |
| 2 | Passage notes, review points, findings, pending points | One thing on the text: the **comment**, by you, a reader or Libreto | S08, S10, S11, S18 |
| 3 | Pending: its own list with states and a dismissed tab | Pending is the list of open comments. Resolve, or "Not a problem" | S11, S18 |
| 4 | Jot, and Libreto filing the note with "Filed under… Undo" | A box "Note for the Notebook" with Save and Cancel; nothing is filed for you | S10 |
| 5 | Notebook with themes (folders), wishes and kinds | A notes app: a list and one search box; pin and archive | S12 |
| 6 | Wishes with ☐ and four states; the premise as a pinned note | **What Libreto remembers**, visible and correctable; reminders at a place | S13 |
| 7 | Notes about Lena shown on her Canon entry, with buttons | The entry says "4 notes mention Lena"; names are the link. The Canon gains Story | S16 |
| 8 | The Prompter only proposed; "Looking at" chip; wide sheet | Asked is done with Undo; proposed waits for Accept / Deny; it teaches (Show me where); narrow centered chat; no chip | S21, S22 |
| 9 | Notes from conversations kept by themselves | A Keep sign on each answer; "Compare my notes with the book" is a button | S14 |
| 10 | Places at the top left; Text · Board in the middle; status bar in words | Places in the middle; Text · Board, Preview and a zoom slider in the status bar; one health sign; Show is back | S01 |
| 11 | Coming back as a card that fades | A plain dialog | S09 |
| 12 | Toasts and lines with Undo | Three kinds of message: comment, notice, tip (card, then bulb) | S39 |

Also in every picture: marks are lighter again, the balloon replaces the pencil and the filled bubble, paragraphs are set apart by space, and the Ask bar is one, short and centered.

### Every screen in revision 2

| Screen | In revision 2 |
|---|---|
| S01 The window | **Redrawn** |
| S02 The three places | Updated |
| S03 Three kinds of surface | Window frame only |
| S04 Split | **Redrawn** |
| S05 to S07 Start, AI setup, tour | Window frame only (your notes on them are listed under "Still to apply") |
| S08 Marks, selection bar, cards | Updated |
| S09 Coming back | Updated: a dialog |
| S10 A comment, and a note for the Notebook | **Redrawn** |
| S11 The Comments column | **Redrawn** (was The Inspector) |
| S12 The Notebook | **Redrawn** |
| S13 What Libreto remembers | **New** (was A wish, through its life) |
| S14 From the Prompter to the Notebook; comparing | **Redrawn** |
| S15 The Canon | Window frame only |
| S16 An entry of the Canon | Updated |
| S17 Names | Wording only |
| S18 A comment by Libreto, from open to resolved | **Redrawn**; S19 and S20 are merged into it and removed |
| S21 The Prompter | **Redrawn** |
| S22 What the Prompter gets and gives back | Updated |
| S23, S24 Long job, suggestions | Window frame and wording |
| S25 A review | **Redrawn** |
| S26 to S38 | Window frame and wording only: **not read by you yet**, go on from here |
| S39 When Libreto speaks | **New** |

### Still to apply

Notes of yours that these pictures do not show yet, so they are not forgotten: the select arrow style and a taller "What is it about" (S05); the explicit "let the AI read your book" and "what the AI may do" in step three (S06); the guided, blinking tour in the writer's language that also visits Notebook and Canon (S07); the symmetric panel buttons and one icon family drawn properly; Back and Forward as a pair in every list.

## What changed since draft 8 (written for revision 1)

Kept for reference. Where this section says Inspector, Pending list, Jot or wishes, the section above wins.

**In one sentence:** draft 8 had a Navigator with Book · Codex · Research, a side panel that did four jobs, a floating Ask button and a Review toggle; draft 9 has three places (Book · Notebook · Canon), an Inspector, the Prompter's bar and one Pending list, all fed by the Index.

### The fourteen changes

| # | Draft 8 | Draft 9 | See |
|---|---|---|---|
| 1 | Navigator sections Book · Codex · Research | **Three places, first level: Book · Notebook · Canon.** Text · Board is the second level, only on Book | S01, S02 |
| 2 | Codex: entries with lists of facts, partly editable | **Canon: read-only portraits** written from the book, listed by importance, the rest folded | S15, S16, S17 |
| 3 | Research, Inbox, Threads, Brief | **Notebook: one kind of note.** Libreto files it and says so with Undo. **Jot** for a quick note | S10, S12, S14 |
| 4 | No place for “what I want the book to do” | **Wishes**: notes with a To do, watched by Libreto, that close themselves | S13 |
| 5 | Review toggle, Review margin, Review list, Review all | **Pending: one list** of wishes, findings, questions and review points; points close themselves; a dismissal is kept | S18, S19, S20 |
| 6 | Floating Ask button, search-or-ask box, chat in the side panel | **The Prompter: one bar** at the foot of the text, one conversation per book, a sheet that rises | S21, S22 |
| 7 | Agents with chip, scope and quota forms, drafts, AI activity | **A long job**: estimate, a sign beside the bar, delivery to Pending | S23, S31 |
| 8 | Proposal cards, readers' changes, agent drafts: three mechanisms | **One suggestion for any size**; a review is an object in a list | S24, S25 |
| 9 | Side panel: Reference, Review margin, Ask, Book layout | **Inspector**: what is open, or one entry. **Split**: two real editors | S04, S11 |
| 10 | Pages as a third view; sheets over the window | **Three surfaces**: main window, workspace, dialog. Pages is the workspace **Design & export** | S03, S32 |
| 11 | Versions & history sheet; Undo vs Revert | **History** workspace, thinned copies, restore per change, **Story of this paragraph** | S27, S28, S29 |
| 12 | One Settings window with two scopes; styles partly in the app | **Settings** and **Book settings**; every style lives in the book | S33, S34 |
| 13 | AI through Claude Desktop first | **Set up the AI** assistant: ChatGPT sign-in, Claude through Claude Code, local model, pay per use; a monthly limit | S06, S30, S31 |
| 14 | — | New small things asked for in the notes: Undo and Redo buttons, **Tidy up**, the two-minute tour, “same or different” on opening a copy, goals off by default | S01, S07, S26, S35 |

### Every screen, and whether to read it

**NEW** = did not exist. **CHANGED** = existed and was redrawn; its magenta outlines show where. Screens of draft 8 that were not redrawn are listed in “Carried over from draft 8” near the end, each with what your notes change in it.

| Screen | Title | | Draft 8 screens it replaces |
|---|---|---|---|
| | **The frame** | | |
| S01 | The window | **CHANGED** | S00, S14 |
| S02 | The three places, and how information moves | **NEW** | S06, S07 |
| S03 | Three kinds of surface | **NEW** | S29, S31, S36 |
| S04 | Split: two editors | **CHANGED** | S12 |
| | **Starting** | | |
| S05 | Start and New book | **CHANGED** | S01 |
| S06 | Set up the AI | **NEW** | S37 |
| S07 | The two-minute tour | **NEW** | S43 |
| | **Writing** | | |
| S08 | Writing: marks, the selection bar and the cards | **CHANGED** | S03, S04, S09, S13 |
| S09 | Coming back | **CHANGED** | S05 |
| S10 | Two ways to write a note | **CHANGED** | S16 |
| S11 | The Inspector | **CHANGED** | S12 |
| | **The Notebook** | | |
| S12 | The Notebook | **NEW** | S07, S26, S27 |
| S13 | A wish, through its life | **NEW** | S25, S27 |
| S14 | How things get into the Notebook | **NEW** | S26, S27 |
| | **The Canon** | | |
| S15 | The Canon | **NEW** | S07 |
| S16 | An entry of the Canon | **CHANGED** | S25 |
| S17 | Names: everything Libreto may ask | **NEW** | S28, S49 |
| | **Pending** | | |
| S18 | Pending, the whole list | **NEW** | S17, S18, S19 |
| S19 | A pending point, up close | **NEW** | S17–S19 |
| S20 | Points that close themselves, and points you dismissed | **NEW** | S08, S27 |
| | **The Prompter** | | |
| S21 | The Prompter | **CHANGED** | S10, S11 |
| S22 | What the Prompter gets, and the three things it gives back | **NEW** | S02, S39 |
| S23 | A long job | **CHANGED** | S38, S39, S40 |
| | **Suggestions and reviews** | | |
| S24 | One suggestion, any size | **CHANGED** | S19, S21, S39 |
| S25 | A review | **CHANGED** | S17–S21 |
| S26 | Send a copy, open a copy | **CHANGED** | S20, S22 |
| | **History** | | |
| S27 | History | **CHANGED** | S29, S30 |
| S28 | Restore one change | **CHANGED** | S23, S30 |
| S29 | Story of this paragraph | **NEW** | S13, S40 |
| | **The Index** | | |
| S30 | The Index, as the writer sees it | **NEW** | — |
| S31 | Cost and the monthly limit | **NEW** | S40 |
| | **Book design and settings** | | |
| S32 | Design & export | **CHANGED** | S31–S34 |
| S33 | Styles | **CHANGED** | S09 |
| S34 | Settings, and Book settings | **CHANGED** | S41, S42 |
| S35 | Tidy up | **NEW** | S33 |
| | **Reference** | | |
| S36 | All the menus | **CHANGED** | S47 |
| S37 | When things go wrong | **CHANGED** | S46 |
| S38 | Empty places | **CHANGED** | S02, S49 |

Seventeen of the 38 are new. If time is short, read S02, S12, S13, S16, S18, S19, S21 and S22: they hold the new model. Then the task table and the questions at the end.

## Libreto in one minute

Libreto is a writing app for long texts, novels first. You write in the **Book**. Whatever else you keep (ideas, plans, research, links) goes in the **Notebook**, a plain list of notes that Libreto never edits. Libreto reads the book as you write and keeps the **Canon**: who and what is in it, and the story scene by scene. Anything said about a passage, by you, by a reader or by Libreto, is a **comment** beside that passage, and the open comments are the list of what waits for you. The AI is **the Prompter**: one bar under the text. It answers, does what you ask with Undo, proposes changes you accept, and shows you how to do things yourself.

## S01 · The window

**CHANGED · replaces draft 8 S00, S14**

This is the whole app in one picture, and every later screen is a detail of it. In the middle of the top bar, the three places: Book, Notebook, Canon. At the left, the list toggle, Back and Forward, Undo and Redo. At the right, Comments with its count, Split and Find. Under it a thin row says where you are and holds what shapes a paragraph (style, Center, list, +), the Note button and Show. The left column lists the place you are in; the middle is what you work on; one Ask bar sits at the foot. The status bar says Saved, the health of the rest, and statistics; at its right are the ways of looking at the book.

**Revision 2:** The Inspector is gone; Comments and Split replace it. Places moved to the middle; Text · Board, Preview and the zoom slider moved to the status bar. Jot became Note. The status bar has one health sign in place of the Index line, and no Pending count (it is on the Comments button). The toolbar row is new: tell me if it is still clean enough.

![The window](libreto-screens-d9-v2-2026-12-11-1750-img/01-s01-the-window.jpg)

## S02 · The three places, and how information moves

**NEW** · replaces draft 8 S06, S07

Not a screen but the model behind all of them. The Book is yours. The Notebook is yours too, and Libreto helps keep it. The Canon is Libreto's reading of the book and cannot be edited. The lower half answers the question raised again and again in the draft 8 notes: how does something written in one place become useful in another without the writer linking anything? Everything is read by the Index when a changed scene is left, and comes back in three quiet forms: a mark in the margin, one line with Undo, or an answer, note or suggestion from the Prompter.

**Changed from draft 8:** Codex is the Canon and is read-only; Research, Inbox, Threads and the Brief are the Notebook; the writer never files, links or assigns.

**Revision 2:** The Notebook column and the flow were updated: no filing, comments by Libreto in place of Pending, a notice only for what you did.

![The three places, and how information moves](libreto-screens-d9-v2-2026-12-11-1750-img/02-s02-the-three-places-and-how-information-moves.jpg)

## S03 · Three kinds of surface

**NEW** · replaces draft 8 S29, S31, S36

Everything Libreto shows is one of three things, and each looks different so nobody wonders where they are. The main window is where you write. A workspace takes the whole window for a job with its own tools and has its own header with “Back to the book”; there are four (Design & export, History, Statistics, Settings and Book settings). A dialog sits over the dimmed window for one decision. Draft 8 drew sheets that left Text · Board · Pages visible underneath; that is gone.

**Changed from draft 8:** Sheets and floating windows are replaced by workspaces and dialogs; the list of which is which is fixed.

![Three kinds of surface](libreto-screens-d9-v2-2026-12-11-1750-img/03-s03-three-kinds-of-surface.jpg)

## S04 · Split: a second place beside the book

**CHANGED · replaces draft 8 S12**

Press Split and choose what to put beside the book: another scene, the Notebook or the Canon. Use it to write one scene while reading another, to keep a note open while you write, or to read an entry. It is how you look things up now that there is no Inspector.

**Revision 2:** The half has only a title and a close mark (no second Book · Notebook · Canon switch, as you asked). It shows the real place, not a small version. The divider drags; double click makes halves. Comments follow the half with the cursor and fold to balloons when there is no room; the split never closes by itself. One Ask bar for both.

![Split: a second place beside the book](libreto-screens-d9-v2-2026-12-11-1750-img/04-s04-split-a-second-place-beside-the-book.jpg)

## S05 · Start and New book

**CHANGED** · replaces draft 8 S01

What you see when Libreto opens with no book, and the one dialog that creates one. The dialog asks for a title, what to start from (Novel, Paper, Article, Blank), the language, where to keep it, and optionally one or two lines about the book, which help the Prompter from the first page.

**Changed from draft 8:** No letter, icon, color or daily goal here (they moved to Book settings); the folder has its own line and shows the full path; a taken name stops with a clear choice instead of silently adding “2”; the optional “What is it about?”; the sample book is the two-minute tour and resets every time.

![Start and New book](libreto-screens-d9-v2-2026-12-11-1750-img/05-s05-start-and-new-book.jpg)

## S06 · Set up the AI

**NEW** · replaces draft 8 S37

Reached from the first start (“Not now” is always there), from Tools ▸ Set up the AI…, or from any control that needs the AI while none is set up. One assistant of three steps handles every sign-in and download with no terminal: choose how to pay, sign in or download, set a monthly limit and read what leaves the computer. The order is the agreed one: ChatGPT sign-in, Claude through Claude Code (marked experimental), a model on this computer, pay per use, and Connect Claude as a side door.

**Changed from draft 8:** Replaces the Claude Desktop-first settings page; a local model is offered only when the computer can run it; the limit and the privacy sentence are part of setup.

![Set up the AI](libreto-screens-d9-v2-2026-12-11-1750-img/06-s06-set-up-the-ai.jpg)

## S07 · The two-minute tour

**NEW** · replaces draft 8 S43

Offered at the first start and from Help. It is not a video and not a set of arrows: the writer does six things on a sample chapter, and each step waits until it is done. The six things are the six ideas of the app: type, break a scene, comment on a passage, write a note, open a name, ask and look at Comments.

**Changed from draft 8:** New. Tips are otherwise limited to one per session, shown in the status bar, never over the text.

![The two-minute tour](libreto-screens-d9-v2-2026-12-11-1750-img/07-s07-the-two-minute-tour.jpg)

## S08 · Writing: marks, the selection bar and the cards

**CHANGED** · replaces draft 8 S03, S04, S09, S13

The page while you write. Four marks can appear, each with its own shape: a wavy red line for a word the dictionary does not know, a dotted line under a name Libreto is not yet sure of, an amber tint with a filled bubble for your note, and a small balloon at the end of a paragraph that has a comment. Selecting anything, with the mouse or the keyboard, raises the small selection bar. Hovering a mark, or Ctrl+. with the cursor on it, opens one card that always has the same shape.

**Changed from draft 8:** The selection bar is fixed at five items; “new name?” and the balloon are new marks; suggestions are no longer underlines; keys are never printed on buttons (they are in tooltips and in Help ▸ Keys); underlines are 2 px thick.

**Revision 2:** Marks are back to their draft 8 weight; the balloon replaces the filled bubble and the hollow circle; the selection bar says Comment; the cards for a comment have Resolve.

![Writing: marks, the selection bar and the cards](libreto-screens-d9-v2-2026-12-11-1750-img/08-s08-writing-marks-the-selection-bar-and-the-card.jpg)

## S09 · Coming back

**CHANGED · replaces draft 8 S05**

When you open a book you left, a small dialog says what is new: comments by Libreto, long jobs that finished, reviews that arrived. Three lines at most.

**Revision 2:** A plain dialog in place of the fading card. Made by plain rules, no AI. “Don’t show this at start”, and Book ▸ Welcome back to see it at will.

![Coming back](libreto-screens-d9-v2-2026-12-11-1750-img/09-s09-coming-back.jpg)

## S10 · A comment on the text, and a note for the Notebook

**CHANGED · replaces draft 8 S16**

There are two things a writer may want to write down, and they look different on purpose. A **comment** belongs to a passage and stays beside it. A **note** belongs to the Notebook and leaves the page.

**Revision 2:** Jot, the filing line and the wish are gone. The comment has Save and Cancel and a key (Ctrl+Alt+M). A faint balloon at the end of the paragraph under the mouse lets you comment without selecting. The note box is titled “Note for the Notebook”, and on Save it flies to Notebook in the bar.

![A comment on the text, and a note for the Notebook](libreto-screens-d9-v2-2026-12-11-1750-img/10-s10-a-comment-on-the-text-and-a-note-for-the-not.jpg)

## S11 · The Comments column

**CHANGED · was “The Inspector”**

Everything that waits for you is a comment, and all open comments are in one column on the paper, at the right of the text, in book order. It has its own scrollbar and is tied to the text both ways.

**Revision 2:** Replaces the Inspector and the Pending list. One choice box: All open, Mine, Libreto, each review by sender and full date, Resolved. No “This scene” panel and no tabs.

![The Comments column](libreto-screens-d9-v2-2026-12-11-1750-img/11-s11-the-comments-column.jpg)

## S12 · The Notebook

**CHANGED · replaces draft 8 S06, S07, S26, S27**

The second place is a notes app, like the one on a phone: a list of notes at the left, the open note in the middle, one search box. A note can be a line or a long text, with lists, checklists, links, pictures and PDF.

**Revision 2:** No themes or folders, no kinds, no wishes, no “About” or “Where”. The title is optional: Libreto fills it in later if you leave it empty and never changes one you typed. Search suggests names and topics as you type. Links show as previews. Pin and Archive are the only tidying tools.

![The Notebook](libreto-screens-d9-v2-2026-12-11-1750-img/12-s12-the-notebook.jpg)

## S13 · What Libreto remembers

**NEW in revision 2 · replaces “A wish, through its life”**

So that the Prompter knows your side of the book and not only what is written, Libreto keeps one short page: what this is, what you want, what was decided, what is still open, and how you like to work. You can read it and correct it.

**Revision 2:** New. It takes the place of wishes and of the premise note. It lives in Book settings. Lines link to their source. It is updated after a quiet spell in a conversation or at the next start, never while you close the book.

![What Libreto remembers](libreto-screens-d9-v2-2026-12-11-1750-img/13-s13-what-libreto-remembers.jpg)

## S14 · From the Prompter to the Notebook, and comparing notes with the book

**CHANGED**

Two bridges between the conversation, the notes and the book. You keep an answer with one sign. And when you want to know whether the book has caught up with your notes, you press Compare.

**Revision 2:** Nothing is kept or filed by itself any more. “Added to the Notebook” is a line of the chat. Compare is new: all notes, some or one; it returns comments and a short report, and offers to archive notes that look done.

![From the Prompter to the Notebook, and comparing notes with the book](libreto-screens-d9-v2-2026-12-11-1750-img/14-s14-from-the-prompter-to-the-notebook-and-compar.jpg)

## S15 · The Canon

**NEW** · replaces draft 8 S07

The third place: what the book says, as Libreto read it. The list shows the names that matter, most important first, each with the first line of its portrait; the rest are folded under Minor. Nothing here is maintained by hand.

**Changed from draft 8:** Listed by weight, not by kind or alphabet; Minor, No longer in the book and New names? are new; no “New entry” button.

![The Canon](libreto-screens-d9-v2-2026-12-11-1750-img/15-s15-the-canon.jpg)

## S16 · An entry of the Canon

**CHANGED** · replaces draft 8 S25

One entry. At the top the name, its optional picture and the two buttons every entry has. Then the portrait, a few paragraphs of prose whose sentences link to the scenes they rest on. Below, sections that open on demand. On the right, where the entry appears, its relations, and the writer's own notes about it. At the foot, “Worth a look”.

**Changed from draft 8:** A written portrait instead of lists of facts; sections fold so a long entry stays one page; your notes sit beside the portrait and are never mixed into it; the kind selector is gone from the page (it is in the right-click menu).

**Revision 2:** The two buttons with the name are gone; the entry ends with “In your Notebook: 4 notes mention Lena”; Worth a look lists comments by Libreto.

![An entry of the Canon](libreto-screens-d9-v2-2026-12-11-1750-img/16-s16-an-entry-of-the-canon.jpg)

## S17 · Names: everything Libreto may ask

**NEW** · replaces draft 8 S28, S49

Six small situations, and the whole of how entries come to exist, merge, split and get corrected. None is a dialog. Most resolve by themselves; when Libreto is unsure it asks once and remembers the answer as the writer's decision.

**Changed from draft 8:** New, from the Index specification. The memory of “Not a name” is a point proposed but not yet reviewed.

![Names: everything Libreto may ask](libreto-screens-d9-v2-2026-12-11-1750-img/17-s17-names-everything-libreto-may-ask.jpg)

## S18 · A comment by Libreto, from open to resolved

**CHANGED · replaces revision 1 S18, S19, S20**

What the Index finds, what a long job returns and what Compare reports all arrive as comments by Libreto on the passage they concern. This screen follows one from open to resolved.

**Revision 2:** Three screens became one. Four fixed actions: Show both, Resolve, Not a problem, Ask. No states, no dismissed list. “Not a problem” is your decision and is kept.

![A comment by Libreto, from open to resolved](libreto-screens-d9-v2-2026-12-11-1750-img/18-s18-a-comment-by-libreto-from-open-to-resolved.jpg)

## S21 · The Prompter

**CHANGED · replaces draft 8 S10, S11**

The AI has one place: the Ask bar. Its conversation rises above the bar as a narrow sheet, centered like the text, and looks like any chat.

**Revision 2:** Narrow and centered; no “Looking at” chip and no drawing of a prompter’s box. What you ask is done at once with Undo; what it proposes has Accept and Deny, or you just answer. “Show me where” makes the real button blink.

![The Prompter](libreto-screens-d9-v2-2026-12-11-1750-img/19-s21-the-prompter.jpg)

## S22 · What the Prompter gets, and the three things it gives back

**NEW** · replaces draft 8 S02, S39

Two halves of one contract. On the left, what goes with a question: a short package Libreto builds, never the book. On the right, the only three things that can come back: an answer, a note, or a suggestion in the text. The table at the foot is what the Prompter never does.

**Changed from draft 8:** New.

**Revision 2:** The package is no longer opened from a chip; result 2 is “something done, with Undo”; result 3 is a proposal you accept.

![What the Prompter gets, and the three things it gives back](libreto-screens-d9-v2-2026-12-11-1750-img/20-s22-what-the-prompter-gets-and-the-three-things.jpg)

## S23 · A long job

**CHANGED** · replaces draft 8 S38, S39, S40

Some requests take minutes: read eight chapters for pace, draft a scene from a note. They run apart. A large one shows its estimate first; while it runs there is a sign beside the bar; when it ends it delivers to Comments, never into the text.

**Changed from draft 8:** No agent chip, scope form, quota form or “AI activity” page; a job's remarks arrive as one review.

![A long job](libreto-screens-d9-v2-2026-12-11-1750-img/21-s23-a-long-job.jpg)

## S24 · One suggestion, any size

**CHANGED** · replaces draft 8 S19, S21, S39

Whoever proposes a change to the text, and however large, it looks the same: old words struck through, new words tinted, with a small bar offering Accept and Reject. The picture shows a reader's small edit, a suggestion the writer typed inside, and a whole suggested scene.

**Changed from draft 8:** One mechanism replaces proposal cards, readers' changes and agent drafts; typing inside makes it yours (Keep / Restore original) and it is kept on leaving the scene.

![One suggestion, any size](libreto-screens-d9-v2-2026-12-11-1750-img/22-s24-one-suggestion-any-size.jpg)

## S25 · A review

**CHANGED · replaces draft 8 S19 to S23**

A review is one reader’s comments and suggested changes. You go through it in the Comments column, filtered to that review, with the text beside it.

**Revision 2:** Shown in the Comments column, not in the Inspector. Named by sender and full date. Three ways in, including asking the Prompter. Suggested changes show while that review is chosen.

![A review](libreto-screens-d9-v2-2026-12-11-1750-img/23-s25-a-review.jpg)

## S26 · Send a copy, open a copy

**CHANGED** · replaces draft 8 S20, S22

The book is a folder while you work. To give it to someone you send a copy: one `.libreto` file. Opening a copy of a book you already have first says whether it is the same as yours or how many passages differ, and offers to show the difference or open it apart.

**Changed from draft 8:** Tidy up is offered before sending; the copy says how it differs; no separate compare tool; a copy never replaces a book.

![Send a copy, open a copy](libreto-screens-d9-v2-2026-12-11-1750-img/24-s26-send-a-copy-open-a-copy.jpg)

## S27 · History

**CHANGED** · replaces draft 8 S29, S30

A workspace, opened from File ▸ History. Libreto keeps a full copy of every scene you change and thins them as time passes. The left column is time; the center shows what differs between the chosen moment and now.

**Changed from draft 8:** A workspace instead of a sheet; thinning stated in one sentence; named versions made by Libreto before large changes; moved paragraphs shown as moved; unchanged paragraphs fold and unfold; search in the past.

![History](libreto-screens-d9-v2-2026-12-11-1750-img/25-s27-history.jpg)

## S28 · Restore one change

**CHANGED** · replaces draft 8 S23, S30

Inside History, click one change. A small card floats beside it with the old and the new, and three choices: take the old, keep the new, or edit. Done applies what you took back and leaves everything else as it is today.

**Changed from draft 8:** Per change instead of per paragraph; “Edit” allows a mix; Done is defined; the word Revert is gone (it is Undo for the last thing, Restore for the past).

![Restore one change](libreto-screens-d9-v2-2026-12-11-1750-img/26-s28-restore-one-change.jpg)

## S29 · Story of this paragraph

**NEW** · replaces draft 8 S13, S40

Right-click a paragraph and choose Story of this paragraph. A split shows how it came to be what it is: each change with its date and its author.

**Changed from draft 8:** New. It also answers which words came from the AI, without tinting the page.

![Story of this paragraph](libreto-screens-d9-v2-2026-12-11-1750-img/27-s29-story-of-this-paragraph.jpg)

## S30 · The Index, as the writer sees it

**NEW**

The Index is the heart of the app and has no screen. The writer meets it twice: once as a question (“Let Libreto read your book?”, with the cost and what leaves the computer), and from then on as a small sign in the status bar with five states.

**Changed from draft 8:** New, from the Index specification.

![The Index, as the writer sees it](libreto-screens-d9-v2-2026-12-11-1750-img/28-s30-the-index-as-the-writer-sees-it.jpg)

## S31 · Cost and the monthly limit

**NEW** · replaces draft 8 S40

Book settings ▸ AI in this book. The monthly limit, how much is used, where it went by kind of work, and four switches for what the Prompter may do by itself. Below, the two notices (at 80 % and at 100 %).

**Changed from draft 8:** Replaces “AI activity” with its sessions and “revert a session”.

![Cost and the monthly limit](libreto-screens-d9-v2-2026-12-11-1750-img/29-s31-cost-and-the-monthly-limit.jpg)

## S32 · Design & export

**CHANGED** · replaces draft 8 S31–S34

What draft 8 called the Pages view is a workspace. Here the writer decides which pages the book has, picks a look and a paper size, sees the result one, two or many pages at a time, and exports or prints.

**Changed from draft 8:** A workspace; the list of usual pages in their usual order; Many pages; Libreto points at lonely lines; one-sided or two-sided paper decides which options show; scene break look.

![Design & export](libreto-screens-d9-v2-2026-12-11-1750-img/30-s32-design-export.jpg)

## S33 · Styles

**CHANGED** · replaces draft 8 S09

Styles say what a piece of text is (a letter, a thought), not how it looks. Creating one is a small dialog, and there are two of them: for a paragraph and for a few words. The third dialog takes styles from another book.

**Changed from draft 8:** Two dialogs; Serif, Sans, Typewriter instead of “face role”; Underline; styles live only in the book. Taking styles from a `.libreto` copy is a point proposed but not yet reviewed.

![Styles](libreto-screens-d9-v2-2026-12-11-1750-img/31-s33-styles.jpg)

## S34 · Settings, and Book settings

**CHANGED** · replaces draft 8 S41, S42

Two windows that never mix. Settings is about Libreto on this computer and is in Tools. Book settings is about this book, is saved inside it, and is in the Book menu.

**Changed from draft 8:** Two windows instead of one with two scopes; no shared search; a reset per page; page color is the theme (Light, Dark, As the system).

![Settings, and Book settings](libreto-screens-d9-v2-2026-12-11-1750-img/32-s34-settings-and-book-settings.jpg)

## S35 · Tidy up

**NEW** · replaces draft 8 S33

Tools ▸ Tidy up: one dialog with the usual suspects of a manuscript (double spaces, straight quotes, hyphens for dialogue dashes), each with its count and an example, none of them needing the AI. It is also offered before Export and before Send a copy.

**Changed from draft 8:** New.

![Tidy up](libreto-screens-d9-v2-2026-12-11-1750-img/33-s35-tidy-up.jpg)

## S36 · All the menus

**CHANGED** · replaces draft 8 S47

Every menu of the menu bar and the six right-click menus. Tinted rows are new or renamed since draft 8. The Book menu is new: Comments, Reviews, Statistics, Book settings.

**Changed from draft 8:** Book menu; View lists the three places and Split; “Plain (no style)” instead of “Clear style”; “This passage is in…” instead of “Language of this passage”; “Keys” instead of “Keys here”; “Open in the other half” instead of “Open beside the text”.

![All the menus](libreto-screens-d9-v2-2026-12-11-1750-img/34-s36-all-the-menus.jpg)

## S37 · When things go wrong

**CHANGED** · replaces draft 8 S46

Nine failures and what the writer sees for each. Every message says what happened and what to do next, and only one of them cannot be closed: the book not being saved.

**Changed from draft 8:** The unsaved state is a red band, much louder than before; one recovery after a crash, never a list; the AI cases are new.

![When things go wrong](libreto-screens-d9-v2-2026-12-11-1750-img/35-s37-when-things-go-wrong.jpg)

## S38 · Empty places

**CHANGED** · replaces draft 8 S02, S49

What each place shows before it has anything: one sentence and one action.

**Changed from draft 8:** The AI door on an empty chapter says so when the AI is not set up; the Canon without AI is a plain list of names; Comments 0 keeps its place.

![Empty places](libreto-screens-d9-v2-2026-12-11-1750-img/36-s38-empty-places.jpg)

## S39 · When Libreto speaks: comment, notice, tip

**NEW in revision 2**

Libreto has three ways of telling you something, and each has one look and one place. About the text: a comment. About what you just did: a notice with Undo. About how to work with Libreto: a tip beside the thing it concerns.

**Revision 2:** New. Tips are written by us and triggered by plain rules. A tip is a card the first time and a bulb afterwards. Offers to talk are tips. The welcome of each place is a tip.

![When Libreto speaks: comment, notice, tip](libreto-screens-d9-v2-2026-12-11-1750-img/37-s39-when-libreto-speaks-comment-notice-tip.jpg)

## Frequent tasks, counted

The rule: a frequent task takes two steps where possible and three at most, starting from a control that is visible. A step is one click, one key, or one menu choice; typing the content itself is not counted.

| Task | Steps | How |
|---|---|---|
| Write | 0 | The cursor is in the text |
| New chapter | 1 | “+ New chapter” in the Navigator |
| Scene break | 1 | Type `***` on its own line |
| Comment on a passage | 2 | Select ▸ Comment (or the balloon at the end of the paragraph: 1) |
| Note for the Notebook | 1 | Note (then type, Save) |
| Look up a name while writing | 1 | Click the name: its card opens |
| Read a whole entry | 2 | Canon ▸ the name |
| Ask about what is selected | 2 | Select ▸ Ask |
| Ask anything | 1 | Click the Prompter bar (then type, Enter) |
| See what is waiting | 1 | Comments |
| Settle a comment | 1 | Its button in the column |
| Accept or reject a suggestion | 1 | The button on its bar |
| Accept a review's small edits together | 3 | Comments ▸ choose the review ▸ Accept the small ones |
| See two passages side by side | 1 or 2 | “Show both” on a comment; or Split ▸ Another scene |
| Find a word | 2 | Find ▸ type |
| Rename a character everywhere | 3 | Right-click the name ▸ Rename everywhere… ▸ Rename |
| Make a word an entry | 3 | Right-click ▸ Make this a name ▸ its kind |
| Set a scene aside | 2 | Right-click it ▸ Set aside |
| Keep an answer of the Prompter | 1 | Keep, under the answer |
| Bring back an earlier wording | 3 | Right-click the paragraph ▸ Story of this paragraph ▸ Bring back… |
| See what changed since a day | 3 | File ▸ History ▸ the day |
| Send a copy to a reader | 3 | File ▸ Send a copy… ▸ Save the copy |
| Bring in a reader's review | 3 | Open the file ▸ See what is different ▸ Bring in as a review |
| Export a PDF | 3 | File ▸ Export… ▸ Export |
| Tidy the manuscript | 3 | Tools ▸ Tidy up… ▸ Fix all |
| Change light or dark | 3 | Tools ▸ Settings… ▸ Dark |
| Set a daily goal | 3 | Book ▸ Book settings… ▸ Goals |

Nothing frequent takes more than three. Setting up the AI takes three screens, once.

## The twelve rules of use, checked

| Rule | Where draft 9 answers it |
|---|---|
| 1. Show what is happening | One line with Undo after every act of Libreto (S10, S13, S14, S17); the Index sign (S30); the job sign (S23) |
| 2. The writer's words | Book, Notebook, Canon, Comments, the Prompter, Set aside, Tidy up, Take the old / Keep the new. No “index”, “sync”, “agent”, “session”, “revert” on screen |
| 3. Undo instead of “Are you sure?” | Everywhere except Remove a review and Delete a note, which cannot be undone after the session |
| 4. The same thing looks the same | One card shape (S08, S19), one suggestion (S24), one line-with-Undo, one set of buttons |
| 5. Mistakes hard to make | A taken book name stops (S05); a copy never replaces a book (S26); a version is saved before every large change (S27, S35) |
| 6. Show the choices | Selection bar, point actions, the three choices of a restore (S28) |
| 7. Frequent near, rare in menus | Toolbar: places, Undo, Note, Comments, Split, Find. Menus: everything else (S36) |
| 8. Fewer choices at each moment | Sections of an entry fold (S16); Minor folds (S15); two style dialogs (S33) |
| 9. As other programs do | Menu bar, Ctrl+Z, Ctrl+F, Enter sends, struck and tinted changes as in Word |
| 10. Nothing that is not needed now | The frame lost the goal ring, style chip, page number and Review toggle (S01) |
| 11. Errors say what happened and what to do | S37 |
| 12. Keyboard, enlargement, never color alone | Every mark has its own shape (S08); the selection bar on keyboard selection; Alt+↓ and Alt+↑ walk the points; underlines 2 px |

## Carried over from draft 8

These screens of draft 8 keep their design inside the new frame and were not redrawn. Each line says what your notes change. Tell me which you want redrawn for the final specification.

| Draft 8 screen | In draft 9 | What your notes change |
|---|---|---|
| S06 The Navigator on Book | Kept | A line separates Front, the chapters and Back. “Set aside” replaces Discarded and Unplaced, and is one right-click away; Delete offers “Set aside instead”. Parts can be unnumbered too. Clicking “where you are” in the toolbar reveals that scene in the Navigator. Front and back pages follow the usual order of a book (S32) |
| S08 Scene breaks and structure edits | Kept | Lists by typing “- ” or “1. ”. A rejected scene-break suggestion is a dismissal: not offered again at that place; a break you type there yourself is simply a break. A proposed scene shows in the Navigator as a dashed row with Accept. Undoing a deleted chapter puts it back between the same neighbors and says where. Notices stay until ✕ and say “set aside”, not “deleted”. “Make them chapters” is never confirmed by itself |
| S13 Show names and styles | Kept, in View ▸ Show | Notes, Suggestions and Names are independent checkboxes. With Names on, confirmed names are tinted and a plain click opens the entry. Provenance lines are gone: Story of this paragraph answers it (S29) |
| S15 Focus and the sprint | Kept as View ▸ Just the text | A sprint belongs to Goals and exists only if a goal is set. Its end card stays until closed, with an optional sound |
| S24 Board | Kept as the second level of Book | One row of cards per chapter; storylines are dropped from version 1. Moving a card moves the scene at once, with Undo. A card's split shows the scene's summary from the Index, its notes and its comments. A card with no text is a planned scene |
| S28 Find, Replace and Rename | Kept | Drawn with the standard controls of the app. Replace all and Rename everywhere save a version first and list anything that looks risky before applying. Search with patterns stays under “Advanced”, with its help |
| S33 Book details | Now Book settings ▸ General and Language & typography (S34) | Pen name or motto for contests, and an export that leaves the author out everywhere. Typographic rules correct what you type and what you tidy; they never rewrite text that is already right |
| S34 Export and Print | Dialogs of Design & export (S32) | Export works without opening the workspace. Paper size, double spacing and notes are separate choices. “This chapter” exports the one the cursor is in; a list lets you choose others. A preview is part of the dialog |
| S35 Bring in a Word manuscript | Kept as “Bring in a manuscript…” | Also text, Markdown and OpenDocument; PDF later. Styles are matched by name and look, and with the AI Libreto proposes the rest. Word's own style names are remembered so that exporting to Word gives them back. Comments and tracked changes arrive as a review (S25). Typos are not listed at import: Tidy up is offered after it. Names are found by the Index |
| S36 Statistics, goals and shape | A workspace | Goals off until set. The Shape tab uses the top listed names of the Canon by default and lets you change them; hovering shows the numbers; typical ranges for a novel show as gray guides |
| S43 Help, tips and tutorials | Kept | Asking the Prompter “how do I…?” answers from Help with a “Show me” button. At most one tip per session, in the status bar. Help is updated in the same change as any change to the interface |
| S44 A long book and long names | Kept | Titles are shortened in the Navigator only, never in the text. A series comes later; the files are ready for it |
| S45 Zoom, interface size and window width | Kept | Ctrl with + and − changes the text size; the size of buttons and lists is in Settings. Under 1100 px the Navigator folds by itself; a split opens over the margin |
| S48 Keys | Settings ▸ Keys | Ctrl+click is decided; its warning and checkbox are gone. Next and previous point are two rows |
| S50 The alternative, four modes | Dropped | |

## Points proposed but not yet reviewed

Section 13 of the core decisions lists four points that were proposed in answer to round 4 and never reviewed. They are drawn here so they can be judged in place.

| Point | Where it shows |
|---|---|
| A word judged not to be a name is remembered and looked at again | S17, first card |
| The conversation is summarized by a small model now and then | S21, legend 5 |
| Styles can be taken from a `.libreto` copy | S33, third dialog |
| Free up space is offered at 50 MB of text history | S27, legend 6 |

## Questions

1. **The toolbar row** (style, Center, list, +, Note, Show): you liked the toolbar clean. Is this still clean enough, or should Center and list go inside “+”?
2. **Comments column over Split**: drawn in S04 as balloons when there is no room. Good enough?
3. **The Board** without storylines in version 1: one row of cards per chapter. Enough?
4. **“Not a problem”** on a comment by Libreto is remembered for good. Right, or should it be asked again after a big rewrite?
5. Which of the **carried-over screens** do you want redrawn before the final specification? Focus mode (“Just the text”) is the first candidate, since you missed it.
