# Libreto — Specification

> Reviewed copy of the specification: the document as reviewed, with 33 notes under the sections they are about. Generated 2026-12-11. The annotatable version is [`libreto-notes-rethink-d9-r4-v1-2026-12-11-1740-reviewed.html`](libreto-notes-rethink-d9-r4-v1-2026-12-11-1740-reviewed.html).

## Preamble & scope

**Status**: reviewed
**Revision**: 1

This page answers the 26 notes on round 3 and closes the rethink. Part A answers the
notes. Part B is the whole agreement of the four rounds in one place: it is the brief
for revision 2 of the draft 9 screens. Part C has six last questions. Part D lists the
work this rethink leaves for later. If Part B reads right, the next thing you get is
the redrawn screens.

## Part A. Answers to the round 3 notes

- **A title written by a cheap model.** Yes, and it removes the title field. A note is
  just text. In the list it shows its first words at once; the same cheap pass that
  writes the one-line summary also writes a title, at idle, at no extra call. The
  title is a label on the note, not text inside it, and the writer can rename it.
  Without an AI connected, the first words stay.
- **Libreto's calls in the writer's Claude.** They are not chats in the Claude app.
  The route we tested runs Claude Code on the writer's computer, which can keep
  session files there; Libreto will ask it not to keep them. To confirm in the
  technical test on a clean machine.
- **Preview and page numbers.** A chapter starts on a new page, so laying it out does
  not need the pages before. Its page numbers do: Libreto keeps the page count of each
  chapter from the last whole-book build and marks numbers as approximate until the
  next one.
- **The name "Beside".** Dropped. It is **Split**, the word we already had.
- **Is it the real Notebook and the real Canon?** Yes, the same places, not small
  versions. When a half is narrow, its list folds behind a button, as the main one
  does. The divider can be dragged; a double click makes two halves; the width is
  remembered for each place.
- **The balloon** sits at the end of its paragraph, not at the edge of the window.
- **"The end of a conversation".** Defined by plain rules. Libreto updates its summary
  and its memory when the conversation has been quiet for ten minutes, when you press
  New subject, and when you close the book. "Remember this" writes at once.
- **Where the memory is.** Book settings ▸ What Libreto remembers. Asking "what do you
  remember?" answers with a link to it. No sign in each conversation. Each line links
  to where it came from (a note, a conversation, a scene); if the source changes or
  disappears, the line is marked to be checked at the next update.
- **Old notes.** You are right: a note nobody opens is probably dead, not waiting. The
  "notes not opened" signal is dropped. Instead the Notebook shows one quiet line,
  "23 notes look old · Review", from plain signals (age, never opened, names no longer
  in the book). Review lists them with Archive. Nothing is archived by itself.
- **Can a tip come back?** See B6: once as a card, later only as a bulb.
- **After "Do it".** A notice: "Setting changed · Undo · Show me where". Notices
  leave by themselves and also have an ✕.
- **Are tutorial offers tips?** Yes. The welcome of each place is a tip beside that
  place, and "No tips at all" covers them.
- **Labels.** No row of chips. Only the search box, which suggests as you type, as
  Gmail does with people: choose "Lena" and it becomes a chip with an ✕; press Enter
  without choosing and it is a plain text search. The Lena chip means "notes that
  mention Lena under any of her names", computed live, so it cannot go out of date.
  Topics come from the summary pass.
- **Bold and italics in "+"?** No. See B7 for the rule.
- **Multi-level lists.** You are right that a list is not a style. A list is a
  structure (Tab moves an item in, Shift+Tab out); the style only decides how it looks.
- **First-line indent.** Agreed, and I correct round 3: the writing screen has its own
  comfortable look and does not imitate the printed page. Indent or space between
  paragraphs is decided in the book design and seen in Preview.
- **"Just the text"** is the focus mode. It is the last line of the **Show** button,
  with F11.

> [!NOTE]
> **Review note** on _“Can a tip come back? See B6: once as a card, later only as a bulb.”_
>
> Ok.

> [!NOTE]
> **Review note** on _“Where the memory is. Book settings ▸ What Libreto remembers. Asking "what do you rememb…”_
>
> Ok.

> [!NOTE]
> **Review note** on _“Multi-level lists. You are right that a list is not a style. A list is a structure (Tab…”_
>
> Ok, let's think about how to implement it and other usual things that can be required. For example, adding a figure footer when adding an image or similar typographical things that could be wrong with our minimalistic UI.

> [!NOTE]
> **Review note** on _“Preview and page numbers. A chapter starts on a new page, so laying it out does not nee…”_
>
> Ok.

> [!NOTE]
> **Review note** on _“Labels. No row of chips. Only the search box, which suggests as you type, as Gmail does…”_
>
> Ok, but other words must be allowed too. I was thinking about only one search box.

> [!NOTE]
> **Review note** on _“"The end of a conversation". Defined by plain rules. Libreto updates its summary and it…”_
>
> But when you close the book, you want to exit, not waiting for background tasks... Unless they are really quick. Otherwise, at the start of the next session.

> [!NOTE]
> **Review note** on _“"Just the text" is the focus mode. It is the last line of the Show button, with F11.”_
>
> I liked it more visible, but let's keep it there for now. What happened with keyboard shortcuts list? Maybe it should go inside Show button.

> [!NOTE]
> **Review note** on _“After "Do it". A notice: "Setting changed · Undo · Show me where". Notices leave by the…”_
>
> Ok.

> [!NOTE]
> **Review note** on _“The balloon sits at the end of its paragraph, not at the edge of the window.”_
>
> Ok.

> [!NOTE]
> **Review note** on _“Are tutorial offers tips? Yes. The welcome of each place is a tip beside that place, an…”_
>
> Ok, so we can show easy things and also bigger tutorials.

> [!NOTE]
> **Review note** on _“Libreto's calls in the writer's Claude. They are not chats in the Claude app. The route…”_
>
> Well, maybe the user wants to keep them. But I don't want to fill their Calude with short chats, so let's check if they can be archived or similar. Same for other providers.

> [!NOTE]
> **Review note** on _“The name "Beside". Dropped. It is Split, the word we already had.”_
>
> Ok, but does it have the Text · Canon · Notebook buttons? Can we improve that? Does really the user want to switch between them?

> [!NOTE]
> **Review note** on _“Is it the real Notebook and the real Canon? Yes, the same places, not small versions. W…”_
>
> Ok, let's see how it works.

> [!NOTE]
> **Review note** on _“Old notes. You are right: a note nobody opens is probably dead, not waiting. The "notes…”_
>
> Ok, but maybe the user don't want to be re-reading old notes or cleaning the Notebook.

> [!NOTE]
> **Review note** on _“A title written by a cheap model. Yes, and it removes the title field. A note is just t…”_
>
> Ok.

## Part B. The agreement, in one place

### B1. The window

- Top bar: **Book · Notebook · Canon** in the middle. At the right, **Comments n** and
  **Split**. No Inspector.
- Status bar: Saved in words, one health sign, statistics, goal when set; at the
  right Text · Board, Preview, the zoom slider.
- The Ask bar is short and centered under the text, and looks like any chat.
- Nothing opens, closes or changes by itself. **Show** chooses what is visible on the
  page and ends with Just the text.

> [!NOTE]
> **Review note** on _“Nothing opens, closes or changes by itself. Show chooses what is visible on the page an…”_
>
> Ok.

> [!NOTE]
> **Review note** on _“The Ask bar is short and centered under the text, and looks like any chat.”_
>
> Two Ask bars when screen is split? I don't think so, so it must be out of the text part.

### B2. Comments

- One thing lives on the text: the comment. Author: you, a reader, or Libreto, which
  is clearly labelled.
- The **Comments column** sits on the paper with its own scrollbar, tied to the
  paragraphs both ways. It is the list of what is pending. Filter: All, Mine, a
  reader's review ("Marta · March"), Libreto.
- Closed, each commented paragraph shows a small balloon at its end.
- A review is a reader's comments and suggested changes, nothing else.

> [!NOTE]
> **Review note** on _“Closed, each commented paragraph shows a small balloon at its end.”_
>
> Ok. And, as we thought in previous specs, if more than one in the same line, a number. How are they added, does the balloon appears next to each paragraph when hovering? Is there a key for that?

> [!NOTE]
> **Review note** on _“A review is a reader's comments and suggested changes, nothing else.”_
>
> With suggested changes do you mean text with both versions, right? How do they show and how to make them appear or disappear? It looks like a versions comparison.

> [!NOTE]
> **Review note** on _“The Comments column sits on the paper with its own scrollbar, tied to the paragraphs bo…”_
>
> I'm afraid how much filters can appear here. We need a very clear way, a select box or similar. And how to call it "Marta · March" without an AI? We need a way to identify them (by full date and a number, in case there are two from the same date).

### B3. Split

- Split shows a second place beside the book, with the same Book · Notebook · Canon
  switch. Clicking a name with no split shows a small card with "Open in a split" and
  "Open in the Canon".

> [!NOTE]
> **Review note** on _“Split shows a second place beside the book, with the same Book · Notebook · Canon switc…”_
>
> I don't like the Book · Notebook · Canon repeated but at a different height (main one is in the bar), so we may choose to delete them (just a title "Canon" when a canon element is shown, but not a way to change between them) or try to put them at the same height.

### B4. The Notebook

- A notes app: list, search with suggestions, pin, archive. No folders, no kinds, no
  title field.
- A note holds text, lists, checklists, links (shown as a preview with picture),
  pictures and PDF (with a viewer inside).
- From the book: a small box "Note for the Notebook", Save and Cancel, and it flies
  to the Notebook button.
- From the Prompter: a Keep sign on each answer.
- Libreto never edits a note. It records where each paragraph came from and does not
  show it.

> [!NOTE]
> **Review note** on _“From the book: a small box "Note for the Notebook", Save and Cancel, and it flies to th…”_
>
> Ok.

> [!NOTE]
> **Review note** on _“A note holds text, lists, checklists, links (shown as a preview with picture), pictures…”_
>
> Ok.

> [!NOTE]
> **Review note** on _“From the Prompter: a Keep sign on each answer.”_
>
> Do you mean like chatbots have a copy or a thumbs up buttons? Nobody will probably click on them. We can improve that later, let's do it that way for the moment. But the Prompter will keep memory updated though, which could include links to chat conversations.

> [!NOTE]
> **Review note** on _“A notes app: list, search with suggestions, pin, archive. No folders, no kinds, no titl…”_
>
> Title field is there, but automatically filled and editable. Actually, in the Notebook, we can add the title field, only when writing notes in the book we can skip it. Or not, I don't know. Maybe you're right, but a user may want to add a title and be bothered if the app adds it by itself.

### B5. Canon, Notebook and what Libreto does with them

- The Canon mirrors the Index, is never edited, and gains **Story** (one line per
  scene). Names link it to the notes: "4 notes mention Lena".
- Libreto uses notes in three ways: search and names, free; summaries in the
  Prompter's package; and **Compare my notes with the book** (all, some or one), which
  returns comments and a short report. No constant watch.
- **What Libreto remembers**: what this is, what you want, decisions, open threads,
  how you like to work. Visible and correctable. Wishes and the premise live here.

> [!NOTE]
> **Review note** on _“Libreto uses notes in three ways: search and names, free; summaries in the Prompter's p…”_
>
> I understand it is like a hidden Prompter call with some context.

### B6. Messages from Libreto

- **Comment**: about the text. **Notice**: about what you just did, with Undo, leaves
  by itself. **Tip**: about how to work with Libreto, beside the thing it concerns.
- A tip shows as a **card** the first time. If the same thing happens again it shows
  only a **bulb** at the spot, which leaves by itself and opens the card when clicked.
  "Not again" removes both. A tip can act: Do it, Show me where.
- **Offers to talk** are tips at a reminder, an open thread, or a paragraph rewritten
  many times. "Don't bother me with these offers" is on the tip and in Settings.
- Tips are written by us and triggered by plain rules, each with its own way of being
  detected. The list is finite and gets its own page (Part D).

### B7. The Prompter and the toolbar

- What you ask for is done at once with Done · Undo. What the Prompter proposes
  waits for Accept / Deny or a typed "yes". Very destructive things are confirmed.
- It can do everything a button does, and teach it with the same blinking as the tour.
- Where things go, by one rule: marks on **words** (bold, italics, comment) are in the
  selection bar; what shapes a **paragraph** (style, Center, list) is in the toolbar;
  **"+"** inserts things that are not words (scene break, picture, link, checklist).
- Center and lists are buttons because writers look for them; underneath they are a
  built-in style or a structure, so export stays clean.
- Two Enters start a scene. A second space in a row is never typed.

> [!NOTE]
> **Review note** on _“Where things go, by one rule: marks on words (bold, italics, comment) are in the select…”_
>
> So style, center and list in the toolbar? I liked the toolbar clean. Let's see it with screenshots later.

## Part C. Last questions

### C1. Comments while the window is split

a) The column belongs to the half that has the cursor, and its text narrows to make
   room. If that leaves the text too narrow, comments stay as balloons and a click on
   one opens that comment as a small card at the paragraph. The split never closes by
   itself. **(my pick)**
b) Opening Comments closes the split, as you suggested.

I prefer (a) because (b) breaks the rule that nothing closes by itself, and with two
scenes open it would take one of them away.

> [!NOTE]
> **Review note** · C1. Comments while the window is split
>
> a)

### C2. How many buttons hide a style?

a) Exactly three: Center, Bulleted list, Numbered list. Nothing else, ever: no right
   align, no justify, no font or size. **(my pick)**
b) Also Right align.
c) None; all through the style chooser, with tips for those who look for Center.

> [!NOTE]
> **Review note** · C2. How many buttons hide a style?
>
> a), but it could change in the future.

### C3. How often may Libreto offer to talk?

a) A setting with three positions: Off · Few (one per writing session) · More.
   Default Few. **(my pick)**
b) Fixed at one per session for version 1.

> [!NOTE]
> **Review note** · C3. How often may Libreto offer to talk?
>
> a), but it may depend on the user type and how usually it answers to those offers.

### C4. How paragraphs look while writing

a) A blank space between paragraphs, no indent: the look of every writing app and
   chat today. **(my pick)**
b) First-line indent, like a printed novel.
c) The writer chooses in Settings.

> [!NOTE]
> **Review note** · C4. How paragraphs look while writing
>
> a) by default, but maybe it could be one of the few concessions we give to the user and add it like c).

### C5. A tip that was dismissed, long ago

a) It may come back once as a bulb after a month if the same thing keeps happening;
   never as a card; "Not again" is final. **(my pick)**
b) Dismissed is final too.

> [!NOTE]
> **Review note** · C5. A tip that was dismissed, long ago
>
> a) but "a month" could be improved with experience.

### C6. Go?

a) Yes: redraw the screens this touches as revision 2 of draft 9, changes marked,
   your picks above applied. **(my pick)**
b) Another round first (tell me on what).

> [!NOTE]
> **Review note** · C6. Go?
>
> I think so. Add my comments unless there is some of them that needs an answer.

## Part D. Work this leaves for later

| What | Where it goes |
|---|---|
| The questions a good editor asks, per kind of text, with their test | Harness specification |
| How the package is built: skills loaded on need, any AI provider | Harness specification |
| The list of tips: each behaviour, how it is detected, its card and its action | Its own page, after the screens |
| Indent or spacing, and how publishers want a manuscript | A research session before Design & export is final |
| Whether Claude Code keeps session files, and how to stop it | Technical test |
| Running "Compare my notes" at idle | After measuring cost and how often it is right |
