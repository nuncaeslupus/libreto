# Libreto core d9 r2 — Specification

> Reviewed copy of the specification: the document as reviewed, with 32 notes under the sections they are about. Generated 2026-12-09. The annotatable version is [`libreto-core-rethink-d9-r2-v1-2026-12-09-1542-reviewed.html`](libreto-core-rethink-d9-r2-v1-2026-12-09-1542-reviewed.html).

## Preamble & scope

**Status**: draft for discussion

This page answers the 44 notes on round 1. Part A lists what is now settled, so it is
not asked again. Part B holds the points the notes reopened or added, each with a
proposal and one question. Part C is the work that follows.

The rule for everything below, in your words: **easy, predictable, useful, intuitive.**

## Part A. Settled in round 1

1. Three places: Book, Notebook, Codex (name still open, B2). One kind of note.
   Research and ideas live together in the Notebook.
2. The Codex is read-only and is a view of the Index, which is the heart of the app (B1).
3. "Notebook" and "Jot" are the names. The pending list is "Pending". The right panel is
   the "Inspector", and it must always behave as one (B4).
4. Pages leaves the views and becomes "Design & export". Writers are taught to think in
   chapters and scenes, not pages.
5. Three kinds of surface. The internal word for the full-window kind is **workspace**;
   the small kind is a **dialog**.
6. No embedded browser in version 1. Research happens in the conversation with the AI.
7. Two settings windows: Settings (the app) and Book settings.
8. A series comes later; the file layout is made ready for it.
9. Rules of round 1, section 10: all agreed. A message leaves when its ✕ is pressed, with
   a short fade; the fade is an animation, not a timer.
10. The agent route for Claude will be tried and tested (B6).

## Part B. Open points

### B1. The Index, and how continuously Libreto works

You asked for work that is continuous or hybrid, with scripts preparing things for the
AI, and for answers that feel instant. Proposal: three layers, each running at its own
moment. The writer never sees the layers; this is for us.

| Layer | What does it | What it produces | When it runs | Cost |
|---|---|---|---|---|
| 0 | Plain code | Search over all text and notes; names and aliases found in the text; where each appears and how often per chapter; what changed since last time; which facts and summaries are now out of date | A second after typing stops, always | None |
| 1 | A small model (on the computer if it can run one, otherwise the cheapest model of the connected AI) | A summary and a list of facts for each scene, each fact tied to its paragraph; new names confirmed; notes filed; is this note a wish? | When you leave a scene, and when the computer is idle | Tiny or none |
| 2 | The large model | Chapter and book summaries built from layer 1; the portrait of a character or place (B2); verdicts on wishes and contradictions; conversation | On demand, and at idle within the budget you set | The real cost |

How it stays cheap and fast:

- **Only what changed is redone.** Each fact remembers the paragraph it came from. When
  that paragraph changes, only its facts and the summaries above it are marked out of
  date.
- **The AI never rereads the book.** Every conversation starts with a "book card" of
  about one page (premise, cast in one line each, chapter list, count of pending
  points). Everything else it fetches through Libreto's own commands: search, get an
  entry, get a scene summary, get a paragraph, list wishes.
- **Easy questions go to the small model, hard ones to the large one**, decided by
  simple rules first ("where does X appear" is easy; "why" and "the whole book" are
  hard).
- **The Index is a cache.** It can always be rebuilt from the book and the Notebook, so
  an update of Libreto can improve it without touching the writer's files.

Without any AI, layer 0 still gives search, names, appearances and counts. Facts,
summaries and portraits need a model, so yes: the first full Index needs AI or the
local model. With a 90,000-word book the first pass is the one large cost, and Libreto
says what it will cost before it runs.

Honest limits found in the research: models are still poor at finding contradictions in
long texts by themselves, so Libreto first narrows candidates with plain code (same
person, same property, two values) and only then asks a model; findings are quiet and
can be dismissed for good.

**Question B1.** Is this hybrid the right one? And may Libreto offer to download a
small local model (3 to 4 GB) so that layer 1 costs nothing and does not use the
writer's subscription?

> [!NOTE]
> **Review note** on _“Easy questions go to the small model, hard ones to the large one, decided by simple rul…”_
>
> Rules in each language? Anyway, should each model check first if it's the ideal model for that task?

> [!NOTE]
> **Review note** on _“Question B1. Is this hybrid the right one? And may Libreto offer to download a small lo…”_
>
> Yes. If the computer can run that, it's a good idea.

> [!NOTE]
> **Review note** on _“Honest limits found in the research: models are still poor at finding contradictions in…”_
>
> Yes, contradictions can be found precisely because we have the Index, which must take note of every fact in ways they can be recovered, compared and found, similar to what we did with literary-critic. But we need a sophisticated, cost-effective way to store and access that info. That's why I told you it should almost be a project on its own, It's the core of the app and what makes everything work seamlessly.

> [!NOTE]
> **Review note** on _“The Index is a cache. It can always be rebuilt from the book and the Notebook, so an up…”_
>
> But if a new version regenerates a new, different index, would that change notes or to-dos, for example?

> [!NOTE]
> **Review note** on _“The AI never rereads the book. Every conversation starts with a "book card" of about on…”_
>
> But this may take time by using tools.
> BTW, what is a conversation in this context? Each time a new question is asked a new chat opens or the previous one continues? Because a new question may have to do with the last one. What about something similar to Claude Projects? There is a manager and then threads, and the manager even controls how context grows. It's not super-intuitive, but you get used to it.

> [!NOTE]
> **Review note** on _“Without any AI, layer 0 still gives search, names, appearances and counts. Facts, summa…”_
>
> What if the book is new and it's being written? Will the index grow the same way it would if it was a full pass to the book? It's important they are the same or very similar, so adding text must create additions to the index but in the same way that a new, full pass would do. Otherwise, different books will end up with different types of indexes that don't work the same.

### B2. The Codex page, and its name

Your note describes it well: not a list of every mention, but a portrait that makes the
book's skeleton visible. Proposal for one entry:

- **A portrait in a few paragraphs**, written by the AI from the Index, with links to the
  key scenes: "Lena starts as a secondary character. She gains strength in chapters 3
  and 4, in her talk with Kit. She becomes the lead in chapter 7, when she shows what
  she knows about the room."
- **Around it**, small and linked: who she relates to, where she goes, where she
  appears (a strip of chapters), and "From your notebook" with the notes about her.
- The shape differs by type: a place shows who goes there and what happens there; a
  thing shows who holds it and when.
- **Two buttons on every entry: Jot a note, and ask the AI about this.** The page is
  read-only, so these are how the writer acts on it: "make Lena stronger in chapter 3"
  becomes a wish in the Notebook, or a suggestion in the text to accept or reject.
- **An optional picture** at the top of an entry, and of a scene in the Inspector, off
  until the writer adds one. Scrivener does this and writers ask other tools for it.
- The portrait is rewritten only when the scenes it rests on change.

**The name.** OpenAI's "Sign in with ChatGPT" is now the cleanest way to connect an AI
(B6), and its login mentions Codex, so the clash you fear would be real. Candidates:

| English | Spanish | Remark |
|---|---|---|
| Story | Historia | What the book tells, as opposed to the Book that tells it. Plain. Fiction only; a paper would call it Concepts |
| Guide | Guía | Plain, works for any kind of text. Less evocative |
| Cast & World | Reparto y mundo | Clear, long, fiction only |
| Atlas, Bible, Wiki, Lore | | Taken by other writing apps, or wrong in tone |

**Question B2.** Is the portrait the right page? Which name: Story, Guide, or another?

> [!NOTE]
> **Review note** on _“The portrait is rewritten only when the scenes it rests on change.”_
>
> Or when other important scenes are created. It is one of those updatable things a list of which we need to keep.

> [!NOTE]
> **Review note** on _“Around it, small and linked: who she relates to, where she goes, where she appears (a s…”_
>
> Maybe even things that can be expanded: character's timeline (I know we still don't have timelines in the app), its growth explained by chapters, its thoughts or contradictions... Anything that is important for that character. Also, it would help a list of things not taken into account. For example, other characters may have a good and a bad side and this one doesn't have it. It could be shown as a section unfilled or a warning: "This character is not deep enough, while Kit is". And some tips to help improve it or links to the notebook or to the place in the book it is missing or to the AI for help.

> [!NOTE]
> **Review note** on _“Question B2. Is the portrait the right page? Which name: Story, Guide, or another?”_
>
> It's OK. About the name... I still don't like it. I like Codex, but it can be a problem. Bible can be more used in some languages than in others. Any other word? Do some research for synonyms or related works. World sounds good, but too vague.

> [!NOTE]
> **Review note** on _“The shape differs by type: a place shows who goes there and what happens there; a thing…”_
>
> Yes, for example, the story of a golden cross: it was forged in 1483 [link to chapter], then it was buried and found in s.XIX [link]...

> [!NOTE]
> **Review note** on _“An optional picture at the top of an entry, and of a scene in the Inspector, off until …”_
>
> Yes, but Codex is read-only, where is it added? In the notebook? Should the notebook ask for it or at least allow it once it is structured? But the Notebook should not be a copy of the Codex, with all its characters and places... And Codex is created from the book. If some item is deleted, the picture would be deleted too and if it is then recreated, it is lost. Hmm...

### B3. Notes that look after themselves

- **What a page is.** A note with a title. A one-line Jot and a ten-paragraph page of
  research are the same thing at two sizes; a note becomes a page when it gets a title.
- **No "Let Libreto manage it" button.** Libreto manages every note. About, Where and
  To do are filled in by Libreto and stay out of sight; the writer sees their effect (a
  small "wish" mark, the note appearing on Lena's page) and can correct it.
- **Wishes.** Libreto decides whether a note is a wish and keeps the list. When the text
  seems to fulfil one, the item moves to "Done recently" in Pending with the passage
  that did it and an Undo. If Libreto is not sure, it asks: "Looks done in chapter 7?"
- **Filing.** Libreto files each new note by theme and says so in one line ("Filed in
  Hospital life · Undo"). "Tidy the Notebook" does it for everything on demand. A note
  the writer placed by hand is never moved.
- **From a conversation.** No "note that…" is needed. After each answer Libreto keeps
  what the writer decided or clearly cared about, and shows a quiet line: "Added to
  Notebook: 2 · Undo". It keeps the writer's decisions and the research they engaged
  with, never the AI's own ideas unless the writer took them up. The conversations are
  kept apart from the book and are not part of it; each kept note links back to its
  conversation.

**Question B3.** Is this the right amount of automation: Libreto acts, says so in one
line, and Undo is always there?

> [!NOTE]
> **Review note** on _“From a conversation. No "note that…" is needed. After each answer Libreto keeps what th…”_
>
> With links to the notebook?
> What if a linked conversation is deleted?

> [!NOTE]
> **Review note** on _“What a page is. A note with a title. A one-line Jot and a ten-paragraph page of researc…”_
>
> How are notes stored and read? Similar to how Research was designed before?

### B4. Where the AI lives

You refused a tab: the AI must be reachable from everywhere, with a usual place.
Looking at how others place it: a floating button covers text and is the most resented
pattern (Word's is a known complaint); a panel on the right competes with the
Inspector.

**Proposal: one bar at the foot of the center column, always there.**

- It is in the same place in Book, Notebook and Codex, and in the workspaces.
- A small label at its left shows what the AI is looking at: the selection, this scene,
  Lena's entry, this note. That is how "ask about this" works from anywhere.
- Type and press Enter: the answer opens as a sheet that rises from the bar, over the
  lower part of the text, and closes with Esc. On a wide window it can be pinned as a
  column at the right, beside the Inspector, not in place of it.
- The bar has two buttons: **Ask** (Enter) and **Jot** (keeps what you typed as a note).
  So there is one box for anything you want to tell Libreto, and it also answers your
  wish for a note button that is always at hand.
- It can be folded to a thin line, and it never moves by itself.
- Selecting text still offers a small "Ask" beside the selection, which fills the same
  bar.

The Inspector then only inspects: the notes and pending points of what is open, or an
entry looked up beside the text.

**The prompter.** Your idea fits the name of the app: in a theater the prompter holds
the libretto and whispers when the actor is lost. Proposal: the AI of Libreto is called
**the Prompter** (in Spanish, *el Apuntador*, and a Jot is *un apunte*), with a name
and a small mark and no face. It speaks when asked, or in one quiet line.

**Alternatives.** (1) A floating window with a fixed corner. (2) The right column
split in two, Inspector above and conversation below.

**Question B4.** The bar at the foot with Ask and Jot: yes? And "the Prompter" as the
name of the AI?

> [!NOTE]
> **Review note** on _“The Inspector then only inspects: the notes and pending points of what is open, or an e…”_
>
> It should be also used to show things by the AI. For example, the conversations is talking about Lena and the AI says: "Remember that Lena is never too optimistic" and it can open Lena's card in Inspector with that part highlighted. I mean, AI can use the inspector to illustrate things it talks about.

> [!NOTE]
> **Review note** on _“The bar has two buttons: Ask (Enter) and Jot (keeps what you typed as a note). So there…”_
>
> Two buttons are confusing. What does Intro do? Maybe we can keep your idea of it under the text (I don't like it too much because it can take a lot of vertical space that does not let to see the text), and put the Jot in the floating place we had Ask before. But also, each paragraph can have notes added, so it can be confusing.

> [!NOTE]
> **Review note** on _“The prompter. Your idea fits the name of the app: in a theater the prompter holds the l…”_
>
> Good! But Apuntador is the AI and apunte is a kind of note, we don't want them mixed in Spanish or in any other language.
> Translation will be another very important issue. Translation must keep the intention, not just the words. Then Ask is converted to Prompter? Hmm...

> [!NOTE]
> **Review note** on _“Selecting text still offers a small "Ask" beside the selection, which fills the same bar.”_
>
> Nice. What else appears when selecting text? Italics, Bold and style?

> [!NOTE]
> **Review note** on _“Alternatives. (1) A floating window with a fixed corner. (2) The right column split in …”_
>
> I don't like any of both. Splitting the right column has the same vertical problem that adding it below the text. We must just ensure enough text can be seen behind the chat and that scrolling works. Even, the chat window should be resized if needed. Or minimized. Again, what is a new conversation? The continuation of the previous one or always something new? In the moment we decide to have a big chat in the app, it looks as a third thread in the writing: The book, the Notebook and the chat. Closing it each time to a new conversation may make it slow to resume the context.

### B5. Views, and what Split is for

- **Text · Board** sits in the toolbar above the text, centered, and only when the Book
  is open. It is visible, not in the status bar.
- **Split** is for three moments: reading chapter 2 while fixing chapter 7 that
  contradicts it; writing with a Notebook page open and editable; and seeing an old
  version beside today's. It is reached from "Open beside" on anything in the
  Navigator, a search result or a link, and from one button in the toolbar.

**Question B5.** Clear now, and agreed?

> [!NOTE]
> **Review note** on _“Split is for three moments: reading chapter 2 while fixing chapter 7 that contradicts i…”_
>
> Yes, but split taking only the central text part or it removes the Inspector from the screen at that moment?

### B6. Connecting the AI

**The agent route, explained.** Claude Code is a program by Anthropic that runs on the
computer and talks to the same Claude, with the same subscription and the same limits,
as the Claude app. It was made for programmers, but an app that starts it can replace
its instructions and remove its programming tools, so in Libreto it would act only as
a writing assistant. Libreto would install it and start it; the writer signs in once in
the browser and Libreto never sees the password. The problem is not technical:
Anthropic's terms say apps may not offer Claude login without approval, although it
tolerates this today in Zed and others. It may change without notice.

**New since round 1.** OpenAI opened "Sign in with ChatGPT" in September 2026 to
open-source apps that run on the user's computer: one click in the browser, and the app
uses the writer's ChatGPT plan. It is official.

| Order | Way | Uses a subscription | Standing | Effort for the writer |
|---|---|---|---|---|
| 1 | Sign in with ChatGPT | Yes | Official (preview) | One login |
| 2 | Claude through Claude Code | Yes | Tolerated, not approved; marked "experimental" | One login; install handled by Libreto |
| 3 | Local model | Not needed | Free | One download |
| 4 | OpenRouter login, or an API key | No, pay per use | Official | An account with credit |
| 5 | Connect Claude (Libreto inside Claude Desktop) | Yes | Official | Chat happens in Claude |

All sit behind one "provider" piece, so one can be added or removed without touching
the rest. We write to Anthropic to ask for approval, and check their terms at every
release. Google's Gemini is left out: it forbids this use and accounts have been
closed.

A first technical test comes before the screens are final: sign-in, a writing-only
assistant, and the speed of first answer, with ChatGPT and with Claude Code.

**Question B6.** This order, with ChatGPT first and Claude marked experimental?

> [!NOTE]
> **Review note** on _“Question B6. This order, with ChatGPT first and Claude marked experimental?”_
>
> Yes.

> [!NOTE]
> **Review note** on _“New since round 1. OpenAI opened "Sign in with ChatGPT" in September 2026 to open-sourc…”_
>
> What about Gemini, Grok and others?

> [!NOTE]
> **Review note** on _“Order Way Uses a subscription Standing Effort for the writer 1 Sign in with ChatGPT Yes…”_
>
> We will need to manage all downloads to make it transparent for the user: Claude Code, local model and setup...

### B7. A suggestion you start editing

Your question: what happens to Accept and Reject when the writer types inside a
suggestion. Proposal:

- While untouched: tinted, with **Accept** and **Reject**.
- Once the writer types in it, it is the writer's text. The tint stays, and the buttons
  become **Keep** and **Restore original**. Nothing is lost by typing.
- If the writer undoes the edits back to what was proposed, it is the suggestion again,
  with Accept and Reject.
- Reject and Restore original always return the text from before the suggestion.

**Question B7.** Agreed?

> [!NOTE]
> **Review note** on _“Once the writer types in it, it is the writer's text. The tint stays, and the buttons b…”_
>
> When do these messages disappear? What if the user forgets to click Keep and the paragraph is found months later? How to know what exactly happened there?

### B8. Reviews come back, as things you can list

A **review** is one pass by one reader: who (a person, the AI, or yourself), when, from
which file, and how many of its points are open and done. It is made in three ways:
bringing in a reader's copy, asking the AI to review something, or starting your own
read-through.

- Bringing in a review never changes the text. Its changes are suggestions and its
  comments are notes, and nothing enters the book until accepted. So the book does not
  grow or get dirty.
- **Pending has one selector:** Everything, or one review ("Marta, 3 Dec · 12 open").
  Going through one review with Next and Previous is the "round".
- **Book ▸ Reviews** lists them all, with Hide and Remove. Remove takes away the
  review's open points; what was already accepted stays in the text and in History. A
  review brought in by mistake is removed there in one step.

**Question B8.** Agreed?

> [!NOTE]
> **Review note** on _“Book ▸ Reviews lists them all, with Hide and Remove. Remove takes away the review's ope…”_
>
> Does it takes into account comments, reviews and changes made to the document? Are they considered different things?

### B9. How much History grows, and the one-file copy

**Growth.** Only text is stored and it is compressed. A novel of 100,000 words is about
600 KB. A year of daily work, thinned as described, should stay under 50 MB; this is an
estimate to be measured in the first build. Book settings shows the size and offers
"Free up space", which removes old automatic versions and never named ones. Pictures in
the Notebook are stored once and are the larger part.

**The `.libreto` file is a copy to send or keep, never the place where you work.**
Opening one:

- If this computer does not have that book: "Open this book" asks where to put its
  folder, and the copy stays untouched.
- If it has the same book: Libreto says so and offers "See what is different" (it opens
  in History, as one more version to compare and take from) or "Open as a separate
  copy". It never replaces your book.

**Question B9.** Agreed?

> [!NOTE]
> **Review note** on _“If it has the same book: Libreto says so and offers "See what is different" (it opens i…”_
>
> How does Libreto knows if the same book exists? Do Libreto keeps track of open projects? What if it is uninstalled and installed again? It will lose its previous references.

> [!NOTE]
> **Review note** on _“If this computer does not have that book: "Open this book" asks where to put its folder…”_
>
> With a very big warning if it is going to be put in the same folder!

> [!NOTE]
> **Review note** on _“Growth. Only text is stored and it is compressed. A novel of 100,000 words is about 600…”_
>
> Ok. Free up space should also appear sometimes if it grows more than a fixed size, for example (a setting for that size?).

### B10. Who owns each style setting

| Thing | Belongs to | Shared how |
|---|---|---|
| Style names and keys (Thought, Letter) | The book | A new book starts from a template; "Save to my styles" offers them to future books |
| The writing look (your font, size, colors) | The app, for all books | Never travels with the book |
| The looks for Print, Manuscript, Ebook | The book | "Save as my theme" offers a look to other books |

A "Code" style exists in the templates for papers and articles, not in the novel
template, and can be added to any book.

**Question B10.** Agreed?

> [!NOTE]
> **Review note** on _“A "Code" style exists in the templates for papers and articles, not in the novel templa…”_
>
> Ok. How can other styles be added? Maybe it's a novel about a programmer and needs that style. Or should the user create it? Or there is a list of other styles to be picked to add them to the book?

> [!NOTE]
> **Review note** on _“Thing Belongs to Shared how Style names and keys (Thought, Letter) The book A new book …”_
>
> Yes, but if the writing look is for the app and you create a new style for this book, how will it know about it?

### B11. Rules added by your notes

1. **Few steps.** Every frequent task takes three steps or fewer from a control that is
   visible. Rare tasks may sit in menus. With draft 9 comes a table of about forty
   tasks (ask about the book, jot a note, look up a person, compare two versions…) with
   their steps counted, and anything over three is redesigned.
2. **Tidy up** lives in the Tools menu and is offered before every export.
3. **Languages.** Spelling and typing help work per language of the book; the optional
   grammar download covers about thirty languages.
4. **Updates never break a book.** The book's files carry a format number; changes add,
   they do not rename or remove; an older book is upgraded with a backup first; releases
   are small and frequent.
5. **First two minutes.** On first start, a sample chapter and four small tasks done by
   the writer: write a line and see the entry change, jot a note, ask the Prompter, open
   the Board. It can be skipped and reopened from Help, and ends with "Start a book",
   "Bring in a Word manuscript" or "More to learn". It explains why each tool exists.

**Question B11.** Anything to change?

> [!NOTE]
> **Review note** on _“Few steps. Every frequent task takes three steps or fewer from a control that is visibl…”_
>
> If it can be 2, much better. I don't know a lot of UX, but I'm sure there are some rules. You can research for other rules and try to apply the best practices into our app.

## Part C. What follows

1. **Draft 9 screens**, but only the screens that change (about fifteen), each marked
   "new" or "changed", with the task table of B11. The other screens of draft 8 are not
   shown again; their per-screen notes are applied and listed.
2. **The Index specification**: its data, the three layers, what is redone when.
3. **The harness specification**: every instruction, permission and prohibition of the
   AI, the book card, and the commands it may use.
4. **The technical test** of B6.

**Question C.** Proposed order: the technical test and the Index specification first,
because both can change the screens; then draft 9; then the harness. Agreed, or screens
first?

> [!NOTE]
> **Review note** on _“Question C. Proposed order: the technical test and the Index specification first, becau…”_
>
> Hmm... I expected screens first, but you are right. About the technical test, I don't have a ChatGPT paid account. But Index specification, with all we have talked in previous sessions should be able to be done in a very serious and professional way.

> [!NOTE]
> **Review note** on _“Draft 9 screens, but only the screens that change (about fifteen), each marked "new" or…”_
>
> I prefer having all of them, because the app will change its look with our new structural changes. Just add a paragraph before each screenshot text (instead of at the end) explaining what changed, if something.
