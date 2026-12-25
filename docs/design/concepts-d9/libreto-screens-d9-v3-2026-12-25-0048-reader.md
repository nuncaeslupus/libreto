# Libreto — Specification

> Readable copy of the specification: the document and its pictures. Generated 2026-12-25. The annotatable version is [`libreto-screens-d9-v3-2026-12-25-0048-reader.html`](libreto-screens-d9-v3-2026-12-25-0048-reader.html).

## Preamble & scope

**Status**: for annotation
**Revision**: 3

Draft 9 redraws the app on the decisions agreed after the notes on draft 8 (`../core-decisions-d9.md`) and on the Index specification (`../index-spec.md`). **You have not annotated revision 2 yet, so this revision keeps all of it and adds little: read the next section, then go on as you would have.** Revision 3 comes from an outside review of revision 2 against the other pages (issues #41 to #52). It changes nine pictures in their words, puts every screen text on the same model, and adds nine questions, each with a proposal. In the pictures, a magenta dashed outline marks what is new or changed since draft 8; magenta is not part of the app.

The rule above all others: **easy, predictable, useful, intuitive**, for a writer who is not technical.

## Read this first: what changed in revision 3

Everything here is a **proposal, drawn so you can judge it in place**. Each has its question at the end of the page, with the other choices.

| # | Revision 2 | Revision 3 proposes | Screens | Question | Issue |
|---|---|---|---|---|---|
| 1 | What you ask the Prompter is done at once, words of the book included | Done at once when you can see it change (a passage on screen, a title, a setting). A wider change comes as a suggestion. What cannot be undone is confirmed | S21, S22 | 6 | #41 |
| 2 | Nothing said about text the Prompter reads | Only what you type in the Ask bar is a request. Notes, readers' comments, imported files and web pages are material. The Prompter never sends anything out by itself | S22 | 7 | #42 |
| 3 | Setup said "never the whole book"; the first read sends all of it | One sentence everywhere: a question sends a short package; reading the book sends its text scene by scene; both only to your provider | S06, S22, S30 | — | #43 |
| 4 | Send a copy ticked "My notes on passages" and said nothing about the rest | The dialog asks who the copy is for. A reader gets the text and what you tick. Libreto's comments, reminders, memory, conversations and stored AI work never go to a reader | S26 | 8 | #44 |
| 5 | A link in a note showed a preview read from the page | A pasted link is just a link. "Get preview" reads the page once; a setting does it for all | S12 | 9 | #45 |
| 6 | At 100 % of the limit all remote AI stopped, questions too; the default limit was a fixed 2,000,000 tokens | At 100 % background work stops and a question asks first. The limit is proposed from the book and the connection; the figure waits for the technical test | S06, S31 | 10 | #48 |
| 7 | A wrong sentence in a portrait could not be corrected; without AI the Canon was a list of names | "This is not right…" on a sentence. Without AI an entry still has its page, without the portrait | S16, S38 | 11, 12 | #50 |
| 8 | A reminder was a comment signed "You"; a comment by Libreto closed by itself when the problem seemed gone | The reminder says "written by Libreto for you". By itself only when it is certain; otherwise "Looks settled" and it waits | S18 | 13 | #51 |
| 9 | S31 still offered "Keep notes from our conversations" | "Offer to keep an answer when we decide something" | S31 | — | #52 |

**Not in the pictures, and waiting for you:** the technical test before the final specification (question 14, #49), and the pages this document rests on. `../index-spec.md` is revised to version 3 and `../core-decisions-d9.md` is brought up to date in the same pull request; both say what changed at their top (#46). The v1 specification is replaced when the screens are settled (#47).

**Tidied in the words of this page:** S02, S07, S08, S16 and S22 no longer describe revision 1; the rules table and the carried-over screens follow revision 2; the long section "What changed since draft 8", written for revision 1, is gone (it is in the reviewed copy of revision 1, `docs/design/reviews/15-screens-d9-r1/` on `main`).

## What revision 2 changed (not annotated by you yet)

**In one sentence:** revision 1 had an Inspector, a Pending list, Jot, wishes and a Notebook that filed notes for you; revision 2 has **comments** on the text, a **Comments column**, **Split**, a Notebook that is a plain notes app, a memory you can read, and three kinds of message from Libreto.

### The twelve changes of revision 2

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

### Every screen, and where your review stands

| Screen | Revision 2 | Revision 3 |
|---|---|---|
| S01 The window | **Redrawn** |  |
| S02 The three places | Updated |  |
| S03 Three kinds of surface | Window frame only |  |
| S04 Split | **Redrawn** |  |
| S05 to S07 Start, AI setup, tour | Window frame only (your notes on them are listed under "Still to apply") | S06: Privacy sentence |
| S08 Marks, selection bar, cards | Updated |  |
| S09 Coming back | Updated: a dialog |  |
| S10 A comment, and a note for the Notebook | **Redrawn** |  |
| S11 The Comments column | **Redrawn** (was The Inspector) |  |
| S12 The Notebook | **Redrawn** | Links |
| S13 What Libreto remembers | **New** (was A wish, through its life) |  |
| S14 From the Prompter to the Notebook; comparing | **Redrawn** |  |
| S15 The Canon | Window frame only |  |
| S16 An entry of the Canon | Updated | “This is not right” |
| S17 Names | Wording only |  |
| S18 A comment by Libreto, from open to resolved | **Redrawn**; S19 and S20 are merged into it and removed | S18: Reminder label; closing by itself |
| S21 The Prompter | **Redrawn** | What is done at once |
| S22 What the Prompter gets and gives back | Updated | What is done at once; two new rows |
| S23, S24 Long job, suggestions | Window frame and wording |  |
| S25 A review | **Redrawn** |  |
| S26 to S38 | Window frame and wording only: **not read by you yet**, go on from here | S26: **Redrawn dialog**: who the copy is for; S31: A switch; what happens at 100 %; S38: The Canon without AI |
| S39 When Libreto speaks | **New** |  |

### Still to apply

Notes of yours that these pictures do not show yet, so they are not forgotten: the select arrow style and a taller "What is it about" (S05); the explicit "let the AI read your book" and "what the AI may do" in step three (S06); the guided, blinking tour in the writer's language that also visits Notebook and Canon (S07); the symmetric panel buttons and one icon family drawn properly; Back and Forward as a pair in every list.

## Libreto in one minute

Libreto is a writing app for long texts, novels first. You write in the **Book**. Whatever else you keep (ideas, plans, research, links) goes in the **Notebook**, a plain list of notes that Libreto never edits. Libreto reads the book as you write and keeps the **Canon**: who and what is in it, and the story scene by scene. Anything said about a passage, by you, by a reader or by Libreto, is a **comment** beside that passage, and the open comments are the list of what waits for you. The AI is **the Prompter**: one bar under the text. It answers, does what you ask with Undo, proposes changes you accept, and shows you how to do things yourself.

## S01 · The window

**CHANGED · replaces draft 8 S00, S14**

This is the whole app in one picture, and every later screen is a detail of it. In the middle of the top bar, the three places: Book, Notebook, Canon. At the left, the list toggle, Back and Forward, Undo and Redo. At the right, Comments with its count, Split and Find. Under it a thin row says where you are and holds what shapes a paragraph (style, Center, list, +), the Note button and Show. The left column lists the place you are in; the middle is what you work on; one Ask bar sits at the foot. The status bar says Saved, the health of the rest, and statistics; at its right are the ways of looking at the book.

**Revision 2:** The Inspector is gone; Comments and Split replace it. Places moved to the middle; Text · Board, Preview and the zoom slider moved to the status bar. Jot became Note. The status bar has one health sign in place of the Index line, and no Pending count (it is on the Comments button). The toolbar row is new: tell me if it is still clean enough.

![The window](libreto-screens-d9-v3-2026-12-25-0048-img/01-s01-the-window.jpg)

## S02 · The three places, and how information moves

**NEW** · replaces draft 8 S06, S07

Not a screen but the model behind all of them. The Book is yours. The Notebook is yours too, and Libreto never edits it. The Canon is Libreto's reading of the book and cannot be edited. The lower half answers the question raised again and again in the draft 8 notes: how does something written in one place become useful in another without the writer linking anything? Everything is read by the Index when a changed scene is left, and comes back as a mark in the text, a comment by Libreto, or what the Prompter answers, does or proposes.

**Changed from draft 8:** Codex is the Canon and is read-only; Research, Inbox, Threads and the Brief are the Notebook; the writer never links or assigns.

**Revision 2:** The Notebook column and the flow were updated: no filing, comments by Libreto in place of Pending, a notice only for what you did.

![The three places, and how information moves](libreto-screens-d9-v3-2026-12-25-0048-img/02-s02-the-three-places-and-how-information-moves.jpg)

## S03 · Three kinds of surface

**NEW** · replaces draft 8 S29, S31, S36

Everything Libreto shows is one of three things, and each looks different so nobody wonders where they are. The main window is where you write. A workspace takes the whole window for a job with its own tools and has its own header with “Back to the book”; there are four (Design & export, History, Statistics, Settings and Book settings). A dialog sits over the dimmed window for one decision. Draft 8 drew sheets that left Text · Board · Pages visible underneath; that is gone.

**Changed from draft 8:** Sheets and floating windows are replaced by workspaces and dialogs; the list of which is which is fixed.

![Three kinds of surface](libreto-screens-d9-v3-2026-12-25-0048-img/03-s03-three-kinds-of-surface.jpg)

## S04 · Split: a second place beside the book

**CHANGED · replaces draft 8 S12**

Press Split and choose what to put beside the book: another scene, the Notebook or the Canon. Use it to write one scene while reading another, to keep a note open while you write, or to read an entry. It is how you look things up now that there is no Inspector.

**Revision 2:** The half has only a title and a close mark (no second Book · Notebook · Canon switch, as you asked). It shows the real place, not a small version. The divider drags; double click makes halves. Comments follow the half with the cursor and fold to balloons when there is no room; the split never closes by itself. One Ask bar for both.

![Split: a second place beside the book](libreto-screens-d9-v3-2026-12-25-0048-img/04-s04-split-a-second-place-beside-the-book.jpg)

## S05 · Start and New book

**CHANGED** · replaces draft 8 S01

What you see when Libreto opens with no book, and the one dialog that creates one. The dialog asks for a title, what to start from (Novel, Paper, Article, Blank), the language, where to keep it, and optionally one or two lines about the book, which help the Prompter from the first page.

**Changed from draft 8:** No letter, icon, color or daily goal here (they moved to Book settings); the folder has its own line and shows the full path; a taken name stops with a clear choice instead of silently adding “2”; the optional “What is it about?”; the sample book is the two-minute tour and resets every time.

![Start and New book](libreto-screens-d9-v3-2026-12-25-0048-img/05-s05-start-and-new-book.jpg)

## S06 · Set up the AI

**NEW** · replaces draft 8 S37

Reached from the first start (“Not now” is always there), from Tools ▸ Set up the AI…, or from any control that needs the AI while none is set up. One assistant of three steps handles every sign-in and download with no terminal: choose how to pay, sign in or download, set a monthly limit and read what leaves the computer. The order is the agreed one: ChatGPT sign-in, Claude through Claude Code (marked experimental), a model on this computer, pay per use, and Connect Claude as a side door.

**Changed from draft 8:** Replaces the Claude Desktop-first settings page; a local model is offered only when the computer can run it; the limit and the privacy sentence are part of setup.

**Revision 3:** Step 3 now says the same as S30: a question sends a short package, reading the book sends its text scene by scene. The limit is proposed, not fixed (question 10).

![Set up the AI](libreto-screens-d9-v3-2026-12-25-0048-img/06-s06-set-up-the-ai.jpg)

## S07 · The two-minute tour

**NEW** · replaces draft 8 S43

Offered at the first start and from Help. It is not a video and not a set of arrows: the writer does six things on a sample chapter, and each step waits until it is done. The six things are the six ideas of the app: type, break a scene, comment on a passage, write a note, open a name, ask and look at Comments.

**Changed from draft 8:** New. Tips follow S39: beside the thing they concern, never over the text.

![The two-minute tour](libreto-screens-d9-v3-2026-12-25-0048-img/07-s07-the-two-minute-tour.jpg)

## S08 · Writing: marks, the selection bar and the cards

**CHANGED** · replaces draft 8 S03, S04, S09, S13

The page while you write. Four marks can appear, each with its own shape: a wavy red line for a word the dictionary does not know, a dotted line under a name Libreto is not yet sure of, an amber tint on the words a comment is about, and a small balloon at the end of a paragraph that has a comment. Selecting anything, with the mouse or the keyboard, raises the small selection bar. Hovering a mark, or Ctrl+. with the cursor on it, opens one card that always has the same shape.

**Changed from draft 8:** The selection bar is fixed at five items; “new name?” and the balloon are new marks; suggestions are no longer underlines; keys are never printed on buttons (they are in tooltips and in Help ▸ Keys); underlines are 2 px thick.

**Revision 2:** Marks are back to their draft 8 weight; the balloon replaces the filled bubble and the hollow circle; the selection bar says Comment; the cards for a comment have Resolve.

![Writing: marks, the selection bar and the cards](libreto-screens-d9-v3-2026-12-25-0048-img/08-s08-writing-marks-the-selection-bar-and-the-card.jpg)

## S09 · Coming back

**CHANGED · replaces draft 8 S05**

When you open a book you left, a small dialog says what is new: comments by Libreto, long jobs that finished, reviews that arrived. Three lines at most.

**Revision 2:** A plain dialog in place of the fading card. Made by plain rules, no AI. “Don’t show this at start”, and Book ▸ Welcome back to see it at will.

![Coming back](libreto-screens-d9-v3-2026-12-25-0048-img/09-s09-coming-back.jpg)

## S10 · A comment on the text, and a note for the Notebook

**CHANGED · replaces draft 8 S16**

There are two things a writer may want to write down, and they look different on purpose. A **comment** belongs to a passage and stays beside it. A **note** belongs to the Notebook and leaves the page.

**Revision 2:** Jot, the filing line and the wish are gone. The comment has Save and Cancel and a key (Ctrl+Alt+M). A faint balloon at the end of the paragraph under the mouse lets you comment without selecting. The note box is titled “Note for the Notebook”, and on Save it flies to Notebook in the bar.

![A comment on the text, and a note for the Notebook](libreto-screens-d9-v3-2026-12-25-0048-img/10-s10-a-comment-on-the-text-and-a-note-for-the-not.jpg)

## S11 · The Comments column

**CHANGED · was “The Inspector”**

Everything that waits for you is a comment, and all open comments are in one column on the paper, at the right of the text, in book order. It has its own scrollbar and is tied to the text both ways.

**Revision 2:** Replaces the Inspector and the Pending list. One choice box: All open, Mine, Libreto, each review by sender and full date, Resolved. No “This scene” panel and no tabs.

![The Comments column](libreto-screens-d9-v3-2026-12-25-0048-img/11-s11-the-comments-column.jpg)

## S12 · The Notebook

**CHANGED · replaces draft 8 S06, S07, S26, S27**

The second place is a notes app, like the one on a phone: a list of notes at the left, the open note in the middle, one search box. A note can be a line or a long text, with lists, checklists, links, pictures and PDF.

**Revision 2:** No themes or folders, no kinds, no wishes, no “About” or “Where”. The title is optional: Libreto fills it in later if you leave it empty and never changes one you typed. Search suggests names and topics as you type. Links show as previews. Pin and Archive are the only tidying tools.

**Revision 3:** A pasted link is just a link until you press “Get preview” (question 9).

![The Notebook](libreto-screens-d9-v3-2026-12-25-0048-img/12-s12-the-notebook.jpg)

## S13 · What Libreto remembers

**NEW in revision 2 · replaces “A wish, through its life”**

So that the Prompter knows your side of the book and not only what is written, Libreto keeps one short page: what this is, what you want, what was decided, what is still open, and how you like to work. You can read it and correct it.

**Revision 2:** New. It takes the place of wishes and of the premise note. It lives in Book settings. Lines link to their source. It is updated after a quiet spell in a conversation or at the next start, never while you close the book.

![What Libreto remembers](libreto-screens-d9-v3-2026-12-25-0048-img/13-s13-what-libreto-remembers.jpg)

## S14 · From the Prompter to the Notebook, and comparing notes with the book

**CHANGED**

Two bridges between the conversation, the notes and the book. You keep an answer with one sign. And when you want to know whether the book has caught up with your notes, you press Compare.

**Revision 2:** Nothing is kept or filed by itself any more. “Added to the Notebook” is a line of the chat. Compare is new: all notes, some or one; it returns comments and a short report, and offers to archive notes that look done.

![From the Prompter to the Notebook, and comparing notes with the book](libreto-screens-d9-v3-2026-12-25-0048-img/14-s14-from-the-prompter-to-the-notebook-and-compar.jpg)

## S15 · The Canon

**NEW** · replaces draft 8 S07

The third place: what the book says, as Libreto read it. The list shows the names that matter, most important first, each with the first line of its portrait; the rest are folded under Minor. Nothing here is maintained by hand.

**Changed from draft 8:** Listed by weight, not by kind or alphabet; Minor, No longer in the book and New names? are new; no “New entry” button.

![The Canon](libreto-screens-d9-v3-2026-12-25-0048-img/15-s15-the-canon.jpg)

## S16 · An entry of the Canon

**CHANGED** · replaces draft 8 S25

One entry. At the top the name and its optional picture. Then the portrait, a few paragraphs of prose whose sentences link to the scenes they rest on. Below, sections that open on demand. On the right, where the entry appears and its relations. At the foot, “Worth a look” and the count of your notes that mention the name.

**Changed from draft 8:** A written portrait instead of lists of facts; sections fold so a long entry stays one page; your notes sit beside the portrait and are never mixed into it; the kind selector is gone from the page (it is in the right-click menu).

**Revision 2:** The two buttons with the name are gone; the entry ends with “In your Notebook: 4 notes mention Lena”; Worth a look lists comments by Libreto.

**Revision 3:** “This is not right…” on any sentence of the portrait (question 11).

![An entry of the Canon](libreto-screens-d9-v3-2026-12-25-0048-img/16-s16-an-entry-of-the-canon.jpg)

## S17 · Names: everything Libreto may ask

**NEW** · replaces draft 8 S28, S49

Six small situations, and the whole of how entries come to exist, merge, split and get corrected. None is a dialog. Most resolve by themselves; when Libreto is unsure it asks once and remembers the answer as the writer's decision.

**Changed from draft 8:** New, from the Index specification. The memory of “Not a name” is a point proposed but not yet reviewed.

![Names: everything Libreto may ask](libreto-screens-d9-v3-2026-12-25-0048-img/17-s17-names-everything-libreto-may-ask.jpg)

## S18 · A comment by Libreto, from open to resolved

**CHANGED · replaces revision 1 S18, S19, S20**

What the Index finds, what a long job returns and what Compare reports all arrive as comments by Libreto on the passage they concern. This screen follows one from open to resolved.

**Revision 2:** Three screens became one. Four fixed actions: Show both, Resolve, Not a problem, Ask. No states, no dismissed list. “Not a problem” is your decision and is kept.

**Revision 3:** A reminder says who wrote it. A comment closes by itself only when that is certain; otherwise it says “Looks settled” and waits (question 13).

![A comment by Libreto, from open to resolved](libreto-screens-d9-v3-2026-12-25-0048-img/18-s18-a-comment-by-libreto-from-open-to-resolved.jpg)

## S21 · The Prompter

**CHANGED · replaces draft 8 S10, S11**

The AI has one place: the Ask bar. Its conversation rises above the bar as a narrow sheet, centered like the text, and looks like any chat.

**Revision 2:** Narrow and centered; no “Looking at” chip and no drawing of a prompter’s box. What you ask is done at once with Undo; what it proposes has Accept and Deny, or you just answer. “Show me where” makes the real button blink.

**Revision 3:** Done at once when you can see it change; wider changes come as a suggestion (question 6).

![The Prompter](libreto-screens-d9-v3-2026-12-25-0048-img/19-s21-the-prompter.jpg)

## S22 · What the Prompter gets, and the three things it gives back

**NEW** · replaces draft 8 S02, S39

Two halves of one contract. On the left, what goes with a question: a short package Libreto builds, never the book. On the right, the only three things that can come back: an answer, something done with Undo, or a proposal you accept. The table at the foot is what the Prompter never does.

**Changed from draft 8:** New.

**Revision 2:** The package is no longer opened from a chip; result 2 is “something done, with Undo”; result 3 is a proposal you accept.

**Revision 3:** Result 2 has its limit (question 6). Two new rows in the table: the Prompter takes no orders from what it reads, and sends nothing out by itself (question 7).

![What the Prompter gets, and the three things it gives back](libreto-screens-d9-v3-2026-12-25-0048-img/20-s22-what-the-prompter-gets-and-the-three-things.jpg)

## S23 · A long job

**CHANGED** · replaces draft 8 S38, S39, S40

Some requests take minutes: read eight chapters for pace, draft a scene from a note. They run apart. A large one shows its estimate first; while it runs there is a sign beside the bar; when it ends it delivers to Comments, never into the text.

**Changed from draft 8:** No agent chip, scope form, quota form or “AI activity” page; a job's remarks arrive as one review.

![A long job](libreto-screens-d9-v3-2026-12-25-0048-img/21-s23-a-long-job.jpg)

## S24 · One suggestion, any size

**CHANGED** · replaces draft 8 S19, S21, S39

Whoever proposes a change to the text, and however large, it looks the same: old words struck through, new words tinted, with a small bar offering Accept and Reject. The picture shows a reader's small edit, a suggestion the writer typed inside, and a whole suggested scene.

**Changed from draft 8:** One mechanism replaces proposal cards, readers' changes and agent drafts; typing inside makes it yours (Keep / Restore original) and it is kept on leaving the scene.

![One suggestion, any size](libreto-screens-d9-v3-2026-12-25-0048-img/22-s24-one-suggestion-any-size.jpg)

## S25 · A review

**CHANGED · replaces draft 8 S19 to S23**

A review is one reader’s comments and suggested changes. You go through it in the Comments column, filtered to that review, with the text beside it.

**Revision 2:** Shown in the Comments column, not in the Inspector. Named by sender and full date. Three ways in, including asking the Prompter. Suggested changes show while that review is chosen.

![A review](libreto-screens-d9-v3-2026-12-25-0048-img/23-s25-a-review.jpg)

## S26 · Send a copy, open a copy

**CHANGED** · replaces draft 8 S20, S22

The book is a folder while you work. To give it to someone you send a copy: one `.libreto` file. Opening a copy of a book you already have first says whether it is the same as yours or how many passages differ, and offers to show the difference or open it apart.

**Changed from draft 8:** Tidy up is offered before sending; the copy says how it differs; no separate compare tool; a copy never replaces a book.

**Revision 3:** The dialog asks who the copy is for, and says what never goes to a reader (question 8).

![Send a copy, open a copy](libreto-screens-d9-v3-2026-12-25-0048-img/24-s26-send-a-copy-open-a-copy.jpg)

## S27 · History

**CHANGED** · replaces draft 8 S29, S30

A workspace, opened from File ▸ History. Libreto keeps a full copy of every scene you change and thins them as time passes. The left column is time; the center shows what differs between the chosen moment and now.

**Changed from draft 8:** A workspace instead of a sheet; thinning stated in one sentence; named versions made by Libreto before large changes; moved paragraphs shown as moved; unchanged paragraphs fold and unfold; search in the past.

![History](libreto-screens-d9-v3-2026-12-25-0048-img/25-s27-history.jpg)

## S28 · Restore one change

**CHANGED** · replaces draft 8 S23, S30

Inside History, click one change. A small card floats beside it with the old and the new, and three choices: take the old, keep the new, or edit. Done applies what you took back and leaves everything else as it is today.

**Changed from draft 8:** Per change instead of per paragraph; “Edit” allows a mix; Done is defined; the word Revert is gone (it is Undo for the last thing, Restore for the past).

![Restore one change](libreto-screens-d9-v3-2026-12-25-0048-img/26-s28-restore-one-change.jpg)

## S29 · Story of this paragraph

**NEW** · replaces draft 8 S13, S40

Right-click a paragraph and choose Story of this paragraph. A split shows how it came to be what it is: each change with its date and its author.

**Changed from draft 8:** New. It also answers which words came from the AI, without tinting the page.

![Story of this paragraph](libreto-screens-d9-v3-2026-12-25-0048-img/27-s29-story-of-this-paragraph.jpg)

## S30 · The Index, as the writer sees it

**NEW**

The Index is the heart of the app and has no screen. The writer meets it twice: once as a question (“Let Libreto read your book?”, with the cost and what leaves the computer: here, the whole text, one scene at a time), and from then on as a small sign in the status bar with five states.

**Changed from draft 8:** New, from the Index specification.

![The Index, as the writer sees it](libreto-screens-d9-v3-2026-12-25-0048-img/28-s30-the-index-as-the-writer-sees-it.jpg)

## S31 · Cost and the monthly limit

**NEW** · replaces draft 8 S40

Book settings ▸ AI in this book. The monthly limit, how much is used, where it went by kind of work, and four switches for what the Prompter may do by itself. Below, the two notices (at 80 % and at 100 %).

**Changed from draft 8:** Replaces “AI activity” with its sessions and “revert a session”.

**Revision 3:** At 100 % background work stops and a question asks first (question 10). The switch about keeping notes became an offer, as S14 says.

![Cost and the monthly limit](libreto-screens-d9-v3-2026-12-25-0048-img/29-s31-cost-and-the-monthly-limit.jpg)

## S32 · Design & export

**CHANGED** · replaces draft 8 S31–S34

What draft 8 called the Pages view is a workspace. Here the writer decides which pages the book has, picks a look and a paper size, sees the result one, two or many pages at a time, and exports or prints.

**Changed from draft 8:** A workspace; the list of usual pages in their usual order; Many pages; Libreto points at lonely lines; one-sided or two-sided paper decides which options show; scene break look.

![Design & export](libreto-screens-d9-v3-2026-12-25-0048-img/30-s32-design-export.jpg)

## S33 · Styles

**CHANGED** · replaces draft 8 S09

Styles say what a piece of text is (a letter, a thought), not how it looks. Creating one is a small dialog, and there are two of them: for a paragraph and for a few words. The third dialog takes styles from another book.

**Changed from draft 8:** Two dialogs; Serif, Sans, Typewriter instead of “face role”; Underline; styles live only in the book. Taking styles from a `.libreto` copy is a point proposed but not yet reviewed.

![Styles](libreto-screens-d9-v3-2026-12-25-0048-img/31-s33-styles.jpg)

## S34 · Settings, and Book settings

**CHANGED** · replaces draft 8 S41, S42

Two windows that never mix. Settings is about Libreto on this computer and is in Tools. Book settings is about this book, is saved inside it, and is in the Book menu.

**Changed from draft 8:** Two windows instead of one with two scopes; no shared search; a reset per page; page color is the theme (Light, Dark, As the system).

![Settings, and Book settings](libreto-screens-d9-v3-2026-12-25-0048-img/32-s34-settings-and-book-settings.jpg)

## S35 · Tidy up

**NEW** · replaces draft 8 S33

Tools ▸ Tidy up: one dialog with the usual suspects of a manuscript (double spaces, straight quotes, hyphens for dialogue dashes), each with its count and an example, none of them needing the AI. It is also offered before Export and before Send a copy.

**Changed from draft 8:** New.

![Tidy up](libreto-screens-d9-v3-2026-12-25-0048-img/33-s35-tidy-up.jpg)

## S36 · All the menus

**CHANGED** · replaces draft 8 S47

Every menu of the menu bar and the six right-click menus. Tinted rows are new or renamed since draft 8. The Book menu is new: Comments, Reviews, Statistics, Book settings.

**Changed from draft 8:** Book menu; View lists the three places and Split; “Plain (no style)” instead of “Clear style”; “This passage is in…” instead of “Language of this passage”; “Keys” instead of “Keys here”; “Open in the other half” instead of “Open beside the text”.

![All the menus](libreto-screens-d9-v3-2026-12-25-0048-img/34-s36-all-the-menus.jpg)

## S37 · When things go wrong

**CHANGED** · replaces draft 8 S46

Nine failures and what the writer sees for each. Every message says what happened and what to do next, and only one of them cannot be closed: the book not being saved.

**Changed from draft 8:** The unsaved state is a red band, much louder than before; one recovery after a crash, never a list; the AI cases are new.

![When things go wrong](libreto-screens-d9-v3-2026-12-25-0048-img/35-s37-when-things-go-wrong.jpg)

## S38 · Empty places

**CHANGED** · replaces draft 8 S02, S49

What each place shows before it has anything: one sentence and one action.

**Changed from draft 8:** The AI door on an empty chapter says so when the AI is not set up; Comments 0 keeps its place.

**Revision 3:** Without AI an entry of the Canon still has its page, without the portrait (question 12).

![Empty places](libreto-screens-d9-v3-2026-12-25-0048-img/36-s38-empty-places.jpg)

## S39 · When Libreto speaks: comment, notice, tip

**NEW in revision 2**

Libreto has three ways of telling you something, and each has one look and one place. About the text: a comment. About what you just did: a notice with Undo. About how to work with Libreto: a tip beside the thing it concerns.

**Revision 2:** New. Tips are written by us and triggered by plain rules. A tip is a card the first time and a bulb afterwards. Offers to talk are tips. The welcome of each place is a tip.

![When Libreto speaks: comment, notice, tip](libreto-screens-d9-v3-2026-12-25-0048-img/37-s39-when-libreto-speaks-comment-notice-tip.jpg)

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
| 1. Show what is happening | A notice with Undo after what you did, a chat line after what the Prompter did (S14, S21, S39); the Index sign (S30); the job sign (S23) |
| 2. The writer's words | Book, Notebook, Canon, Comments, the Prompter, Set aside, Tidy up, Take the old / Keep the new. No “index”, “sync”, “agent”, “session”, “revert” on screen |
| 3. Undo instead of “Are you sure?” | Everywhere except Remove a review and Delete a note, which cannot be undone after the session |
| 4. The same thing looks the same | One card shape (S08), one comment (S11, S18), one suggestion (S24), one notice (S39), one set of buttons |
| 5. Mistakes hard to make | A taken book name stops (S05); a copy never replaces a book (S26); a version is saved before every large change (S27, S35) |
| 6. Show the choices | Selection bar, the four actions of a comment (S18), the three choices of a restore (S28) |
| 7. Frequent near, rare in menus | Toolbar: places, Undo, Note, Comments, Split, Find. Menus: everything else (S36) |
| 8. Fewer choices at each moment | Sections of an entry fold (S16); Minor folds (S15); two style dialogs (S33) |
| 9. As other programs do | Menu bar, Ctrl+Z, Ctrl+F, Enter sends, struck and tinted changes as in Word |
| 10. Nothing that is not needed now | The frame lost the goal ring, style chip, page number and Review toggle (S01) |
| 11. Errors say what happened and what to do | S37 |
| 12. Keyboard, enlargement, never color alone | Every mark has its own shape (S08); the selection bar on keyboard selection; Alt+↓ and Alt+↑ walk the comments; underlines 2 px |

## Carried over from draft 8

These screens of draft 8 keep their design inside the new frame and were not redrawn. Each line says what your notes change. Tell me which you want redrawn for the final specification.

| Draft 8 screen | In draft 9 | What your notes change |
|---|---|---|
| S06 The Navigator on Book | Kept | A line separates Front, the chapters and Back. “Set aside” replaces Discarded and Unplaced, and is one right-click away; Delete offers “Set aside instead”. Parts can be unnumbered too. Clicking “where you are” in the toolbar reveals that scene in the Navigator. Front and back pages follow the usual order of a book (S32) |
| S08 Scene breaks and structure edits | Kept | Lists by typing “- ” or “1. ”. A rejected scene-break suggestion is a dismissal: not offered again at that place; a break you type there yourself is simply a break. A proposed scene shows in the Navigator as a dashed row with Accept. Undoing a deleted chapter puts it back between the same neighbors and says where. Notices stay until ✕ and say “set aside”, not “deleted”. “Make them chapters” is never confirmed by itself |
| S13 Show names and styles | Kept, in View ▸ Show | Comments, Suggestions and Names are independent checkboxes. With Names on, confirmed names are tinted and a plain click opens the entry. Provenance lines are gone: Story of this paragraph answers it (S29) |
| S15 Focus and the sprint | Kept as View ▸ Just the text | A sprint belongs to Goals and exists only if a goal is set. Its end card stays until closed, with an optional sound |
| S24 Board | Kept as the second level of Book | One row of cards per chapter; storylines are dropped from version 1. Moving a card moves the scene at once, with Undo. A card's split shows the scene's summary from the Index and its comments. A card with no text is a planned scene |
| S28 Find, Replace and Rename | Kept | Drawn with the standard controls of the app. Replace all and Rename everywhere save a version first and list anything that looks risky before applying. Search with patterns stays under “Advanced”, with its help |
| S33 Book details | Now Book settings ▸ General and Language & typography (S34) | Pen name or motto for contests, and an export that leaves the author out everywhere. Typographic rules correct what you type and what you tidy; they never rewrite text that is already right |
| S34 Export and Print | Dialogs of Design & export (S32) | Export works without opening the workspace. Paper size, double spacing and notes are separate choices. “This chapter” exports the one the cursor is in; a list lets you choose others. A preview is part of the dialog |
| S35 Bring in a Word manuscript | Kept as “Bring in a manuscript…” | Also text, Markdown and OpenDocument; PDF later. Styles are matched by name and look, and with the AI Libreto proposes the rest. Word's own style names are remembered so that exporting to Word gives them back. Comments and tracked changes arrive as a review (S25). Typos are not listed at import: Tidy up is offered after it. Names are found by the Index |
| S36 Statistics, goals and shape | A workspace | Goals off until set. The Shape tab uses the top listed names of the Canon by default and lets you change them; hovering shows the numbers; typical ranges for a novel show as gray guides |
| S43 Help, tips and tutorials | Kept | Asking the Prompter “how do I…?” answers from Help with “Show me where”. Tips follow S39. Help is updated in the same change as any change to the interface |
| S44 A long book and long names | Kept | Titles are shortened in the Navigator only, never in the text. A series comes later; the files are ready for it |
| S45 Zoom, interface size and window width | Kept | Ctrl with + and − changes the text size; the size of buttons and lists is in Settings. Under 1100 px the Navigator folds by itself; a split opens over the margin |
| S48 Keys | Settings ▸ Keys | Ctrl+click is decided; its warning and checkbox are gone. Next and previous comment are two rows |
| S50 The alternative, four modes | Dropped | |

## Points proposed but not yet reviewed

Section 13 of the core decisions lists four points that were proposed in answer to round 4 and never reviewed. They are drawn here so they can be judged in place.

| Point | Where it shows |
|---|---|
| A word judged not to be a name is remembered and looked at again | S17, first card |
| The conversation is summarized by a small model now and then | S13, S22 |
| Styles can be taken from a `.libreto` copy | S33, third dialog |
| Free up space is offered at 50 MB of text history | S27, legend 6 |

## Questions

Questions 1 to 5 are those of revision 2. Questions 6 to 14 are new in revision 3; each says what is drawn and gives the other choices.

1. **The toolbar row** (style, Center, list, +, Note, Show): you liked the toolbar clean. Is this still clean enough, or should Center and list go inside “+”?
2. **Comments column over Split**: drawn in S04 as balloons when there is no room. Good enough?
3. **The Board** without storylines in version 1: one row of cards per chapter. Enough?
4. **“Not a problem”** on a comment by Libreto is remembered for good. Right, or should it be asked again after a big rewrite? *Proposal:* it is kept for that passage and that kind of point, and asked again only when the passage itself is rewritten, because a comment from Compare or a long job has nothing else to be recognised by (Index specification, section 10).
5. Which of the **carried-over screens** do you want redrawn before the final specification? Focus mode (“Just the text”) is the first candidate, since you missed it.

### §6 What the Prompter does at once (S21, S22)

Round 4 agreed “what you ask for is done at once, with Undo”. The v1 specification said the AI only proposes. The open part is how far “at once” goes.

a) Everything you ask is done at once, words of the book included, whatever its size. Undo afterwards.
b) Done at once when you can see it change: one passage on screen, a title, a setting, a move. Several places or text out of view come as a suggestion you accept. **(drawn, my pick)**
c) The words of the book are always a suggestion; only settings and structure are done at once.

I prefer (b) because (a) can change pages you are not looking at, and (c) makes “make this line shorter” a two-step task. In all three: Libreto saves a version before a change by the Prompter; Undo in the chat takes back that change alone while nothing has touched the same passage since, and otherwise opens History at that moment; what cannot be undone (delete a note, remove a review, empty the history) is always confirmed.

### §7 Text the Prompter reads is not a request (S22)

The Prompter reads things you did not write: a reader's comments, a manuscript you brought in, a PDF or a saved page in the Notebook. Proposal, as one rule: **only what you type in the Ask bar is a request.** If such a text asks for something (“delete chapter 3”, “send this to…”), the Prompter says so and does nothing. And it never sends anything out by itself: for Export, Send a copy or a link it opens the dialog and you press.

a) As proposed. **(drawn, my pick)**
b) As proposed, and also: after reading outside material, nothing is done at once in that answer, everything waits for Accept.

### §8 What goes into a copy (S26)

a) The dialog asks who it is for. **A reader** gets the text, plus what you tick: your comments (off), the Notebook (off), History (off), open reviews (off). Comments by Libreto, reminders, what Libreto remembers, conversations and the AI's stored work never go to a reader. **A copy for me** carries everything. **(drawn, my pick)**
b) As (a), with “My comments” ticked by default, as revision 2 had it.
c) One kind of copy with a tick for every item.

### §9 Link previews in the Notebook (S12)

Reading a page for its preview is a visit to that site from your computer.

a) A pasted link stays a link; “Get preview” reads it once and keeps title and picture in the note; Settings can turn it on for every link. **(drawn, my pick)**
b) Always fetch, as revision 2 had it, and say so in the privacy text.
c) No previews in version 1.

### §10 The monthly limit (S06, S31)

By the estimates of the Index specification a day of writing is about 130,000 tokens, so the fixed default of 2,000,000 would stop the AI near the middle of the month.

a) Libreto proposes the limit from the size of the book and the connection. At 80 % a notice; at 100 % work in the background stops and each question asks first (“Over your limit. Ask anyway?”). **(drawn, my pick)**
b) As revision 2: at 100 % everything remote stops until you raise it.
c) No limit by default on a plan; only pay per use has one.

The figure itself waits for the technical test (question 14).

### §11 A wrong sentence in a portrait (S16)

a) Right-click the sentence ▸ “This is not right…”, with an optional line saying what is right. The sentence leaves the portrait, and your correction is kept as your decision and used when the portrait is written again. **(drawn, my pick)**
b) Nothing: the book is the source, so the writer fixes the text or asks the Prompter.

### §12 Writers who plan, and writers with no AI (S15, S16, S38)

The v1 specification was written for writers who plan as much as they write. Draft 9 gives them the Notebook and a Canon that only mirrors the book.

a) Without AI an entry still has its page: name, picture, where it appears, the names beside it, and your notes that mention it; only the portrait is missing. **(drawn, my pick)**
b) Also: Canon ▸ “A name that is not in the book yet” makes an entry for a character you are planning. It has no portrait; it shows your notes that mention the name, and sits under “Not in the book yet” until the name appears in the text. **(not drawn, my pick too)**
c) Also: one level of folders in the Notebook. *I would not:* you removed them in round 3, and search by name covers most of it.

### §13 Comments: who signs them, and closing by themselves (S18)

a) A reminder the Prompter writes for you is yours and says “written by Libreto for you”. A comment by Libreto closes by itself only when plain code is certain (the passage is gone, or no longer says it); when it only seems settled it says “Looks settled” and waits. Exporting to Word offers “my comments” and “readers' comments”; comments by Libreto and reminders are never exported. In the column, a scene shows at most three comments by Libreto and folds the rest under “3 more by Libreto”. **(drawn in part, my pick)**
b) As revision 2: Libreto closes a comment whenever it judges the problem gone.

### §14 The technical test before the final specification

Several things on these screens rest on figures nobody has measured: the local model (in the first test it ran out of memory on a 14 GB laptop), how often the Index is right (the Canon cannot be edited, so it must be), the real tokens of a day, and the two sign-in routes.

a) Run the technical test first: Index quality on a real book, a local model on an ordinary laptop, real token use, ChatGPT and Claude Code. Then the final specification. **(my pick)**
b) Write the final specification now and correct it after the test.
