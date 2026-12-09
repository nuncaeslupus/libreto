# Libreto core d9 r3 — Specification

> Reviewed copy of the specification: the document as reviewed, with 23 notes under the sections they are about. Generated 2026-12-09. The annotatable version is [`libreto-core-rethink-d9-r3-v1-2026-12-09-1625-reviewed.html`](libreto-core-rethink-d9-r3-v1-2026-12-09-1625-reviewed.html).

## Preamble & scope

**Status**: draft for discussion

This page answers the 32 notes on round 2. Part A lists what round 2 settled. Part B
answers the notes that asked something, grouped by subject; most end in a rule and need
no reply unless you disagree. Part C holds the five questions that still need you.

## Part A. Settled in round 2

1. The Index works in three layers (plain code, small model, large model). Libreto may
   offer a local model when the computer can run it.
2. An entry is a portrait with links, not a list of mentions.
3. Notes look after themselves: Libreto acts, says so in one line, Undo is there.
4. The AI is called the Prompter. It sits at the foot of the text (details in B3).
5. Connection order: Sign in with ChatGPT, then Claude through Claude Code marked
   experimental, then a local model, then pay-per-use.
6. Reviews are things you can list, hide and remove. The one-file copy never replaces a
   book. Style ownership as in the table, corrected in B8.
7. Draft 9 shows **all** screens. Each starts with a paragraph "What changed", before
   the description.
8. Order of work: the Index specification first, then draft 9, then the harness.

## Part B. Answers

### B1. The Index

**What is the writer's and what is derived.** This is the rule that answers three of
your notes at once.

| The writer's, kept in the book's files | Derived, can be rebuilt at any time |
|---|---|
| The text | Mentions and counts |
| Notes, with their to-do state | Facts and summaries |
| The list of confirmed names: name, aliases, type, picture | Portraits |
| Decisions: "this is not Lena", a finding dismissed, a wish marked done | Findings not yet seen |
| Reviews and their open points | |

- **A new version of the Index changes nothing of the writer's.** Notes and to-dos are
  not in the Index. Decisions are kept by the writer's side and applied again after any
  rebuild, so a dismissed finding does not come back.
- **The picture of an entry** belongs to the confirmed name, not to the derived page. If
  every mention of a character is deleted, the name moves to "No longer in the book"
  with its picture, and returns intact if the character is written again. The Notebook
  does not copy the cast.

**Growing with the book gives the same Index as a full pass.** Both run the same step
on one scene at a time, and a scene's result depends only on its text. A second step
joins names across scenes and builds the summaries above. A full pass is that same
step run over every scene. The specification will carry this as a test: build a book
scene by scene, build it in one pass, and compare.

**What is refreshed when.** You asked for the list of things that update. First version,
to be completed in the specification:

| Thing | Refreshed when |
|---|---|
| Search, mentions, counts | A second after typing stops |
| A scene's facts and summary | On leaving the scene, if it changed |
| Chapter and book summaries | When a scene summary under them changes |
| A portrait | When a scene it rests on changes, or a new scene gives the entry a new fact |
| Possible contradictions | When a new fact meets an old one about the same thing |
| A wish | When a changed scene mentions what the wish is about |
| Filing of a note | When the note is written or edited |

**Contradictions.** Agreed: they are found because every fact is stored in a form that
can be compared, as in literary-critic. To reuse what was learned there, this project
needs that repository added in Project settings; it is not visible from here.

**Speed.** Looking things up in the Index takes milliseconds; the slow part is each
round trip to the model. So before the first call, Libreto itself attaches what the
question will need (the entries named in it, the summary of the scene you are in), and
most questions are answered in one call. The answer is shown as it is written.

**Which model.** The rules do not read the words of the question, so they do not depend
on the language: they look at what the question touches (one entry, or many chapters)
and how much material was found. The small model does not judge itself first, which
would cost a call each time; it answers, and may hand over to the large one when it
cannot.

**One conversation.** See C2.

> [!NOTE]
> **Review note** on _“Which model. The rules do not read the words of the question, so they do not depend on …”_
>
> Ok. Libreto must be prepared for any question at any moment with all the needed context to be passed. Let's make it efficient, but also complete. If we need to change the prepared context only because the user moved the cursor to the next paragraph, let's do it (well, let's first evaluate if that makes sense when designing the system).

> [!NOTE]
> **Review note** on _“Thing Refreshed when Search, mentions, counts A second after typing stops A scene's fac…”_
>
> How can a script know if a new character Alberta is a person, a place, an object...? Or a word without capitals?
> So we need to do a lot of checks continuously about facts, notes, chapters, scenes, counts, wishes... Will it be cheap to maintain?

> [!NOTE]
> **Review note** on _“Contradictions. Agreed: they are found because every fact is stored in a form that can …”_
>
> I don't want to reuse that and I want to make it clear. If there are good ideas there, use them, but we are designing a new, more sophisticated module. We need to decide the shape of this index and how it works. It is already added.

> [!NOTE]
> **Review note** on _“Growing with the book gives the same Index as a full pass. Both run the same step on on…”_
>
> Ok, I said it because deleting or modifying something could make some small changes to the index than maybe a full pass would do differently, as if incremental changes could make the index "dirtier", with lots of smaller things than a clean pass.

> [!NOTE]
> **Review note** on _“The picture of an entry belongs to the confirmed name, not to the derived page. If ever…”_
>
> I'm thinking... What about secondary characters? There can be many of them? Can they be looked for but maybe not shown in Codex navigator?

### B2. The entry page

- Sections can be opened for more: the entry's own timeline in the story, its growth
  chapter by chapter, its history (the golden cross: forged in 1483, buried, found in
  the nineteenth century, each with its link).
- **"Worth a look"** at the foot of a portrait: what the Prompter notices is missing or
  thin ("Kit has a good and a bad side on the page; Lena only a good one"), each with
  three ways on: the place in the book, a note, or ask the Prompter. These are findings,
  so they also appear in Pending and can be dismissed for good.
- The name: see C1.

> [!NOTE]
> **Review note** on _“"Worth a look" at the foot of a portrait: what the Prompter notices is missing or thin …”_
>
> Ok, I like the idea that pending can have short titles that the user can dismiss. But how to make sure Libreto won't insist on them?
> For example, "Lena needs a closer relationship with Kit" that then is explained inside: "Lena goes from zero knowledge of Kit to be his best friend...". If the user sees the title and doesn't want to add that because it is OK as it is, a quick dismiss can make it disappear. But if Libreto insists in the future after reading some chapters again, that may bother the writer.

### B3. The Prompter's bar, Jot, and the selection

- **Enter always asks.** The bar has one field and no second button.
- **Height.** Folded, the bar is one line. The conversation rises from it as a sheet
  whose height you drag, that can be made small again with one key, and that remembers
  its size. The text scrolls behind it and the line you are writing is never covered:
  the page moves up to keep it in view.
- **Jot is separate, and it is the same act as a margin note.** One button, "Note", in
  the toolbar, and one key. It opens a small box with a line that says what the note is
  about, filled in from where you are: "this passage" when words are selected, "this
  scene" when you are in one, "the book" otherwise. The writer can change it or ignore
  it. So there is one way to write a note, not two that might be confused.
- **Selecting text** shows a small bar with five things: Italic, Bold, Style, Note, Ask.
- **The Prompter can show things in the Inspector.** When its answer rests on an entry
  or a note, it opens it there with the passage highlighted. It does this only for
  what the answer cites, and never replaces something the writer pinned.
- **Split** divides the center only. The Inspector stays if the window is wide enough;
  otherwise it folds and comes back when Split closes.
- **Words in other languages.** The button stays a verb ("Ask", *Preguntar*); the
  Prompter is who answers (*el Apuntador*). A Jot in Spanish is *nota rápida*, not
  *apunte*, so the two do not mix. Every text of the interface is stored with a line
  saying what it is for, and is translated by that intention, not word for word.

> [!NOTE]
> **Review note** on _“Words in other languages. The button stays a verb ("Ask", Preguntar); the Prompter is w…”_
>
> Yes, and buttons have a hover on them. The Jot button (if we keep it) should show "Nota rápida" in Spanish.

> [!NOTE]
> **Review note** on _“Jot is separate, and it is the same act as a margin note. One button, "Note", in the to…”_
>
> But do we keep the button to add a note to a paragraph? I think that's OK. Jot should be for more generic notes, just ideas that may not have any relationship with current paragraph or scene or even selected text. I know it may be confusing, having just a button that does something very similar to the paragraph ones.

> [!NOTE]
> **Review note** on _“Selecting text shows a small bar with five things: Italic, Bold, Style, Note, Ask.”_
>
> Does this bar covers above or below line text? Let's try to make it clean.

> [!NOTE]
> **Review note** on _“The Prompter can show things in the Inspector. When its answer rests on an entry or a n…”_
>
> Back in the Inspector can go back to where it was (in case it was open). Anyway, only one inspector item should be shown by conversation turn or it will open a lot of things. Links in the answer can have "Show in inspector" or "Show in text" or similar. Links and buttons must be part of the general flow in conversations, just like literary-critic did.

> [!NOTE]
> **Review note** on _“Split divides the center only. The Inspector stays if the window is wide enough; otherw…”_
>
> Hmm... Then the center only or the center + the Inspector?

### B4. Notes on disk, and their link to a conversation

A note is one plain file in the Notebook's folder, with its title and text and a few
lines of data at the top; a theme is a folder; pictures sit beside. This is how Research
was stored before. A note taken from a conversation keeps the lines it came from inside
itself, so deleting the conversation loses nothing: the note only loses its "see the
conversation" link.

### B5. Other AIs, and setting them up

- **Gemini:** Google does not allow apps to use a personal Gemini subscription. It works
  with a pay-per-use key or through OpenRouter.
- **Grok:** several apps now offer a sign-in with a Grok subscription. It looks
  possible; its terms are not checked yet and go into the technical test.
- **Everything else** (Mistral and others): pay-per-use, through OpenRouter or a key.
- **One "Set up the AI" assistant** does all of it: the writer picks a way, Libreto
  downloads what is needed with a progress bar (Claude Code, a local model), opens the
  browser to sign in, and checks that it works. No terminal at any point.

### B6. A suggestion left half done

- An edited suggestion is closed for you when you leave the scene: it counts as Keep,
  because it is already your text.
- An untouched suggestion never closes by itself. It stays in Pending, and the card at
  the start of a session says how many are waiting and since when.
- Any paragraph can show its own history from the right-click menu: "Suggested by the
  Prompter on 3 Dec, edited by you, kept." So months later you can still see what
  happened there.

> [!NOTE]
> **Review note** on _“Any paragraph can show its own history from the right-click menu: "Suggested by the Pro…”_
>
> Good the right-click menu having that. How does it relate to versions, history...? The story of a paragraph is a good thing.

### B7. Comments, suggested changes, and changes

Three different things:

| Thing | What it is | Where it lives |
|---|---|---|
| A comment | Words from someone about a passage | A note, in Pending |
| A suggested change | A proposed replacement, not yet in the text | A suggestion in the text, in Pending |
| A change | Text that was actually changed, by anyone | History only |

A review groups the comments and suggested changes of one reader. Removing a review
removes those two; changes already made stay, and History can undo them.

> [!NOTE]
> **Review note** on _“Thing What it is Where it lives A comment Words from someone about a passage A note, in…”_
>
> I meant if, for example, Marta gives you a corrected copy that not only contains comments or notes but she also edited some text (maybe orthography or whatever). Are they shown differently to notes?

### B8. Styles, corrected

Your note found a gap, and the table of round 2 was wrong on one point. Corrected:

- **The app owns** only the general look for writing: typeface, size, colors, spacing.
- **The book owns** each style and how it differs while you write (italic, indented,
  small capitals), together with its looks for Print, Manuscript and Ebook.

So a new style is seen at once by every app that opens the book.

**Add a style** offers a list of ready-made ones (Code, Letter, Message, Poem, Sign,
Quotation, Thought) and "New style" below. A novel about a programmer adds Code in two
steps.

> [!NOTE]
> **Review note** · B8. Styles, corrected
>
> Yes, but it is still confusing. What belongs to how the book is shown, what you say "the app", and what to styles created or edited by the user? How to keep styles for new books or how to reuse styles from other books? I think we are entering that dark world of saving templates of styles, reusing them... I don't like it, you never know where they are stored or if they will disappear when uninstalling. It needs a rethink.

### B9. The one-file copy and space

- **Identity.** Each book carries its own identity inside its files, so it does not
  depend on what Libreto remembers. A reinstalled Libreto only loses its list of recent
  books. When a copy is opened, Libreto compares its identity with the recent books and
  with the folder chosen.
- **Same folder.** Libreto refuses to unpack a copy into a folder that already holds a
  book, says why, and proposes another folder.
- **Free up space** is also offered when history passes a size set in Book settings
  (default 500 MB).

> [!NOTE]
> **Review note** on _“Free up space is also offered when history passes a size set in Book settings (default …”_
>
> Isn't a 500 MB book too much?

> [!NOTE]
> **Review note** on _“Identity. Each book carries its own identity inside its files, so it does not depend on…”_
>
> What happens with new Libreto versions? Are index and other things updated?

### B10. Rules of use

You asked for the rules of the trade. These twelve become the checklist every screen of
draft 9 is judged against, beside the count of steps (two where possible, three at
most).

1. Show what is happening: every action gets an answer within a moment.
2. Use the writer's words, never the program's.
3. Undo instead of "Are you sure?", except for what cannot be undone.
4. The same thing looks and works the same everywhere.
5. Make mistakes hard to make, rather than explaining them afterwards.
6. Show the choices; do not make the writer remember them.
7. Frequent things are near and large; rare things are in menus.
8. Fewer choices at each moment; more appear only when asked for.
9. Work as other programs do unless there is a strong reason not to.
10. Nothing on screen that is not needed now.
11. An error message says what happened and what to do next.
12. Everything works with the keyboard, reads well when enlarged, and never depends on
    color alone.

## Part C. Questions

### C1. The name that replaces "Codex"

| English | Spanish | Why | Against |
|---|---|---|---|
| **Canon** | Canon | In stories, "canon" is exactly what is true in the work, as against plans and ideas. Short, the same word in many languages | Also a camera brand and a church word |
| **Dossier** | Dosier | The file of what is known about someone or something; the same word in most European languages; suits "Lena's dossier" | Sounds like police or office work |
| **Compendium** | Compendio | Close in feel to Codex | Long, bookish |
| **Lexicon** | Léxico | Short, close in feel to Codex | Means vocabulary, which is not what it holds |
| **Almanac** | Almanaque | Friendly | Suggests dates and weather |

A quick search found no writing program using Canon or Dossier for this; that needs a
proper check before it is final.

**Question C1.** Canon, Dossier, or keep looking?

> [!NOTE]
> **Review note** · C1. The name that replaces "Codex"
>
> Canon.

### C2. What a conversation is

Proposal: **one conversation per book, which never has to be opened or closed.** It is
the third thread of the work, beside the Book and the Notebook.

- You type in the bar and it continues where you left it, today or in a month.
- Libreto keeps it light without the writer doing anything: older parts are folded into
  a summary, and what mattered is already in the Notebook.
- "New subject" starts clean when you want to, and Libreto also starts one by itself
  after a long pause. Earlier subjects are listed by date and title and can be searched.
- A long job ("review chapter 3") does not occupy the conversation: it runs apart, shows
  as a small sign beside the bar, and its results arrive in Pending.

The model of a manager with threads, as in Claude Projects, does more, but it asks the
writer to understand it. This gives the same continuity with nothing to manage.

**Question C2.** One continuous conversation per book: agreed?

> [!NOTE]
> **Review note** on _“Question C2. One continuous conversation per book: agreed?”_
>
> Yes, I think so.

> [!NOTE]
> **Review note** on _“Libreto keeps it light without the writer doing anything: older parts are folded into a…”_
>
> How to manage it with, for example, Claude's own compaction?

> [!NOTE]
> **Review note** on _“A long job ("review chapter 3") does not occupy the conversation: it runs apart, shows …”_
>
> Hmm... Interesting, but I don't get it.

### C3. The Note button

**Question C3.** Is B3 right: Enter asks; one "Note" button in the toolbar and in the
selection bar; the same box for a margin note and a quick note?

> [!NOTE]
> **Review note** on _“Question C3. Is B3 right: Enter asks; one "Note" button in the toolbar and in the selec…”_
>
> What is the selection bar? I expected a floating button, but I explained pros and cons before.

### C4. The technical test

Without a paid ChatGPT account, the test can start with Claude through Claude Code and
with a local model, which cover the two riskiest parts (the sign-in without a terminal,
and whether a small model on a normal computer is good enough in Spanish). ChatGPT
would be tested later with one month of its plan or with a tester who has it.

**Question C4.** Start the test that way?

> [!NOTE]
> **Review note** on _“Question C4. Start the test that way?”_
>
> Yep.

### C5. The Index specification

It will be a document of its own, written as a specification with its data, its three
layers, the refresh table, the equal-result test, costs and limits, and reviewed by you
section by section.

**Question C5.** Shall it start now, in its own thread? And will you add
literary-critic to this project so its approach to facts can be reused?

> [!NOTE]
> **Review note** on _“Question C5. Shall it start now, in its own thread? And will you add literary-critic to…”_
>
> Yes.
