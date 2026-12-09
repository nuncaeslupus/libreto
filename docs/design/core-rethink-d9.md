# Libreto: core questions before draft 9

**Status**: draft for discussion

This page answers the 132 notes on the draft 8 screens at the level of the app's
foundations. It draws no screens. Each section states the problem the notes raise, a
proposal, the alternatives, and one question. Answer each question with a note; a short
"OK" is enough where you agree with the proposal.

Sections 1 to 4 decide the shape of the app. Sections 5 to 10 are smaller and mostly
need a yes. Section 11 lists what waits for the screens.

## 1. What the writer keeps besides the text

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

## 2. The names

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

## 3. The levels of the window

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

## 4. The AI: how it connects, what it does, what it costs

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

### 4d. A browser inside Libreto

No writing app surveyed has an embedded browser that users like, and Scrivener's web
import has broken for years. Proposal for version 1: no browser. Instead the AI
researches in Ask (with web search where the provider has it) and "Save to Notebook"
keeps the text with its source; a pasted link saves the page's title and text; files
and pictures are dropped in. A browser extension that clips to the Notebook can come
later.

**Question 4d.** No embedded browser in version 1: agreed?

## 5. Review, made smaller

With section 4b, Review is two things only: suggestions in the text, and the Open
points list in the Notes tab. No rounds. One filter, by source, single choice. Clicking
an item in the list shows its passage in the text beside it.

A reader's copy is imported into suggestions and notes from that reader, always against
today's text. What cannot be placed is listed as "out of date" with the old passage
shown. Versions are never compared inside Review; that is History's job.

Messages stay until the writer closes them, and closed ones are kept in History ▸ Today.

**Question 5.** Agreed?

## 6. History and the file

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

## 7. Styles in three layers

One sentence to explain it: **you mark what the text is; a theme decides how it looks;
there is one theme for the screen and one for each output.**

- A style (Thought, Letter, Emphasis) belongs to the book and has only a name, a kind
  (paragraph or a few words) and a key.
- The writing look (your font and size, calm colors) belongs to the app and to you.
- The looks for Print, Manuscript and Ebook belong to the book and are edited in Design
  & export, where a sample chapter is shown when the book has none.
- The New style dialog shows the writing look and says so. No per-paragraph overrides.

**Question 7.** Agreed?

## 8. Two settings windows

- **Settings** (the app, every book): appearance, accessibility, keys, AI connection.
- **Book settings** (this book): details, language and typography, goals, styles, what
  the AI may do in this book.

Each has its own Reset and its own search. Goals are off until the writer sets one.

**Question 8.** Agreed?

## 9. A series

Novelcrafter shares a codex across the books of a series. Proposal: version 1 is one
book per project, and the file layout is made ready so a later version can open a
series whose books share the Notebook and the Codex.

**Question 9.** Later, or needed in version 1?

## 10. Rules for the whole app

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

## 11. Waits for the screens

Front and back matter (typed parts in the usual order for the book's language), contest
export (pseudonym or motto, sealed-envelope page, no personal data in the file), lists
and pictures in the text, Word round trip, import from other formats, statistics with
typical lengths, tips and tutorials, window widths, and every per-screen note. They are
all recorded and none changes the foundations above.
