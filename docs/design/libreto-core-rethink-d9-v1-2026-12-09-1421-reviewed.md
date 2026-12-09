# Libreto core d9 — Specification

> Reviewed copy of the specification: the document as reviewed, with 44 notes under the sections they are about. Generated 2026-12-09. The annotatable version is [`libreto-core-rethink-d9-v1-2026-12-09-1421-reviewed.html`](libreto-core-rethink-d9-v1-2026-12-09-1421-reviewed.html).

## Preamble & scope

**Status**: draft for discussion

This page answers the 132 notes on the draft 8 screens at the level of the app's
foundations. It draws no screens. Each section states the problem the notes raise, a
proposal, the alternatives, and one question. Answer each question with a note; a short
"OK" is enough where you agree with the proposal.

Sections 1 to 4 decide the shape of the app. Sections 5 to 10 are smaller and mostly
need a yes. Section 11 lists what waits for the screens.

## §1 What the writer keeps besides the text

**Problem.** Draft 8 has Book, Codex and Research, plus a Brief, margin notes, Board
cards, Threads, an Inbox and the chat. Your notes on S00, S07, S25, S26 and S27 say the
same thing five times: there is no clear home for what the writer *wants* ("Lena must
be stronger by chapter 10", "Machu Picchu must appear"), no easy way to jot something
down, and no rule for how information moves between these places.

**What other tools do.** None of the tools surveyed (Scrivener, Novelcrafter, Sudowrite,
Dabble, Plottr, Campfire, novelWriter, LivingWriter) has a home for intentions that are
not written yet, and none reminds the writer of them. Scrivener users also complain of
too many kinds of note that look alike. So this is where Libreto can be better, and the
risk to avoid is having many containers.

**Proposal: three kinds of knowledge, three places, one kind of note.**

| Place | What it holds | Who writes it |
|---|---|---|
| **Book** | The manuscript | The writer |
| **Notebook** | Everything else the writer keeps: ideas, plans, wishes, research, clippings, pictures, answers saved from the AI. The "parallel book" you describe | The writer, and the AI when asked |
| **Codex** | What the book says: people, places, things, and where they appear. Read-only | Libreto, from the text |

Research and ideas live together in the Notebook. The line between "how emergency
doctors behave" and "how I want Lena to react" is too thin to make the writer choose a
place every time.

The writer makes only one kind of thing besides text: a **note**. A note can be one
line or a long page with pictures. Three optional properties, which Libreto fills in
where it can, decide where the note shows up:

- **About**: the Codex names it mentions (Lena, the Blue Lamp), detected from the words.
- **Where**: a passage, a scene or chapter (even one not written yet), "by chapter 10",
  or the whole book.
- **To do**: the note is a wish or a task, open until it is done.

The same note then appears wherever it is useful, and is stored once:

- in the margin, if it points at a passage;
- on the scene's card on the Board, if it points at a scene;
- on Lena's Codex page, under "From your notebook", apart from "In the book";
- in the Notebook, always, in the folder the writer or Libreto gave it.

So the S25 case ("in chapter 10 Lena does something, but I am not writing chapter 10
yet") is one gesture from anywhere: write a note, say or let Libreto see that it is
about Lena and chapter 10, and mark it to do. The Brief becomes the first page of the
Notebook, "About this book". Threads, the Inbox and the two fixed note fields of a
Codex entry go away.

**Capture.** One key from anywhere opens a one-line box, "Jot". The note is saved at
once into "Unsorted" at the top of the Notebook. Libreto links the names it knows with
plain rules, and at its next pass the AI proposes a folder and the properties above.
Nothing has to be filed by hand, and everything can be.

**Open points.** One list holds everything pending: the writer's to-do notes, what
Libreto or the AI found (a contradiction, a wish not yet met), and readers' notes. An
item closes itself when the text fixes it. It shows up in four quiet ways: a count in
the status bar; a hollow mark in the margin when you write in a place the point is
about; as context for the AI when you chat; and on the card at the start of a session.
A setting chooses how much of this you see (Off, Quiet, Proactive).

**The Codex is read-only.** To change what it says, change the book, or tell Libreto
"this is not Lena" for one mention. A name in a Notebook page links to the Codex as a
suggestion that can be refused, so an old woman called Lena in a clipping does not
become the character. Without AI the Codex still has names, aliases and appearances
(plain rules, confirmed by the writer); facts and contradictions need the AI. Entry
types are People, Places, Things plus types the writer or the project template adds.

**Alternatives.** (B) Four places: Book, Plan, Research, Codex. Clearer names, but the
writer must decide where each thought goes. (C) Two places: Book and Notebook, with the
Codex as an automatic folder inside the Notebook. Fewer places, but it mixes what the
writer wrote with what Libreto derived.

**Question 1.** Is this the model: Book, Notebook, Codex; one kind of note with About,
Where and To do; Open points as the one list of what is pending?

> [!NOTE]
> **Review note** on _“Place What it holds Who writes it Book The manuscript The writer Notebook Everything el…”_
>
> About "answers saved from the AI": I'm thinking about a conversation which includes some research. This app must be AI-native and AI must be omnipresent, so each conversation may be a source of contents. How should we manage this? I think keeping all the chat history in the book is not nice. But keeping some summaries or rather have the AI to ask (with a button or just text) to add the new knowledge into the notebook could be an option. I think AI should be intelligent enough to know when something that has been researched and that has got the user's attention should be stored in the notebook.
> About that, I'll see what you propose in next paragraphs, but I think AI should keep the Notebook ordered and in good shape so the user can find everything. Maybe a button "Organize Notebook" or even done automatically, by themes or whatever.
> Codex is only a way for the user to see what Libreto knows about the book. The user should be able to live without it, given Libreto helps with everything. But if we have it, it must be shown in a very useful way to the user. Showing the writer EVERYTHING we have about a character would be like including a lot of the book (dialogs, scenes...), which is not realistic, so maybe a summary of it or a nice "view" of the character would be useful. For example: "Lena starts as a secondary character, but she gains strength in chapters 3 and 4 [with links?] in the conversation with Kit. Then, she becomes the real main character when she shows everything she knows about the room (chapter 7)". That could be a few paragraphs linked summary to some key scenes or chapters. Also with relationship with other characters or  the places she visits (linked) or whatever that can be useful (links to Notebook research, for example). The idea is that the writer can have at a glance a view of all elements in the novel in a way that makes it useful. I mean, as a skeleton of it. The novel has all details filled with dialogs, descriptions, etc. Here only a summarized and understandable view of them is shown. It has nothing to do with the Notebook. It's rather what the book is about, but not a list of links but something simple and, above all, useful. Each character, place, etc. could have a different structure, not all the same. But that should be AI's work. Of course, this must be updated with text, so inverse links must be added somehow for the system to work. I don't know how our index will be or work, but it must allow this kind of things. Since Codex is read-only, the user can't modify things. If it says Lena is too weak at chapter 3 and the writer wants that she shows some strength by then, writing it here won't be possible, so links to that chapter must be added in the right places or the ability to add notes to the Notebook or even getting help from the AI. AI must be always accessible, so if the user sees Codex is read only but wants to change something, it must be possible to ask the AI (or Libreto) to add a note or to modify it in the text so the change is effective. Then, the text must be shown to be accepted or rejected or edited, for example. AI must be ALWAYS one click away.
> About clicks, a task I want you to do is a list of things the writer may need at some point. For example, asking for something about the book, adding a reference, going from the book to the Notebook to search for something, comparing two versions... I don't know, a long list of things that may be needed. Then, check how many clicks or keyboard taps are needed to get it. If they are more than 3, something is wrong. I know it's too early now to know how many clicks are needed to do any task, but just keep that on mind, because the easiness of our UX depends in part of that. The minimum number of movements must be achieved for every task and it must be visually clear where to find each of them. I don't want obscure hidden menus unless they are for things that are almost never used. Moving along the text, doing simple things, querying, whatever... must be very easy to do and to understand. You know, our basic rule for all the project use should be EASY, PREDICTABLE, USEFUL and INTUITIVE for everything.
> About the contents indexed, we must work a lot on it. I think I told you we may need a spec only for this. It must work and also be understandable, at least for me as a designer, not for the user. The user must feel it is magical that answers can be obtained so quickly and reliably. We'll need to work out timing too. AI answers are slow sometimes, so we need fast models for easy things or scripts for even easier things. I don't know if we need a model to evaluate what is easy and what not first.
> About research: I told you to add a browser into the app. Maybe it's not so useful. Right now, many people asks AI or even get AI results first when searching on Google, so research should be part of AI chats (although a browser could help too somehow, maybe open inside the app by the AI, to get text or images, for example). Even Codex could slightly benefit with AI and research. For example, the user may want to have a character or place a picture added to be more inspired. That could be a nice feature: I can imagine the police cars with the police line in a rainy night looking at a body. An image next to the text can help the writer "getting into the scene" and write better things. But again, where to show it? Our app space is not big.
> I was also thinking about tutorials. I imagine a user opening the app for the first time and getting a very quick (two minutes at most) tutorial to understand what Libreto is and its main differences with what the user expects from other text processors. For example, giving the writer a fake chapter with a couple of paragraphs and ask them to write the next one just to show how Codex changes with their writing. Or adding a quick note to the Notebook (should we have a floating button similar to Ask to be able to take a note anytime, anywhere?). So, in a very practical way, the user will know where everything useful is and how to use it and do it by practicing it (search, write, add notes..., of course, in their language). Then, at the end, a That's all notice and the possibility to continue with an advanced tutorial or to start writing a new book or importing one from Word. I even thought about a character (a Clippy one? Noooooo!), maybe the "prompter" (apuntador), who could be the AI or the tutorial helper, even with an image like the prompter box in a theater. But I don't want to make the app too childish. It's just an idea, having the AI being a prompter instead of "Ask", we can evaluate it later.
> Tutorials could teach the Notebook like this: "You write a book, but we all know the book is just the result. You have much more than that. That's why you have the Notebook, a place to store...". The user must understand the tooling available and how it is used and WHY. If some tool is not useful to most of writers, then we don't want it. We may change a little the way to work for new users, but it must pay, they must think: "Now I have a toolbox at hand! How could I live without it before?". That intuitive must be our tools. The user must need them and make use of them.

> [!NOTE]
> **Review note** on _“Question 1. Is this the model: Book, Notebook, Codex; one kind of note with About, Wher…”_
>
> Yes. The About, Where and To do are to be best defined, maybe only something internal, but it's OK. It must be indexed just as the book, so Libreto can access that info whenever needed and propose solutions, ideas, etc.
> Libreto internals must work as a very well designed engine, which can read, write, modify, detect changes, etc. in a seamlessly way for the user. Maybe sometimes it may notice the user about a detected change...

> [!NOTE]
> **Review note** on _“The Codex is read-only. To change what it says, change the book, or tell Libreto "this …”_
>
> As I told you, we should allow the user to add a note or talk to AI when reading the Codex, because it is read-only and we must allow the user to change something that is not expected.

> [!NOTE]
> **Review note** on _“Open points. One list holds everything pending: the writer's to-do notes, what Libreto …”_
>
> Ok, that's the to-do place. That's why it's so important the background of the app. It must have a lot of info available and a lot of ways to use it (and actually use it proactively).  I can imagine Libreto working all the time (without overloading the CPU or memory), organizing info each time something changes, keeping track of what was said before a text was replaced, etc. All that info must be accessible to Libreto and the AI.
> This is another very important part of the app: we need to have a harness for the AI, instructions for each process, that are always accessible as context and read only when needed (as with claude-arsenal skills), but we can't make the AI read everything on each new query or chat. I mean, it can't start reading all files from scratch each time or it will be too slow doing calls only for short questions. So the context must be kept alive but short at the same time. Only what is needed is added to the context. If something else is needed, then, asking the Codex or index is the way to answer.
> About the Codex name, I like it more than Bible, but of course, OpenAI tool is too powerful right now to try to get its name. We can think of other names.

> [!NOTE]
> **Review note** on _“So the S25 case ("in chapter 10 Lena does something, but I am not writing chapter 10 ye…”_
>
> Should we add a button on those notes like "Let Libreto manage it"? Or better Libreto is expected to manage it?
> "The Brief becomes the first page of the Notebook". What exactly a page is in this context?

> [!NOTE]
> **Review note** on _“To do: the note is a wish or a task, open until it is done.”_
>
> If a note is a wish or not, it must be evaluated, and the AI must have a list of all of them and maybe create notes in the book or similar (AI-authored) to notice the writer. They must be automatically updated if it's clear the user solved them on their own.
> Maybe a place of unsolved things can be accessible to the writer too.

> [!NOTE]
> **Review note** on _“Capture. One key from anywhere opens a one-line box, "Jot". The note is saved at once i…”_
>
> We need to design how automatic Libreto is sorting info.

## §2 The names

- **Codex.** It is not ours: Novelcrafter builds its whole product around a "Codex"
  with the same meaning, and OpenAI uses the word for several coding products. Its
  meaning for writers is therefore already the one we want, which helps new users; it
  does not set us apart. Alternatives: Story Bible (the standard term in the trade),
  Cast & World (fiction only), Compendium.
- **Notebook.** Alternatives: Notes, Workshop, Desk. Dabble also calls its notes area
  "Notebook".
- **Jot** for quick capture. Alternatives: Quick note, Scratchpad (Scrivener's word).
- **Open points.** Alternatives: To do, Pending, Loose ends.
- **The right panel.** Alternatives: Side panel, Inspector (Scrivener's word),
  Companion.

**Question 2.** Which names? My picks: Codex (kept, knowing it is shared), Notebook,
Quick note, Open points, Side panel.

> [!NOTE]
> **Review note** on _“Jot for quick capture. Alternatives: Quick note, Scratchpad (Scrivener's word).”_
>
> We need to see how it translates, but Jot sounds good.

> [!NOTE]
> **Review note** on _“The right panel. Alternatives: Side panel, Inspector (Scrivener's word), Companion.”_
>
> Inspector sounds good, if it behaves always as an inspector.

> [!NOTE]
> **Review note** on _“Notebook. Alternatives: Notes, Workshop, Desk. Dabble also calls its notes area "Notebo…”_
>
> Notebook is OK.

> [!NOTE]
> **Review note** on _“Open points. Alternatives: To do, Pending, Loose ends.”_
>
> Not sure about this one. Pending could be good.

> [!NOTE]
> **Review note** on _“Codex. It is not ours: Novelcrafter builds its whole product around a "Codex" with the …”_
>
> I like Codex, but it may be confusing if adding OpenAI as a provider.
> By the way, off-topic, do we have "code" style in the book?

## §3 The levels of the window

**Problem.** In draft 8 the switch Text · Board · Pages sits at the top center and looks
like the first level, while Book · Codex · Research sits in the Navigator. Your notes on
S07, S31 and S47 are right: the three places are the first level, and the views belong
to the Book only.

**Proposal.**

1. **First level, top left of the window:** Book · Notebook · Codex. It changes the
   Navigator's list and what opens in the center.
2. **Second level, on the document:** Text · Board, shown only when the Book is open.
3. **Pages leaves the views.** Laying out and exporting the book becomes its own
   full-window workspace, "Design & export", with a header and a Back button, opened
   from File or from a button. It is a step of the work, not a way to look at the text.
4. **Three kinds of surface, no others.** The main window; a full-window workspace with
   its own header and Back (Design & export, History, Statistics, Settings), which
   hides the main window's switches; and a small dialog over a dimmed window. This
   answers the notes on S29 and S36 about sheets that still showed Text, Board, Pages.
5. **The side panel has three fixed tabs: Notes · Look up · Ask.** Notes shows the notes
   and open points of what is open (it replaces the Review margin). Look up shows a
   Codex entry or a Notebook page beside the text, with its own back arrow. Ask is the
   conversation, with a list of earlier ones. A name clicked in a chat answer opens in
   Look up and the conversation stays in Ask, so nothing replaces anything.
   Alt+← and Alt+→ move only the main page.
6. **Split view is a real second editor.** A Split button divides the center into two
   editors that both edit: the same book twice, or the book and a Notebook page. Look up
   stays for a quick read, with an "Open in split" button.

**Alternative.** Keep Pages as a third view of the Book, and hide the first-level switch
while it is open.

**Question 3.** Are these the levels, with Pages moved out to Design & export and the
side panel as three tabs?

> [!NOTE]
> **Review note** on _“Second level, on the document: Text · Board, shown only when the Book is open.”_
>
> Word shows views at the bottom bar, I think. But I'm afraid they are too hidden.

> [!NOTE]
> **Review note** on _“Pages leaves the views. Laying out and exporting the book becomes its own full-window w…”_
>
> Yes, that's the idea. Having it as a view was for writers that wanted to know which page they are in, but I think at this point we need to "educate" the writer to work with chapters, scenes, etc. (that should be in the first tutorial as a different way of work).

> [!NOTE]
> **Review note** on _“The side panel has three fixed tabs: Notes · Look up · Ask. Notes shows the notes and o…”_
>
> That is the part that we must rethink. I don't like tabs, especially for chat. AI must be everywhere and accessible at any point of the app. Even when looking a note or open point or a Codex or Notebook entry, we must be able to ask the AI, so it can't be a tab hidden when the other ones are open. What about a chat box floating that can be moved? I'm not sure about that. It could be automatically moved to show different parts (the book, the side panel). But I don't want it to not have a usual place.

> [!NOTE]
> **Review note** on _“Three kinds of surface, no others. The main window; a full-window workspace with its ow…”_
>
> I like it. I need to see what the small dialog means. We need an (internal) word for the "full-window workspace".

> [!NOTE]
> **Review note** on _“Split view is a real second editor. A Split button divides the center into two editors …”_
>
> I don't understand where it is used.

## §4 The AI: how it connects, what it does, what it costs

### 4a. Connection

What is true today (December 2026, checked on the web):

| Way | Chat inside Libreto | Uses the Claude subscription | Standing |
|---|---|---|---|
| Libreto as a connector (MCP) in Claude Desktop | No, the chat is in Claude | Yes | Clearly allowed |
| Libreto drives the Claude Code the user installed and signed in to (the Agent Client Protocol, as Zed and an Obsidian plugin do) | Yes | Yes | Gray: Anthropic's developer terms say third parties need approval; its help page says third-party use draws from the subscription; billing rules changed three times in 2026 |
| API key | Yes | No (some higher plans are reported to include API credit; not confirmed on Anthropic's own pages) | Allowed |
| Local model (Ollama) | Yes | Not needed | Allowed; good enough to find names, weak for judgement |
| Libreto's own "Log in with Claude" | n/a | n/a | Forbidden |

Conversations held in Libreto are stored in the project. They do not appear in Claude
Desktop, and Claude Desktop's chats do not appear in Libreto; no supported way exists.

**Proposal.** Ask talks to a "provider" and never handles a password or a token.
Version 1 ships four providers: an agent the user already installed (Claude Code first,
others later), an API key, a local model, and none. "Connect Claude" stays for writers
who prefer to talk in Claude Desktop. Before release we ask Anthropic in writing about
the agent route. With no AI, Ask still finds and runs commands, and the "Start from an
idea" card says "Connect an AI first".

**Question 4a.** Do we build Ask on the agent route, knowing it is gray until Anthropic
answers, with the API key and local model as the safe routes?

> [!NOTE]
> **Review note** · 4a. Connection
>
> Let's try it. We need to test it, of course.

> [!NOTE]
> **Review note** on _“Proposal. Ask talks to a "provider" and never handles a password or a token. Version 1 …”_
>
> We'll see... About "with no AI, Ask still...", we need AI to create the first index, right?

> [!NOTE]
> **Review note** on _“Way Chat inside Libreto Uses the Claude subscription Standing Libreto as a connector (M…”_
>
> I'd like to better understand the second option (Zed and Obsidian). But it is Claude Code instead of regular Claude? Is this a problem?
> We need to look at other alternatives. I think you told me that OpenAI allows the use of subscriptions.
> Also, we need to stay updated in case it is allowed at some point by Anthropic.

### 4b. What the AI does

Six jobs: answer in Ask; research and save to the Notebook; act as editor (findings go
to Open points); propose changes to the text; file captured notes; fill the Codex with
facts.

Whatever the job, the result is one of three things the writer already knows: **an
answer in Ask, a note, or a suggestion in the text.** Nothing else.

**One suggestion, any size.** A suggestion is a stretch of text, its replacement and
who it is from (spelling, the AI, a reader). It shows in the text: old words struck
through, new words tinted, a small ✓ ✗. Typing inside it edits it. A whole new scene is
the same thing with nothing struck through: a tinted block with one ✓ ✗, and the writer
can also accept it and then cut. "Accept all from Marta" works per source. If the
writer changes the text underneath, the suggestion moves with it or is marked "out of
date"; it is never applied silently. This replaces rounds, drafts accepted whole, and
the separate treatment of agents (your notes on S17, S19, S38, S39).

**From chat to knowledge.** Every answer has "Save to Notebook". "Note that Lena hates
rain" is obeyed at once. Things the writer decided in passing are offered as one line
under the answer ("Keep as notes: 2"), never saved in silence.

> [!NOTE]
> **Review note** on _“Whatever the job, the result is one of three things the writer already knows: an answer…”_
>
> Not sure only that, but it's a beginning.

> [!NOTE]
> **Review note** on _“Six jobs: answer in Ask; research and save to the Notebook; act as editor (findings go …”_
>
> I understand Codex as a view of the Index, as I explained before. The Index is the heart of the app.

> [!NOTE]
> **Review note** on _“From chat to knowledge. Every answer has "Save to Notebook". "Note that Lena hates rain…”_
>
> Info moving must be intuitive. Even having to ask "Note that..." can be excessive. It should be done even without asking, if part of a conversation. Our harness must understand that. We'll dedicate some session(s) to define that harness as a module of the app. Every possible instruction and prohibition must be clearly defined.

> [!NOTE]
> **Review note** on _“One suggestion, any size. A suggestion is a stretch of text, its replacement and who it…”_
>
> When something is blue with Accept or Reject and the user edits the text, should both buttons disappear? Unless the text is deleted and it  becomes the original one, when it gets blue again with both buttons?

### 4c. When it works, and the tokens

- **Always, free, no AI:** names and appearances, word counts, typography rules,
  reminders of to-do notes where their names appear.
- **AI passes, only on text changed since the last pass:** new facts for the Codex,
  filing of unsorted notes, checks of open wishes against the scenes that mention them.
- **When a pass runs:** at the start of a session and on "Check now". Not while typing.
- A monthly budget is shown, and a pass says what it will cost before it runs when it
  is large.

**Question 4b.** Three outputs only (answer, note, suggestion), one suggestion for any
size, and passes at session start and on demand: agreed? Or do you want passes to run
continuously in the background within a budget?

> [!NOTE]
> **Review note** on _“When a pass runs: at the start of a session and on "Check now". Not while typing.”_
>
> Yes, but... that makes it less useful. At least, scripts should be preparing things for the next run.

> [!NOTE]
> **Review note** on _“Question 4b. Three outputs only (answer, note, suggestion), one suggestion for any size…”_
>
> I'd like something more continuous or hybrid.

> [!NOTE]
> **Review note** on _“AI passes, only on text changed since the last pass: new facts for the Codex, filing of…”_
>
> What about a continuous wor behind?

### 4d. A browser inside Libreto

No writing app surveyed has an embedded browser that users like, and Scrivener's web
import has broken for years. Proposal for version 1: no browser. Instead the AI
researches in Ask (with web search where the provider has it) and "Save to Notebook"
keeps the text with its source; a pasted link saves the page's title and text; files
and pictures are dropped in. A browser extension that clips to the Notebook can come
later.

**Question 4d.** No embedded browser in version 1: agreed?

> [!NOTE]
> **Review note** on _“Question 4d. No embedded browser in version 1: agreed?”_
>
> Ok.

## §5 Review, made smaller

With section 4b, Review is two things only: suggestions in the text, and the Open
points list in the Notes tab. No rounds. One filter, by source, single choice. Clicking
an item in the list shows its passage in the text beside it.

A reader's copy is imported into suggestions and notes from that reader, always against
today's text. What cannot be placed is listed as "out of date" with the old passage
shown. Versions are never compared inside Review; that is History's job.

Messages stay until the writer closes them, and closed ones are kept in History ▸ Today.

**Question 5.** Agreed?

> [!NOTE]
> **Review note** · §5 Review, made smaller
>
> Not sure. A review round was a good idea. We need to recover that somehow. But how to filter which things are reviewed (other people, AI, own...)? Once a reviewer document is added to the book (making it grow), can it be removed from it later? It could be added by error, and it gets the doc dirty. There should be a place to find which reviews have been added to the book.

## §6 History and the file

- **Storage.** A full copy of each changed scene per save point, not chains of
  differences. Text is small, and one damaged file then cannot break later versions.
  Differences are computed when shown: paragraphs are matched by a hidden identity, so a
  moved paragraph is seen as moved, and words are compared inside each.
- **How many.** As Time Machine does: every few minutes for a day, daily for a month,
  weekly after that; named versions are kept forever. Libreto proposes a named version
  before a large change.
- **Restore.** Per change: take the old, keep the new, or edit. "Done" keeps what you
  did on that screen and leaves the rest as it is today.
- **Deleted text.** History's search finds it without AI; Ask can do the same search and
  put it back as a suggestion.
- **After a crash.** One message, "Restored your work up to 14:32", never a list of
  files.
- **The file.** The project stays a folder while you work. "Send as one file" writes a
  `.libreto` file (the folder zipped), with or without history, which opens with a
  double click. Working directly inside a zipped file is where other apps lose data.

**Question 6.** Agreed? In particular, folder to work and one file to send.

> [!NOTE]
> **Review note** on _“How many. As Time Machine does: every few minutes for a day, daily for a month, weekly …”_
>
> How much can it grow?

> [!NOTE]
> **Review note** on _“The file. The project stays a folder while you work. "Send as one file" writes a .libre…”_
>
> Hmm... Ok. But if we work in a folder, does it makes sense a .libreto file? What happens if we open a .libreto file in a place where we have or not the same project in a folder? We need to think about it a lot.

## §7 Styles in three layers

One sentence to explain it: **you mark what the text is; a theme decides how it looks;
there is one theme for the screen and one for each output.**

- A style (Thought, Letter, Emphasis) belongs to the book and has only a name, a kind
  (paragraph or a few words) and a key.
- The writing look (your font and size, calm colors) belongs to the app and to you.
- The looks for Print, Manuscript and Ebook belong to the book and are edited in Design
  & export, where a sample chapter is shown when the book has none.
- The New style dialog shows the writing look and says so. No per-paragraph overrides.

**Question 7.** Agreed?

> [!NOTE]
> **Review note** on _“Question 7. Agreed?”_
>
> Maybe. Not sure if all is managed. App, book, all books?

## §8 Two settings windows

- **Settings** (the app, every book): appearance, accessibility, keys, AI connection.
- **Book settings** (this book): details, language and typography, goals, styles, what
  the AI may do in this book.

Each has its own Reset and its own search. Goals are off until the writer sets one.

**Question 8.** Agreed?

> [!NOTE]
> **Review note** on _“Settings (the app, every book): appearance, accessibility, keys, AI connection.”_
>
> Oh, much better.

> [!NOTE]
> **Review note** on _“Question 8. Agreed?”_
>
> Yep, but I need to see how it works.

## §9 A series

Novelcrafter shares a codex across the books of a series. Proposal: version 1 is one
book per project, and the file layout is made ready so a later version can open a
series whose books share the Notebook and the Codex.

**Question 9.** Later, or needed in version 1?

> [!NOTE]
> **Review note** on _“Question 9. Later, or needed in version 1?”_
>
> Later.

## §10 Rules for the whole app

Taken from repeated notes; listed so they become rules rather than fixes.

1. Undo and Redo buttons come back, at the left of the toolbar, apart from Back and
   Forward.
2. Keys are shown in tooltips and in the Keys list, never painted on buttons.
3. One set of controls everywhere (menus, switches, check boxes); nothing is invented
   for one screen.
4. Things appear and leave with a short fade. Nothing leaves by a timer or because you
   typed.
5. Every correction of the interface updates Help in the same change.
6. Typing help per language without AI (`<<` gives «, `--` gives —), and a "Tidy up"
   pass that fixes safe things silently (double spaces, spaces before a comma) and asks
   for the rest (straight quotes to « », hyphens to dialogue dashes).
7. Spelling without AI is built in. Grammar without AI is an optional download
   (LanguageTool, which covers Spanish); deeper checks need the AI.
8. The AI share of the book is a record the writer declares. It cannot be made proof,
   and Libreto says so.

**Question 10.** Any rule to change or add?

> [!NOTE]
> **Review note** on _“Keys are shown in tooltips and in the Keys list, never painted on buttons.”_
>
> OK.

> [!NOTE]
> **Review note** on _“Things appear and leave with a short fade. Nothing leaves by a timer or because you typed.”_
>
> But when clicking on a X? Otherwise, we would be talking of a timer.

> [!NOTE]
> **Review note** on _“One set of controls everywhere (menus, switches, check boxes); nothing is invented for …”_
>
> Right.

> [!NOTE]
> **Review note** on _“The AI share of the book is a record the writer declares. It cannot be made proof, and …”_
>
> Ok.

> [!NOTE]
> **Review note** on _“Spelling without AI is built in. Grammar without AI is an optional download (LanguageTo…”_
>
> Yes. But don't focus only in Spanish, it should be able to manage other languages too.

> [!NOTE]
> **Review note** on _“Typing help per language without AI (<< gives «, -- gives —), and a "Tidy up" pass that…”_
>
> Yes, perfect. Where the tidy up button will be? It's not a first need thing, so it can be a little hidden and automatically passed (or asked to) before exporting the book.
> About this, we need to think about which things are really needed the most and have shortcuts for them in the main screen, while the ones that are not used should be more hidden but accessible. Let's do a full check to see if we are breaking this new rule of UX.

> [!NOTE]
> **Review note** on _“Every correction of the interface updates Help in the same change.”_
>
> Yes, we need to keep all updated.

> [!NOTE]
> **Review note** on _“Undo and Redo buttons come back, at the left of the toolbar, apart from Back and Forward.”_
>
> Yes.

## §11 Waits for the screens

Front and back matter (typed parts in the usual order for the book's language), contest
export (pseudonym or motto, sealed-envelope page, no personal data in the file), lists
and pictures in the text, Word round trip, import from other formats, statistics with
typical lengths, tips and tutorials, window widths, and every per-screen note. They are
all recorded and none changes the foundations above.

> [!NOTE]
> **Review note** · §11 Waits for the screens
>
> OK. Other questions:
> - The app must be updatable, so it must be designed in a way that everything is additional when possible, not breaking users' books and allowing to grow with new versions (which should grow as 0.1.0 to 0.1.1 when possible, not big leaps) It must be well-thought from the beginning.
