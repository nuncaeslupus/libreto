# Libreto — Specification

> Readable copy of the specification: the document and its pictures. Generated 2026-12-10. The annotatable version is [`libreto-screens-d9-v1-2026-12-10-0122-reader.html`](libreto-screens-d9-v1-2026-12-10-0122-reader.html).

## Preamble & scope

**Status**: for annotation
**Revision**: 1

Draft 9 redraws the app on the decisions agreed after the notes on draft 8 (`../core-decisions-d9.md`) and on the Index specification (`../index-spec.md`). It should be one of the last drafts before the final specification. **Read the next section first: it says what changed, so the rest can be skimmed.** In the pictures, a magenta dashed outline marks what is new or changed since draft 8; magenta is not part of the app.

The rule above all others: **easy, predictable, useful, intuitive**, for a writer who is not technical.

## Read this first: what changed since draft 8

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

Libreto is a writing app for long texts, novels first. You write in the **Book**. Whatever else you keep (ideas, plans, wishes, research) goes in the **Notebook** as notes, which Libreto files for you. Libreto reads the book as you write and keeps the **Canon**: who and what is in it, as portraits with links. Whatever needs your attention, yours or found by Libreto or by a reader, waits in one list, **Pending**, and most of it closes by itself when the text settles it. The AI is **the Prompter**: one bar under the text; it answers, keeps a note, or suggests a change, and nothing enters your text until you accept it. Everything except the Prompter and the Canon's portraits works without AI.

## S01 · The window

**CHANGED** · replaces draft 8 S00, S14

This is the whole app in one picture, and every later screen is a detail of it. Top left, the switch between the three places: Book, Notebook, Canon. Beside it Back and Forward, then Undo and Redo, then where you are. In the middle of the toolbar, Text · Board, which exists only on Book. On the right: Jot, Split, Find and the Inspector toggle. The left column lists the place you are in; the middle is what you work on; at its foot is the Prompter's bar; the right column is the Inspector. The status bar says words, Saved, the Pending count and the state of the Index.

**Changed from draft 8:** Places switch instead of Navigator sections; Undo and Redo buttons; Pages left the view switch; Jot and Split buttons; the side panel is the Inspector; the Ask button became the Prompter bar; Review toggle, goal ring, style chip and page number left the frame; Pending count and Index sign arrived.

![The window](libreto-screens-d9-v1-2026-12-10-0122-img/01-s01-the-window.jpg)

## S02 · The three places, and how information moves

**NEW** · replaces draft 8 S06, S07

Not a screen but the model behind all of them. The Book is yours. The Notebook is yours too, and Libreto helps keep it. The Canon is Libreto's reading of the book and cannot be edited. The lower half answers the question raised again and again in the draft 8 notes: how does something written in one place become useful in another without the writer linking anything? Everything is read by the Index when a changed scene is left, and comes back in three quiet forms: a mark in the margin, one line with Undo, or an answer, note or suggestion from the Prompter.

**Changed from draft 8:** Codex is the Canon and is read-only; Research, Inbox, Threads and the Brief are the Notebook; the writer never files, links or assigns.

![The three places, and how information moves](libreto-screens-d9-v1-2026-12-10-0122-img/02-s02-the-three-places-and-how-information-moves.jpg)

## S03 · Three kinds of surface

**NEW** · replaces draft 8 S29, S31, S36

Everything Libreto shows is one of three things, and each looks different so nobody wonders where they are. The main window is where you write. A workspace takes the whole window for a job with its own tools and has its own header with “Back to the book”; there are four (Design & export, History, Statistics, Settings and Book settings). A dialog sits over the dimmed window for one decision. Draft 8 drew sheets that left Text · Board · Pages visible underneath; that is gone.

**Changed from draft 8:** Sheets and floating windows are replaced by workspaces and dialogs; the list of which is which is fixed.

![Three kinds of surface](libreto-screens-d9-v1-2026-12-10-0122-img/03-s03-three-kinds-of-surface.jpg)

## S04 · Split: two editors

**CHANGED** · replaces draft 8 S12

Press Split in the toolbar and the center divides into two editors. Use it to write one scene while reading another, to settle a contradiction with both passages in view, or to keep a note or a Canon entry beside the scene. Draft 8 opened a chapter “beside the text” in the side panel, read-only; the notes asked for two real editors, reachable in one step.

**Changed from draft 8:** Both halves edit; one button; each half scrolls the whole book and has its own “where am I”; “Open in the other half” on every link, search hit and pending point.

![Split: two editors](libreto-screens-d9-v1-2026-12-10-0122-img/04-s04-split-two-editors.jpg)

## S05 · Start and New book

**CHANGED** · replaces draft 8 S01

What you see when Libreto opens with no book, and the one dialog that creates one. The dialog asks for a title, what to start from (Novel, Paper, Article, Blank), the language, where to keep it, and optionally one or two lines about the book, which help the Prompter from the first page.

**Changed from draft 8:** No letter, icon, color or daily goal here (they moved to Book settings); the folder has its own line and shows the full path; a taken name stops with a clear choice instead of silently adding “2”; the optional “What is it about?”; the sample book is the two-minute tour and resets every time.

![Start and New book](libreto-screens-d9-v1-2026-12-10-0122-img/05-s05-start-and-new-book.jpg)

## S06 · Set up the AI

**NEW** · replaces draft 8 S37

Reached from the first start (“Not now” is always there), from Tools ▸ Set up the AI…, or from any control that needs the AI while none is set up. One assistant of three steps handles every sign-in and download with no terminal: choose how to pay, sign in or download, set a monthly limit and read what leaves the computer. The order is the agreed one: ChatGPT sign-in, Claude through Claude Code (marked experimental), a model on this computer, pay per use, and Connect Claude as a side door.

**Changed from draft 8:** Replaces the Claude Desktop-first settings page; a local model is offered only when the computer can run it; the limit and the privacy sentence are part of setup.

![Set up the AI](libreto-screens-d9-v1-2026-12-10-0122-img/06-s06-set-up-the-ai.jpg)

## S07 · The two-minute tour

**NEW** · replaces draft 8 S43

Offered at the first start and from Help. It is not a video and not a set of arrows: the writer does six things on a sample chapter, and each step waits until it is done. The six things are the six ideas of the app: type, break a scene, note a passage, jot, open a name, ask and look at Pending.

**Changed from draft 8:** New. Tips are otherwise limited to one per session, shown in the status bar, never over the text.

![The two-minute tour](libreto-screens-d9-v1-2026-12-10-0122-img/07-s07-the-two-minute-tour.jpg)

## S08 · Writing: marks, the selection bar and the cards

**CHANGED** · replaces draft 8 S03, S04, S09, S13

The page while you write. Four marks can appear, each with its own shape: a wavy red line for a word the dictionary does not know, a dotted line under a name Libreto is not yet sure of, an amber tint with a filled bubble for your note, and a hollow circle in the margin where a pending point applies. Selecting anything, with the mouse or the keyboard, raises the small selection bar. Hovering a mark, or Ctrl+. with the cursor on it, opens one card that always has the same shape.

**Changed from draft 8:** The selection bar is fixed at five items; “new name?” and the pending circle are new marks; suggestions are no longer underlines; keys are never printed on buttons (they are in tooltips and in Help ▸ Keys); underlines are 2 px thick.

![Writing: marks, the selection bar and the cards](libreto-screens-d9-v1-2026-12-10-0122-img/08-s08-writing-marks-the-selection-bar-and-the-card.jpg)

## S09 · Coming back

**CHANGED** · replaces draft 8 S05

When you open a book you have worked on, the cursor is where you left it and one card says what waits: what is new in Pending, what closed by itself, and what arrived. Nothing else. It stays until you close it.

**Changed from draft 8:** No “catch up”, no summary of the last session, no goal line, no clippings or inbox; closes only by ✕ or a button, with a fade.

![Coming back](libreto-screens-d9-v1-2026-12-10-0122-img/09-s09-coming-back.jpg)

## S10 · Two ways to write a note

**CHANGED** · replaces draft 8 S16

There is one kind of note and two ways to write it. On a passage: select, press Note, type, Enter. For an idea that belongs to no passage: press Jot in the toolbar (or its key), type, Enter, and you are back in your sentence. After saving, one line says what Libreto understood and offers Undo.

**Changed from draft 8:** Jot is new; Enter saves and Shift+Enter makes a new line (reversed from draft 8, as asked); Libreto files the note and says so; a note on a place (no words selected) shows as a small amber bar.

![Two ways to write a note](libreto-screens-d9-v1-2026-12-10-0122-img/10-s10-two-ways-to-write-a-note.jpg)

## S11 · The Inspector

**CHANGED** · replaces draft 8 S12

The right column has a name now and two jobs. It shows what there is about whatever is open (the scene's notes, its pending points, the names in it), or it shows one entry of the Canon beside the text when you click a name. It has its own Back.

**Changed from draft 8:** It no longer holds the conversation, the book layout or a chapter to read; “This scene / Whole book” turns it into Pending.

![The Inspector](libreto-screens-d9-v1-2026-12-10-0122-img/11-s11-the-inspector.jpg)

## S12 · The Notebook

**NEW** · replaces draft 8 S07, S26, S27

The second place. Everything the writer keeps that is not the manuscript: ideas, plans, wishes, research, pictures, and what was kept from conversations. The left column lists three fixed lists and then themes, which are folders. The center shows the notes of a theme as a page of cards, or one note alone. Under each note, in gray, is what Libreto understood about it; clicking a chip corrects it.

**Changed from draft 8:** Replaces Research, the Inbox, Threads and the Brief. The book's premise (“What is it about?”) is the first note of the Notebook, pinned.

![The Notebook](libreto-screens-d9-v1-2026-12-10-0122-img/12-s12-the-notebook.jpg)

## S13 · A wish, through its life

**NEW** · replaces draft 8 S25, S27

A wish is a note with a To do about the book: something the writer wants to be true of the text. This picture follows one wish from the moment it is jotted to the moment the text fulfils it, and shows the fourth exit: changing your mind. This is the mechanism behind “remember you wanted Lena to be stronger”.

**Changed from draft 8:** New. Wishes are checked only when a scene that concerns them changes; they never interrupt.

![A wish, through its life](libreto-screens-d9-v1-2026-12-10-0122-img/13-s13-a-wish-through-its-life.jpg)

## S14 · How things get into the Notebook

**NEW** · replaces draft 8 S26, S27

Five ways in, and none of them is a form. The picture shows the fourth: after a conversation in which the writer decided something, Libreto keeps it as notes and says so in one line with Undo. Research is asked of the Prompter and kept with one button; there is no embedded browser in version 1.

**Changed from draft 8:** No Inbox; no “add a fact to the Codex”; notes from conversations carry the lines they came from; a setting chooses between by itself, ask me, never.

![How things get into the Notebook](libreto-screens-d9-v1-2026-12-10-0122-img/14-s14-how-things-get-into-the-notebook.jpg)

## S15 · The Canon

**NEW** · replaces draft 8 S07

The third place: what the book says, as Libreto read it. The list shows the names that matter, most important first, each with the first line of its portrait; the rest are folded under Minor. Nothing here is maintained by hand.

**Changed from draft 8:** Listed by weight, not by kind or alphabet; Minor, No longer in the book and New names? are new; no “New entry” button.

![The Canon](libreto-screens-d9-v1-2026-12-10-0122-img/15-s15-the-canon.jpg)

## S16 · An entry of the Canon

**CHANGED** · replaces draft 8 S25

One entry. At the top the name, its optional picture and the two buttons every entry has. Then the portrait, a few paragraphs of prose whose sentences link to the scenes they rest on. Below, sections that open on demand. On the right, where the entry appears, its relations, and the writer's own notes about it. At the foot, “Worth a look”.

**Changed from draft 8:** A written portrait instead of lists of facts; sections fold so a long entry stays one page; your notes sit beside the portrait and are never mixed into it; the kind selector is gone from the page (it is in the right-click menu).

![An entry of the Canon](libreto-screens-d9-v1-2026-12-10-0122-img/16-s16-an-entry-of-the-canon.jpg)

## S17 · Names: everything Libreto may ask

**NEW** · replaces draft 8 S28, S49

Six small situations, and the whole of how entries come to exist, merge, split and get corrected. None is a dialog. Most resolve by themselves; when Libreto is unsure it asks once and remembers the answer as the writer's decision.

**Changed from draft 8:** New, from the Index specification. The memory of “Not a name” is a point proposed but not yet reviewed.

![Names: everything Libreto may ask](libreto-screens-d9-v1-2026-12-10-0122-img/17-s17-names-everything-libreto-may-ask.jpg)

## S18 · Pending, the whole list

**NEW** · replaces draft 8 S17, S18, S19

One list of everything that waits: the writer's wishes and tasks, what Libreto found, questions it needs answered, and the open points of each review. It opens in the Inspector from the count in the status bar, so the text stays in the middle; clicking a point takes the text to the passage and opens the point's card there.

**Changed from draft 8:** Replaces the Review toggle, the Review margin with its filters, Review as a list and Review all. One selector, three tabs.

![Pending, the whole list](libreto-screens-d9-v1-2026-12-10-0122-img/18-s18-pending-the-whole-list.jpg)

## S19 · A pending point, up close

**NEW** · replaces draft 8 S17–S19

Every point has the same shape whatever made it: its kind, who and when; the evidence quoted; one main action, one “no”, and at most two more. The table is the complete list of kinds for version 1, with who makes each, when it closes itself and what the writer can do.

**Changed from draft 8:** New.

![A pending point, up close](libreto-screens-d9-v1-2026-12-10-0122-img/19-s19-a-pending-point-up-close.jpg)

## S20 · Points that close themselves, and points you dismissed

**NEW** · replaces draft 8 S08, S27

The other two tabs of Pending. Done recently holds what closed in the last thirty days, by the text or by you, each with its passage and Undo. Dismissed holds every “no” the writer gave; it is kept with the book for good, and a dismissed subject does not come back under other words.

**Changed from draft 8:** New.

![Points that close themselves, and points you dismissed](libreto-screens-d9-v1-2026-12-10-0122-img/20-s20-points-that-close-themselves-and-points-you.jpg)

## S21 · The Prompter

**CHANGED** · replaces draft 8 S10, S11

The AI has a name, the Prompter, a small mark and no face. It lives in one bar at the foot of the center column, the same on Book, Notebook and Canon. Type and press Enter. The conversation rises as a sheet that can be dragged to any height, made small or folded, and there is one continuous conversation per book.

**Changed from draft 8:** One bar instead of the floating button and the search-or-ask box; the conversation is a sheet, not the side panel; New subject and Earlier replace the list of chats; the cost of each answer is shown.

![The Prompter](libreto-screens-d9-v1-2026-12-10-0122-img/21-s21-the-prompter.jpg)

## S22 · What the Prompter gets, and the three things it gives back

**NEW** · replaces draft 8 S02, S39

Two halves of one contract. On the left, what goes with a question: a short package Libreto builds, never the book. On the right, the only three things that can come back: an answer, a note, or a suggestion in the text. The table at the foot is what the Prompter never does.

**Changed from draft 8:** New.

![What the Prompter gets, and the three things it gives back](libreto-screens-d9-v1-2026-12-10-0122-img/22-s22-what-the-prompter-gets-and-the-three-things.jpg)

## S23 · A long job

**CHANGED** · replaces draft 8 S38, S39, S40

Some requests take minutes: read eight chapters for pace, draft a scene from a note. They run apart. A large one shows its estimate first; while it runs there is a sign beside the bar; when it ends it delivers to Pending, never into the text.

**Changed from draft 8:** No agent chip, scope form, quota form or “AI activity” page; a job's remarks arrive as one review.

![A long job](libreto-screens-d9-v1-2026-12-10-0122-img/23-s23-a-long-job.jpg)

## S24 · One suggestion, any size

**CHANGED** · replaces draft 8 S19, S21, S39

Whoever proposes a change to the text, and however large, it looks the same: old words struck through, new words tinted, with a small bar offering Accept and Reject. The picture shows a reader's small edit, a suggestion the writer typed inside, and a whole suggested scene.

**Changed from draft 8:** One mechanism replaces proposal cards, readers' changes and agent drafts; typing inside makes it yours (Keep / Restore original) and it is kept on leaving the scene.

![One suggestion, any size](libreto-screens-d9-v1-2026-12-10-0122-img/24-s24-one-suggestion-any-size.jpg)

## S25 · A review

**CHANGED** · replaces draft 8 S17–S21

A review is one pass by one reader: a person who sent a copy back, the Prompter after a long job, or yourself on a read-through. Its comments are hollow bubbles in the margin, its edits are suggestions, and both are pending points. Book ▸ Reviews lists them and can hide or remove each.

**Changed from draft 8:** No Review toggle, rounds or filters; reviews are objects in a list; bringing one in never changes the text.

![A review](libreto-screens-d9-v1-2026-12-10-0122-img/25-s25-a-review.jpg)

## S26 · Send a copy, open a copy

**CHANGED** · replaces draft 8 S20, S22

The book is a folder while you work. To give it to someone you send a copy: one `.libreto` file. Opening a copy of a book you already have first says whether it is the same as yours or how many passages differ, and offers to show the difference or open it apart.

**Changed from draft 8:** Tidy up is offered before sending; the copy says how it differs; no separate compare tool; a copy never replaces a book.

![Send a copy, open a copy](libreto-screens-d9-v1-2026-12-10-0122-img/26-s26-send-a-copy-open-a-copy.jpg)

## S27 · History

**CHANGED** · replaces draft 8 S29, S30

A workspace, opened from File ▸ History. Libreto keeps a full copy of every scene you change and thins them as time passes. The left column is time; the center shows what differs between the chosen moment and now.

**Changed from draft 8:** A workspace instead of a sheet; thinning stated in one sentence; named versions made by Libreto before large changes; moved paragraphs shown as moved; unchanged paragraphs fold and unfold; search in the past.

![History](libreto-screens-d9-v1-2026-12-10-0122-img/27-s27-history.jpg)

## S28 · Restore one change

**CHANGED** · replaces draft 8 S23, S30

Inside History, click one change. A small card floats beside it with the old and the new, and three choices: take the old, keep the new, or edit. Done applies what you took back and leaves everything else as it is today.

**Changed from draft 8:** Per change instead of per paragraph; “Edit” allows a mix; Done is defined; the word Revert is gone (it is Undo for the last thing, Restore for the past).

![Restore one change](libreto-screens-d9-v1-2026-12-10-0122-img/28-s28-restore-one-change.jpg)

## S29 · Story of this paragraph

**NEW** · replaces draft 8 S13, S40

Right-click a paragraph and choose Story of this paragraph. The Inspector shows how it came to be what it is: each change with its date and its author.

**Changed from draft 8:** New. It also answers which words came from the AI, without tinting the page.

![Story of this paragraph](libreto-screens-d9-v1-2026-12-10-0122-img/29-s29-story-of-this-paragraph.jpg)

## S30 · The Index, as the writer sees it

**NEW**

The Index is the heart of the app and has no screen. The writer meets it twice: once as a question (“Let Libreto read your book?”, with the cost and what leaves the computer), and from then on as a small sign in the status bar with five states.

**Changed from draft 8:** New, from the Index specification.

![The Index, as the writer sees it](libreto-screens-d9-v1-2026-12-10-0122-img/30-s30-the-index-as-the-writer-sees-it.jpg)

## S31 · Cost and the monthly limit

**NEW** · replaces draft 8 S40

Book settings ▸ AI in this book. The monthly limit, how much is used, where it went by kind of work, and four switches for what the Prompter may do by itself. Below, the two notices (at 80 % and at 100 %).

**Changed from draft 8:** Replaces “AI activity” with its sessions and “revert a session”.

![Cost and the monthly limit](libreto-screens-d9-v1-2026-12-10-0122-img/31-s31-cost-and-the-monthly-limit.jpg)

## S32 · Design & export

**CHANGED** · replaces draft 8 S31–S34

What draft 8 called the Pages view is a workspace. Here the writer decides which pages the book has, picks a look and a paper size, sees the result one, two or many pages at a time, and exports or prints.

**Changed from draft 8:** A workspace; the list of usual pages in their usual order; Many pages; Libreto points at lonely lines; one-sided or two-sided paper decides which options show; scene break look.

![Design & export](libreto-screens-d9-v1-2026-12-10-0122-img/32-s32-design-export.jpg)

## S33 · Styles

**CHANGED** · replaces draft 8 S09

Styles say what a piece of text is (a letter, a thought), not how it looks. Creating one is a small dialog, and there are two of them: for a paragraph and for a few words. The third dialog takes styles from another book.

**Changed from draft 8:** Two dialogs; Serif, Sans, Typewriter instead of “face role”; Underline; styles live only in the book. Taking styles from a `.libreto` copy is a point proposed but not yet reviewed.

![Styles](libreto-screens-d9-v1-2026-12-10-0122-img/33-s33-styles.jpg)

## S34 · Settings, and Book settings

**CHANGED** · replaces draft 8 S41, S42

Two windows that never mix. Settings is about Libreto on this computer and is in Tools. Book settings is about this book, is saved inside it, and is in the Book menu.

**Changed from draft 8:** Two windows instead of one with two scopes; no shared search; a reset per page; page color is the theme (Light, Dark, As the system).

![Settings, and Book settings](libreto-screens-d9-v1-2026-12-10-0122-img/34-s34-settings-and-book-settings.jpg)

## S35 · Tidy up

**NEW** · replaces draft 8 S33

Tools ▸ Tidy up: one dialog with the usual suspects of a manuscript (double spaces, straight quotes, hyphens for dialogue dashes), each with its count and an example, none of them needing the AI. It is also offered before Export and before Send a copy.

**Changed from draft 8:** New.

![Tidy up](libreto-screens-d9-v1-2026-12-10-0122-img/35-s35-tidy-up.jpg)

## S36 · All the menus

**CHANGED** · replaces draft 8 S47

Every menu of the menu bar and the six right-click menus. Tinted rows are new or renamed since draft 8. The Book menu is new: Pending, Reviews, Statistics, Book settings.

**Changed from draft 8:** Book menu; View lists the three places and Split; “Plain (no style)” instead of “Clear style”; “This passage is in…” instead of “Language of this passage”; “Keys” instead of “Keys here”; “Open in the other half” instead of “Open beside the text”.

![All the menus](libreto-screens-d9-v1-2026-12-10-0122-img/36-s36-all-the-menus.jpg)

## S37 · When things go wrong

**CHANGED** · replaces draft 8 S46

Nine failures and what the writer sees for each. Every message says what happened and what to do next, and only one of them cannot be closed: the book not being saved.

**Changed from draft 8:** The unsaved state is a red band, much louder than before; one recovery after a crash, never a list; the AI cases are new.

![When things go wrong](libreto-screens-d9-v1-2026-12-10-0122-img/37-s37-when-things-go-wrong.jpg)

## S38 · Empty places

**CHANGED** · replaces draft 8 S02, S49

What each place shows before it has anything: one sentence and one action.

**Changed from draft 8:** The AI door on an empty chapter says so when the AI is not set up; the Canon without AI is a plain list of names; Pending 0 keeps its place.

![Empty places](libreto-screens-d9-v1-2026-12-10-0122-img/38-s38-empty-places.jpg)

## Frequent tasks, counted

The rule: a frequent task takes two steps where possible and three at most, starting from a control that is visible. A step is one click, one key, or one menu choice; typing the content itself is not counted.

| Task | Steps | How |
|---|---|---|
| Write | 0 | The cursor is in the text |
| New chapter | 1 | “+ New chapter” in the Navigator |
| Scene break | 1 | Type `***` on its own line |
| Note on a passage | 2 | Select ▸ Note |
| Quick note | 1 | Jot |
| Look up a name while writing | 1 | Click the name: its entry opens in the Inspector |
| Read a whole entry | 2 | Canon ▸ the name |
| Ask about what is selected | 2 | Select ▸ Ask |
| Ask anything | 1 | Click the Prompter bar (then type, Enter) |
| See what is waiting | 1 | Click “Pending” in the status bar |
| Settle a pending point | 2 | Click the point ▸ its action |
| Accept or reject a suggestion | 1 | The button on its bar |
| Accept a review's small edits together | 3 | Pending ▸ the review ▸ Accept the small edits |
| See two passages side by side | 1 or 2 | “Show both” on a point; or Split ▸ choose in the other half |
| Find a word | 2 | Find ▸ type |
| Rename a character everywhere | 3 | Right-click the name ▸ Rename everywhere… ▸ Rename |
| Make a word an entry | 3 | Right-click ▸ Make this a name ▸ its kind |
| Set a scene aside | 2 | Right-click it ▸ Set aside |
| Tick a wish | 2 | Pending ▸ Done on the wish |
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
| 2. The writer's words | Book, Notebook, Canon, Pending, the Prompter, Set aside, Tidy up, Take the old / Keep the new. No “index”, “sync”, “agent”, “session”, “revert” on screen |
| 3. Undo instead of “Are you sure?” | Everywhere except Remove a review and Delete a note with a wish, which cannot be undone after the session |
| 4. The same thing looks the same | One card shape (S08, S19), one suggestion (S24), one line-with-Undo, one set of buttons |
| 5. Mistakes hard to make | A taken book name stops (S05); a copy never replaces a book (S26); a version is saved before every large change (S27, S35) |
| 6. Show the choices | Selection bar, point actions, the three choices of a restore (S28) |
| 7. Frequent near, rare in menus | Toolbar: places, Undo, Jot, Split, Find. Menus: everything else (S36) |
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
| S24 Board | Kept as the second level of Book | One row of cards per chapter; storylines are dropped from version 1. Moving a card moves the scene at once, with Undo. A card's Inspector shows the scene's summary from the Index, its notes and its pending points. A card with no text is a planned scene |
| S28 Find, Replace and Rename | Kept | Drawn with the standard controls of the app. Replace all and Rename everywhere save a version first and list anything that looks risky before applying. Search with patterns stays under “Advanced”, with its help |
| S33 Book details | Now Book settings ▸ General and Language & typography (S34) | Pen name or motto for contests, and an export that leaves the author out everywhere. Typographic rules correct what you type and what you tidy; they never rewrite text that is already right |
| S34 Export and Print | Dialogs of Design & export (S32) | Export works without opening the workspace. Paper size, double spacing and notes are separate choices. “This chapter” exports the one the cursor is in; a list lets you choose others. A preview is part of the dialog |
| S35 Bring in a Word manuscript | Kept as “Bring in a manuscript…” | Also text, Markdown and OpenDocument; PDF later. Styles are matched by name and look, and with the AI Libreto proposes the rest. Word's own style names are remembered so that exporting to Word gives them back. Comments and tracked changes arrive as a review (S25). Typos are not listed at import: Tidy up is offered after it. Names are found by the Index |
| S36 Statistics, goals and shape | A workspace | Goals off until set. The Shape tab uses the top listed names of the Canon by default and lets you change them; hovering shows the numbers; typical ranges for a novel show as gray guides |
| S43 Help, tips and tutorials | Kept | Asking the Prompter “how do I…?” answers from Help with a “Show me” button. At most one tip per session, in the status bar. Help is updated in the same change as any change to the interface |
| S44 A long book and long names | Kept | Titles are shortened in the Navigator only, never in the text. A series comes later; the files are ready for it |
| S45 Zoom, interface size and window width | Kept | Ctrl with + and − changes the text size; the size of buttons and lists is in Settings. Under 1100 px the Navigator folds by itself; the Inspector opens over the margin |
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

1. **Pending lives in the Inspector** (the text stays in the middle), not in a workspace of its own. Right?
2. **The status bar** lost the style chip, the goal ring and the page number, so nothing in it moves. Is the page number missed while writing?
3. **Jot**: Libreto decides by itself whether a quick note is a wish and says so with Undo. Or should it ask each time?
4. **The Canon cannot be edited at all**: what the book does not say yet goes in a note about the entry. Confirm.
5. **Notes from conversations** are kept by themselves by default (with the line and Undo). Or should the default be “ask me”?
6. **The Board** without storylines in version 1: one row of cards per chapter. Enough?
7. **“The book's premise is the first note of the Notebook”**, replacing the Brief. Right home?
8. Which of the **carried-over screens** do you want redrawn before the final specification?
