# Libreto — Specification

> Reviewed copy of the specification: the document as reviewed, with 34 notes under the sections they are about. Generated 2026-12-11. The annotatable version is [`libreto-notes-rethink-d9-r2-v1-2026-12-11-1607-reviewed.html`](libreto-notes-rethink-d9-r2-v1-2026-12-11-1607-reviewed.html).

## Preamble & scope

**Status**: reviewed
**Revision**: 1

This page answers the 35 notes on round 1. Part A lists what round 1 settled. Part B
rethinks the Notebook from the kinds of information a writer keeps. Part C says where I
disagree with your proposals, and why. Part D redefines the right panel and the
comments. Part E defines the kinds of notice. Part F answers the smaller notes. Part G
has the questions. Nothing in the screens changes yet.

## Part A. Settled in round 1

1. On the text there is one thing, the **comment**. Yours, a reader's and Libreto's
   share one shape; Libreto's says clearly that it is Libreto's.
2. The **Canon** is the mirror of the Index and is never edited. The Notebook is a
   different place. Your notes do not live inside Canon entries.
3. The Canon gets a **Story** section: one line per scene, openable.
4. The Prompter **offers** to keep things with one discreet button; it never keeps on
   its own, and the conversation must still look like a chat.
5. What you **ask for** is done at once with "Done · Undo", words of the book included
   ("replace that word in this chapter"). What the Prompter **proposes** waits for
   Accept / Deny, or for you to type "yes", which removes the buttons. Something very
   destructive is confirmed first.
6. Reminders at a place ("remind me when I reach the storm"), the Prompter doing
   anything a button does, and **Show me where** with the same blinking used in the
   tour: yes. Everything in the app is an action the Prompter can call.
7. A review is that person's comments and suggested changes, nothing else.
8. Two Enters start a scene. A card explains scenes the first time (Part E).
9. **Preview** is a read-only picture of the page, never a second way to edit.
10. A notice shows for some seconds with Undo and then is gone for good.
11. The folder line shows *Untitled book* in italics and Create stays off until there
    is a real name. Sprint is dropped (it was a timed writing session from draft 8).

> [!NOTE]
> **Review note** on _“Preview is a read-only picture of the page, never a second way to edit.”_
>
> The page or the whole book?

## Part B. The Notebook, from what a writer keeps

### B1. What ends up in a writer's notes

| Kind | Example | Who wrote it | Size | What the writer does with it |
|---|---|---|---|---|
| Research | An article on old trains, a link, a photo of a harbour, an answer from the Prompter | Somebody else | Long | Looks things up while writing; mines it for detail |
| Ideas | A line of dialogue, a joke, a scene that might exist | The writer | One line to a page | Catches them fast, wants them back at the right moment |
| Intentions | "Lena must be funnier at the start", an outline, who a character must be, rules of the world | The writer | Any | Rereads them; half of them go stale |
| Things to do | "Check the ferry times before the last draft" | The writer | One line | On the text it is a comment; with no place yet, it is just an idea |
| Around the book | Synopsis for a publisher, a letter, names of contacts | The writer | Any | Keeps them near the book |

You are right that the borders are soft: one note can hold museum security and a scene
in a museum. So **Libreto must not ask the writer what kind of note this is, and must
not sort notes into kinds.** The kinds matter only to us, to decide how to treat them.

### B2. The model everyone already knows: a notes app

Not cards with fields, and not a second manuscript with chapters. The Notebook works
like the notes app on a phone:

- A **list of notes**, newest on top, with a **search box** above it.
- A note is one line or twenty pages. **Its first line is its title**, so there are no
  untitled notes and Libreto never has to invent titles.
- A note holds text, lists, links and pictures.
- **Pin** keeps a note on top. **Folders**, one level, are optional and do not exist
  until the writer makes the first one. "All notes" always shows everything.
- **Archive** is the tidying tool. A note that was used or went stale is archived: out
  of the list, out of Libreto's reasoning, still findable, never lost. Delete exists
  too, with the usual way back.

That is the whole Notebook: list, search, pin, folders, archive.

### B3. Libreto knows where each paragraph came from, without asking

Typed text is **yours**. Text kept from the Prompter is **the Prompter's**. Pasted text
and saved pages are **from outside**. Libreto records this by how the text arrived, per
paragraph, so a mixed note is not a problem. Text that is not yours gets a thin line at
its side and nothing else.

This answers "we will not know what the writer wrote": we will, and it lets Libreto
treat your words as intentions and outside text as reference, and never touch either.

### B4. A link, a page, a conversation

- **A link** pasted into a note becomes a small line with the page's title and site.
  No AI, no reading of the page.
- **Keep a copy** on that line fetches the readable text of the page into the note, so
  it can be searched and survives if the page disappears. Still no AI.
- A summary is made only if you ask the Prompter for one.
- **A conversation** kept from the Prompter becomes a note: the piece you chose, or a
  summary if you ask for it.

> [!NOTE]
> **Review note** on _“A link pasted into a note becomes a small line with the page's title and site. No AI, n…”_
>
> Why not a small preview of the page? Like a Google result, even with an image.

> [!NOTE]
> **Review note** on _“A conversation kept from the Prompter becomes a note: the piece you chose, or a summary…”_
>
> But how to keep it? We can't have the Prompter asking at each turn if the conversation needs to be saved. But it can ask sometimes to save it as an idea in the Notebook.

### B5. The link between Notebook and Canon: names

Libreto already knows Lena's names from the book. It finds them in the notes with plain
code, at no cost. Two things follow:

- In a note, "Lena" is clickable, as in the book.
- Lena's Canon entry ends with **In your Notebook: 4 notes mention Lena**. The entry
  does not own those notes; it points to them.

There are still two sides, the book's Lena and your notes about her, but one click
joins them and nobody has to file anything under "Lena". If Lena leaves the book, the
entry goes and the notes stay where they were.

> [!NOTE]
> **Review note** on _“Lena's Canon entry ends with In your Notebook: 4 notes mention Lena. The entry does not…”_
>
> Ok, nice.

> [!NOTE]
> **Review note** on _“In a note, "Lena" is clickable, as in the book.”_
>
> I'm not so sure if clicking Lena is so useful, but yes, I think we need to allow this. It all depends on what the Canon shows about her. It must be really useful.

### B6. What Libreto does with the notes

Three levels, from free to costly:

1. **Always, free:** search, and the name links of B5.
2. **When you ask the Prompter something:** the package may carry a few short pieces of
   notes that mention the same people or places as your question, marked as "the
   writer's notes, possibly out of date". The Prompter can open a whole note if it
   needs it.
3. **When you press "Compare my notes with the book":** a long job with its estimate.
   It comes back as a review by Libreto: comments on the text where book and notes
   disagree, a list of ideas not used yet, and a list of notes that look done or
   stale, each with **Archive**. This is where "Lena must be funnier at the start"
   gets noticed as done.

Wishes disappear as a thing. What they did is covered by level 3, plus the reminders
at a place that you already approved.

> [!NOTE]
> **Review note** · B6. What Libreto does with the notes
>
> Libreto should have some kind of questions to do in conversations or during writing: who knows what, what can contradict what, timelines, stories, arcs, character growth... I mean, Libreto must be proactive somehow, so it must make the right questions to the Index to give the right feedback. We must test all questions a good writer would make can be made by Libreto. Or an editor's. Those "I need more of X", "There is too much of Y", "I miss Z" things. AI must be able to know which flaws a book has. Of course, it must understand the kind of book it is. It could be a novel, an article, a podcast script... Libreto should be adding some context somewhere as a base context to give to the model in the right questions (or a generic context for all), but that base context must evolve with time. Not just a summary of the book but also author's intentions as discovered by the book or chats. Maybe the author should not rely so much on their notes and more on AI, which should be building a context in our future harness. It must be more useful than simple notes, and that context or extra info do could be indexed or summarized. The writer must feel that the AI knows EVERYTHING about the book, even the ideas not yet on it, from previous chats, from the direction some of their comments take... The writer must have access to old chats, to Notebook etc., but they must feel AI is really more helpful than reading all again. AI must remember some questions treated in old chats that are not applied yet and talk about them with the writer. That "Look here, I have something to tell you" must be really useful and not bothering. Maybe the chat is not the right place. Maybe a direct notification: "Do you want to talk about how bartenders work?" when the AI sees the writer is struggling about something. That non-bothering proactivity should be a trait of the app.

> [!NOTE]
> **Review note** on _“When you press "Compare my notes with the book": a long job with its estimate. It comes…”_
>
> A review means a list of comments in the book, right? Another option would be a report after comparing Notebook with book.
> What about only comparing a note or a subset of them?

> [!NOTE]
> **Review note** on _“When you ask the Prompter something: the package may carry a few short pieces of notes …”_
>
> So we could store a brief summary of each note, like "A conversation about how Lena should behave at the beginning and why". That way, the Prompter can read the notes that look more promising, even if it's in a second turn or tool call.

### B7. Writing a note while in the book

It must stay one step away: an idea that costs three clicks is lost. The **Notebook**
button in the toolbar opens the right panel on its Notebook tab with a new note ready
and the cursor in it (Part D). You see where it went because you are looking at it. No
box, no "Jot", no notice.

Two more ways in, both one step: **Keep** under a Prompter answer, and **Copy to
notebook** in the selection bar.

> [!NOTE]
> **Review note** on _“Two more ways in, both one step: Keep under a Prompter answer, and Copy to notebook in …”_
>
> Hmm... You copy to the notebook a part of the book?

## Part C. Where I disagree with your proposals

1. **"A second Index that works exactly like the main one."** The direction is right,
   the "exactly" is not. The book's Index extracts facts scene by scene because every
   sentence of the book is true in the story. The notes are not true: they are wishes,
   leftovers and other people's articles. Running the full Index over a Wikipedia page
   spends your tokens on trains. B6 gives a lighter one: names for free, a short
   summary per note of your own text, and the large model only on demand.
2. **"Libreto always vigilant."** Constant comparison costs tokens and, worse, raises
   false alarms from stale notes. Each wrong alarm teaches the writer to ignore
   Libreto. I would keep vigilance to the free level and make the comparison a button.
   It could run at idle later, once we have measured how often it is right.
3. **"Maybe notes only by opening the Notebook."** I would not. See B7.
4. **"Help by adding titles to untitled notes."** Not needed if the first line is the
   title, and it keeps the rule that Libreto never writes inside your notes.
5. **"Scrape pages when the user adds a link?"** Only on request (B4). Fetching every
   link silently is slow, surprising and sometimes fails.
6. **One level of folders:** agreed. I would add that Archive matters more than
   folders, because the real mess in a notebook is old notes, not unsorted ones.

> [!NOTE]
> **Review note** on _“One level of folders: agreed. I would add that Archive matters more than folders, becau…”_
>
> In that case, we could just avoid folders and base it all in search. And in tags, that could be automatically added. I think Google Keep has them.
> We could add colors and other things, but I think having AI today may replace all those things and it can be more intuitive.

> [!NOTE]
> **Review note** on _“"Libreto always vigilant." Constant comparison costs tokens and, worse, raises false al…”_
>
> Ok.

> [!NOTE]
> **Review note** on _“"Maybe notes only by opening the Notebook." I would not. See B7.”_
>
> Ok, although I must see the inspector tabs. We already discarded inspector tabs twice, I think...

> [!NOTE]
> **Review note** on _“"Help by adding titles to untitled notes." Not needed if the first line is the title, a…”_
>
> Ok, but give the user the option to add a title. Only those that don't have one can generate one with the first words of the first paragraph.

> [!NOTE]
> **Review note** on _“"A second Index that works exactly like the main one." The direction is right, the "exa…”_
>
> Ok.

> [!NOTE]
> **Review note** on _“"Scrape pages when the user adds a link?" Only on request (B4). Fetching every link sil…”_
>
> What about a snippet when possible? I'm sure multiple solutions exist for that.

## Part D. The right panel and the comments

Your questions were: how many things can the panel show, how do you go from one to
another, and what happens when it is closed. Proposal:

- **Comments are in the margin**, in their own strip beside the text, as in Word. They
  are not in the panel. With the strip hidden (Show ▸ Comments), a small balloon marks
  each commented paragraph.
- **The right panel is for looking things up.** It has three fixed tabs:
  **Canon · Notebook · Comments**.
  - *Canon*: the entry you clicked; with nothing clicked, the Story line of the scene
    you are in and who is in it. That is also the way from a scene to its summary.
  - *Notebook*: the list and one open note, so you can read research or write a note
    beside the text.
  - *Comments*: the list of all open comments, which is Pending. Filters: author, and
    review when a person sent more than one ("Marta · March", "Marta · June").
- **A tab never changes by itself.** It changes only when you click a tab, or click
  something that belongs to another tab while the panel is open.
- **The panel never opens or closes by itself.** With the panel closed, clicking a name
  shows the small card beside the name, with "Open in the panel".
- Going back from Lena to Pending is one click on the Comments tab.

On comments with different times (C2): no types. One switch on a comment, **For
later**, moves it to a second group of the list and out of the Pending count.

> [!NOTE]
> **Review note** on _“On comments with different times (C2): no types. One switch on a comment, For later, mo…”_
>
> Weird...

> [!NOTE]
> **Review note** on _“The right panel is for looking things up. It has three fixed tabs: Canon · Notebook · C…”_
>
> We already rejected inspector tabs.

## Part E. The kinds of notice

Five, each with one look and one place, chosen by what the message is about:

| It is about | Kind | Where | How it leaves |
|---|---|---|---|
| The text | **Comment** by Libreto | Margin | Resolve |
| What you just did | **Notice**, with Undo | Floating at the bottom left, outside the Ask bar | By itself after some seconds; gone for good |
| How to use Libreto, first time you meet something | **Card** | Beside the thing it explains | Later · Don't show this again · No tutorials at all |
| How to use Libreto, noticed from your habits | **Hint** | The Prompter's sign glows; a click opens it above the Ask bar | Same three choices |
| A decision Libreto cannot take | **Dialog** | Center | Your answer |

Health (saved, AI, connection, Index) is not a notice: it is the sign in the status bar.

**How Libreto speaks first.** No hidden prompt and no AI. Cards and hints are texts
written by us, translated, and triggered by plain counting ("twelve notes written, the
Notebook never opened"; "centered a line with spaces"). They cost nothing. If you
answer a hint in the Ask bar, the Prompter receives which hint you were shown. The
Prompter's own "did you know Libreto can do this?" happens inside its answers, because
its instructions carry the list of what Libreto can do.

> [!NOTE]
> **Review note** on _“It is about Kind Where How it leaves The text Comment by Libreto Margin Resolve What yo…”_
>
> "a click opens it above the Ask bar", maybe not the best place.

> [!NOTE]
> **Review note** on _“How Libreto speaks first. No hidden prompt and no AI. Cards and hints are texts written…”_
>
> Yes, "centered a line with spaces" or the use of spaces for tab (by the way, we never talked about first line tab), they should direct the user to styles or even the chat should be able to create a style for the user and add it to the text (or tell them how to add it). How should it be detected and shown? A correction note next to the paragraph for some detected behaviors, similar to the ones in "Fix the novel"?
> In those cases, I see them better like a hint next to the paragraph, Clippy style: "It looks you're trying to write a letter" |-) with dismiss, never again buttons. So we must have a lot of predefined tutorials that can even add some settings. For example: "Do you want Libreto to not allow multiple spaces [I really think they should not be allowed never]?". That could change a setting and, when the user is detected trying to write three of them, a help may appear asking what they are trying to do.

## Part F. Smaller answers

- **History** still exists: Book ▸ History (screens S27 to S29, which you have not
  reached). Undo of the last thing is always Ctrl+Z.
- **Suggestions** were not deleted: S24. S08 failed to draw them among the marks.
  "Fixed for you" comes back as a suggestion already applied, with Undo.
- **Preview** uses the book's current Design & export settings (the default look if
  never touched) and builds only the chapter you are in.
- **Split and the Prompter.** Agreed: with two editors open the package carries both
  passages and says which has the cursor. The package always states what each part is
  and that it may be unrelated to the question; the Prompter can ask Libreto for more.
  This goes to the harness specification.
- **Premise.** A pinned note, "What this book is about", made from the New book
  dialog and always part of the package.

> [!NOTE]
> **Review note** on _“Premise. A pinned note, "What this book is about", made from the New book dialog and al…”_
>
> And evolving with time...

> [!NOTE]
> **Review note** on _“Preview uses the book's current Design & export settings (the default look if never tou…”_
>
> Ok, the chapter unless the user wants to see more...

> [!NOTE]
> **Review note** on _“Split and the Prompter. Agreed: with two editors open the package carries both passages…”_
>
> The harness will be specified, but it will also grow when we need more things. That's why it must be clearly structured, probably as a list of skills that can be used by many AI providers or our own context system. Claude has hooks and very useful things, we'll need to study how other providers behave. We can call it harness or context builder or whatever, but it must make AI in Libreto behave as expected while only loading the needed context each time. We can learn a lot of skill-workshop skill in claude-arsenal.

## Part G. Questions

### G1. Is the Notebook a notes app (B2)?

a) Yes: list, search, first line as title, pin, one level of folders, archive. **(my pick)**
b) Yes, but without folders in version 1.
c) No (tell me what is missing or wrong).

> [!NOTE]
> **Review note** · G1. Is the Notebook a notes app (B2)?
>
> b), let's try how it behaves without folders. Maybe tags or labels can help here (even automatic ones).

### G2. What may a note hold in version 1?

a) Text, lists, links and pictures. **(my pick)**
b) Also files such as PDF, opened with the computer's own program.
c) Text and links only.

> [!NOTE]
> **Review note** · G2. What may a note hold in version 1?
>
> Well, PDF files may be part of the context if downloaded from the Internet (a technical document for something, a text about how writing books...). PDF is only another format for writer context, it should not be skipped only because it is a file.
> We need to think about this, maybe a small PDF viewer inside?

### G3. Marking where text came from (B3)

a) Per paragraph, shown as a thin line beside text that is not yours. **(my pick)**
b) Recorded but never shown.
c) Not recorded.

> [!NOTE]
> **Review note** · G3. Marking where text came from (B3)
>
> Not sure if it is so useful to see. I think b) for now.

### G4. Links (B4)

a) Title and site at once; "Keep a copy" on request; summary only by asking. **(my pick)**
b) Always keep a copy of the page.

> [!NOTE]
> **Review note** · G4. Links (B4)
>
> I prefer a snippet with a picture when possible, as many chat apps do today.

### G5. Are names enough as the link between Canon and Notebook (B5)?

a) Yes. **(my pick)**
b) Also let the writer attach a note to an entry by hand.

> [!NOTE]
> **Review note** · G5. Are names enough as the link between Canon and Notebook (B5)?
>
> Let's go with a).

### G6. How vigilant (B6 and C2)?

a) Free links always; comparison only by the button. **(my pick)**
b) Also at idle, inside the monthly limit, delivering to Comments.
c) Always, as you proposed.

> [!NOTE]
> **Review note** · G6. How vigilant (B6 and C2)?
>
> a) is OK, but I'd like b) if not so costly.

### G7. Do wishes disappear?

a) Yes: comparison plus reminders cover them. **(my pick)**
b) Keep "Tell me if…" through the Prompter as well.

> [!NOTE]
> **Review note** · G7. Do wishes disappear?
>
> Wishes may disappear, but not the idea. If the user tells the Prompter to remember something, it should do it at the right place.

### G8. Writing a note from the book (B7)

a) The Notebook button opens the panel with a new note. **(my pick)**
b) A small box over the text, as in round 1.
c) Only by going to the Notebook.

> [!NOTE]
> **Review note** · G8. Writing a note from the book (B7)
>
> If it's clear enough, I prefer b), but it must state it is a note to the Notebook and, when saved, an animation must show where it goes.

### G9. The right panel (Part D)

a) Three fixed tabs, Canon · Notebook · Comments; nothing moves by itself. **(my pick)**
b) Two tabs, Canon · Notebook; the list of comments is a separate window.
c) Another idea.

> [!NOTE]
> **Review note** · G9. The right panel (Part D)
>
> Hmm... I don't like right panel tabs. It may work, though, but they must be very clear. And the right panel must not bother a writer that only wants to write, so maybe it could disappear after some time without using it (an animation shows how to open it again). Given the Canon and Notebook have their own space, the most important part of the right panel could be comments. It must work as a list of things to be fixed, linked to their right paragraph. But, since they have their own length, it must have a scrollbar of its own. So the right panel looks like the right place. But it must be shown differently from when it shows static info about notes or Canon items.
> I still don't like tabs. What if they are not tabs inside the panel but something like "Book · Canon · Notebook" buttons above the panel and you can switch between them or none at all. Comments would be for reviewing (without that "panel" feeling but more like Word comments but with a scrollbar).
> Please help me think a little more about this. How to make right panel intuitive, even if it shows multiple types of things. If you can give me a simplified screenshot with the structure, maybe that helps.
> So, for example, the center space has its three (or two, I don't remember) modes, and the right panel has theirs. Although I also told you that the book should have Text and Board somewhere. Maybe that should go to the bottom bar.
> Then, the main space has Book, Canon and Notebook right over the text, centered in the screen, and, when in Book, the right panel has its own three buttons: Canon, Notebook and Comments (which includes somehow reviews).
> I don't like having Canon and Notebook in two different places.
> AAAAARGHHH! Help!!

### G10. "For later" on a comment

a) Yes, one switch. **(my pick)**
b) No; filters by author are enough.
c) A free label instead ("editor", "last draft").

> [!NOTE]
> **Review note** · G10. "For later" on a comment
>
> Not sure... Does it mean "I don't want to handle this now, don't bother me with this"? I don't know how to manage it.

### G11. The five kinds of notice (Part E)

a) Yes. **(my pick)**  b) Change something (tell me).

> [!NOTE]
> **Review note** · G11. The five kinds of notice (Part E)
>
> Five can be too much, but they look OK (well, dialogs are another kind of thing, so they are actually four).

### G12. Lists, bold and italics

Bold and italics are in the selection bar. For lists:

a) In the Notebook, buttons in its toolbar. In the book, two paragraph styles
   (bulleted, numbered) in the style chooser, since novels rarely need them. **(my pick)**
b) List buttons in both toolbars.

> [!NOTE]
> **Review note** on _“a) In the Notebook, buttons in its toolbar. In the book, two paragraph styles (bulleted…”_
>
> Notebook, OK. Even checklist too.
> Although novels don't need them, they may be needed in the future, and our UI must be the same. What about a "+" button or similar for some things?
> I'm thinking about "Center" text button. Some users may miss it and find creating or using a style a bothering obligation. Or maybe a predefined style with "Centered"? But what is it? How to give the users what they are used to while keeping our style/export way of working?
