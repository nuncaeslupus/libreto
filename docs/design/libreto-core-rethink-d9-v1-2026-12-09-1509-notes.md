# Specification notes

_Exported 2026-12-09 · 44 notes._

> Send this file back to continue the review. Notes are embedded as data at the bottom
> so importing this file restores them in the reader.

## Core Rethink D9

**§1 What the writer keeps besides the text**  `SPEC §1`
> ¶ _“Place What it holds Who writes it Book The manuscript The writer Notebook Everything el…”_
>
> About "answers saved from the AI": I'm thinking about a conversation which includes some research. This app must be AI-native and AI must be omnipresent, so each conversation may be a source of contents. How should we manage this? I think keeping all the chat history in the book is not nice. But keeping some summaries or rather have the AI to ask (with a button or just text) to add the new knowledge into the notebook could be an option. I think AI should be intelligent enough to know when something that has been researched and that has got the user's attention should be stored in the notebook.
> About that, I'll see what you propose in next paragraphs, but I think AI should keep the Notebook ordered and in good shape so the user can find everything. Maybe a button "Organize Notebook" or even done automatically, by themes or whatever.
> Codex is only a way for the user to see what Libreto knows about the book. The user should be able to live without it, given Libreto helps with everything. But if we have it, it must be shown in a very useful way to the user. Showing the writer EVERYTHING we have about a character would be like including a lot of the book (dialogs, scenes...), which is not realistic, so maybe a summary of it or a nice "view" of the character would be useful. For example: "Lena starts as a secondary character, but she gains strength in chapters 3 and 4 [with links?] in the conversation with Kit. Then, she becomes the real main character when she shows everything she knows about the room (chapter 7)". That could be a few paragraphs linked summary to some key scenes or chapters. Also with relationship with other characters or  the places she visits (linked) or whatever that can be useful (links to Notebook research, for example). The idea is that the writer can have at a glance a view of all elements in the novel in a way that makes it useful. I mean, as a skeleton of it. The novel has all details filled with dialogs, descriptions, etc. Here only a summarized and understandable view of them is shown. It has nothing to do with the Notebook. It's rather what the book is about, but not a list of links but something simple and, above all, useful. Each character, place, etc. could have a different structure, not all the same. But that should be AI's work. Of course, this must be updated with text, so inverse links must be added somehow for the system to work. I don't know how our index will be or work, but it must allow this kind of things. Since Codex is read-only, the user can't modify things. If it says Lena is too weak at chapter 3 and the writer wants that she shows some strength by then, writing it here won't be possible, so links to that chapter must be added in the right places or the ability to add notes to the Notebook or even getting help from the AI. AI must be always accessible, so if the user sees Codex is read only but wants to change something, it must be possible to ask the AI (or Libreto) to add a note or to modify it in the text so the change is effective. Then, the text must be shown to be accepted or rejected or edited, for example. AI must be ALWAYS one click away.
> About clicks, a task I want you to do is a list of things the writer may need at some point. For example, asking for something about the book, adding a reference, going from the book to the Notebook to search for something, comparing two versions... I don't know, a long list of things that may be needed. Then, check how many clicks or keyboard taps are needed to get it. If they are more than 3, something is wrong. I know it's too early now to know how many clicks are needed to do any task, but just keep that on mind, because the easiness of our UX depends in part of that. The minimum number of movements must be achieved for every task and it must be visually clear where to find each of them. I don't want obscure hidden menus unless they are for things that are almost never used. Moving along the text, doing simple things, querying, whatever... must be very easy to do and to understand. You know, our basic rule for all the project use should be EASY, PREDICTABLE, USEFUL and INTUITIVE for everything.
> About the contents indexed, we must work a lot on it. I think I told you we may need a spec only for this. It must work and also be understandable, at least for me as a designer, not for the user. The user must feel it is magical that answers can be obtained so quickly and reliably. We'll need to work out timing too. AI answers are slow sometimes, so we need fast models for easy things or scripts for even easier things. I don't know if we need a model to evaluate what is easy and what not first.
> About research: I told you to add a browser into the app. Maybe it's not so useful. Right now, many people asks AI or even get AI results first when searching on Google, so research should be part of AI chats (although a browser could help too somehow, maybe open inside the app by the AI, to get text or images, for example). Even Codex could slightly benefit with AI and research. For example, the user may want to have a character or place a picture added to be more inspired. That could be a nice feature: I can imagine the police cars with the police line in a rainy night looking at a body. An image next to the text can help the writer "getting into the scene" and write better things. But again, where to show it? Our app space is not big.
> I was also thinking about tutorials. I imagine a user opening the app for the first time and getting a very quick (two minutes at most) tutorial to understand what Libreto is and its main differences with what the user expects from other text processors. For example, giving the writer a fake chapter with a couple of paragraphs and ask them to write the next one just to show how Codex changes with their writing. Or adding a quick note to the Notebook (should we have a floating button similar to Ask to be able to take a note anytime, anywhere?). So, in a very practical way, the user will know where everything useful is and how to use it and do it by practicing it (search, write, add notes..., of course, in their language). Then, at the end, a That's all notice and the possibility to continue with an advanced tutorial or to start writing a new book or importing one from Word. I even thought about a character (a Clippy one? Noooooo!), maybe the "prompter" (apuntador), who could be the AI or the tutorial helper, even with an image like the prompter box in a theater. But I don't want to make the app too childish. It's just an idea, having the AI being a prompter instead of "Ask", we can evaluate it later.
> Tutorials could teach the Notebook like this: "You write a book, but we all know the book is just the result. You have much more than that. That's why you have the Notebook, a place to store...". The user must understand the tooling available and how it is used and WHY. If some tool is not useful to most of writers, then we don't want it. We may change a little the way to work for new users, but it must pay, they must think: "Now I have a toolbox at hand! How could I live without it before?". That intuitive must be our tools. The user must need them and make use of them.

**§1 What the writer keeps besides the text**  `SPEC §1`
> ¶ _“To do: the note is a wish or a task, open until it is done.”_
>
> If a note is a wish or not, it must be evaluated, and the AI must have a list of all of them and maybe create notes in the book or similar (AI-authored) to notice the writer. They must be automatically updated if it's clear the user solved them on their own.
> Maybe a place of unsolved things can be accessible to the writer too.

**§1 What the writer keeps besides the text**  `SPEC §1`
> ¶ _“So the S25 case ("in chapter 10 Lena does something, but I am not writing chapter 10 ye…”_
>
> Should we add a button on those notes like "Let Libreto manage it"? Or better Libreto is expected to manage it?
> "The Brief becomes the first page of the Notebook". What exactly a page is in this context?

**§1 What the writer keeps besides the text**  `SPEC §1`
> ¶ _“Capture. One key from anywhere opens a one-line box, "Jot". The note is saved at once i…”_
>
> We need to design how automatic Libreto is sorting info.

**§1 What the writer keeps besides the text**  `SPEC §1`
> ¶ _“Open points. One list holds everything pending: the writer's to-do notes, what Libreto …”_
>
> Ok, that's the to-do place. That's why it's so important the background of the app. It must have a lot of info available and a lot of ways to use it (and actually use it proactively).  I can imagine Libreto working all the time (without overloading the CPU or memory), organizing info each time something changes, keeping track of what was said before a text was replaced, etc. All that info must be accessible to Libreto and the AI.
> This is another very important part of the app: we need to have a harness for the AI, instructions for each process, that are always accessible as context and read only when needed (as with claude-arsenal skills), but we can't make the AI read everything on each new query or chat. I mean, it can't start reading all files from scratch each time or it will be too slow doing calls only for short questions. So the context must be kept alive but short at the same time. Only what is needed is added to the context. If something else is needed, then, asking the Codex or index is the way to answer.
> About the Codex name, I like it more than Bible, but of course, OpenAI tool is too powerful right now to try to get its name. We can think of other names.

**§1 What the writer keeps besides the text**  `SPEC §1`
> ¶ _“The Codex is read-only. To change what it says, change the book, or tell Libreto "this …”_
>
> As I told you, we should allow the user to add a note or talk to AI when reading the Codex, because it is read-only and we must allow the user to change something that is not expected.

**§1 What the writer keeps besides the text**  `SPEC §1`
> ¶ _“Question 1. Is this the model: Book, Notebook, Codex; one kind of note with About, Wher…”_
>
> Yes. The About, Where and To do are to be best defined, maybe only something internal, but it's OK. It must be indexed just as the book, so Libreto can access that info whenever needed and propose solutions, ideas, etc.
> Libreto internals must work as a very well designed engine, which can read, write, modify, detect changes, etc. in a seamlessly way for the user. Maybe sometimes it may notice the user about a detected change...

**§2 The names**  `SPEC §2`
> ¶ _“Codex. It is not ours: Novelcrafter builds its whole product around a "Codex" with the …”_
>
> I like Codex, but it may be confusing if adding OpenAI as a provider.
> By the way, off-topic, do we have "code" style in the book?

**§2 The names**  `SPEC §2`
> ¶ _“Notebook. Alternatives: Notes, Workshop, Desk. Dabble also calls its notes area "Notebo…”_
>
> Notebook is OK.

**§2 The names**  `SPEC §2`
> ¶ _“Jot for quick capture. Alternatives: Quick note, Scratchpad (Scrivener's word).”_
>
> We need to see how it translates, but Jot sounds good.

**§2 The names**  `SPEC §2`
> ¶ _“Open points. Alternatives: To do, Pending, Loose ends.”_
>
> Not sure about this one. Pending could be good.

**§2 The names**  `SPEC §2`
> ¶ _“The right panel. Alternatives: Side panel, Inspector (Scrivener's word), Companion.”_
>
> Inspector sounds good, if it behaves always as an inspector.

**§3 The levels of the window**  `SPEC §3`
> ¶ _“Second level, on the document: Text · Board, shown only when the Book is open.”_
>
> Word shows views at the bottom bar, I think. But I'm afraid they are too hidden.

**§3 The levels of the window**  `SPEC §3`
> ¶ _“Pages leaves the views. Laying out and exporting the book becomes its own full-window w…”_
>
> Yes, that's the idea. Having it as a view was for writers that wanted to know which page they are in, but I think at this point we need to "educate" the writer to work with chapters, scenes, etc. (that should be in the first tutorial as a different way of work).

**§3 The levels of the window**  `SPEC §3`
> ¶ _“Three kinds of surface, no others. The main window; a full-window workspace with its ow…”_
>
> I like it. I need to see what the small dialog means. We need an (internal) word for the "full-window workspace".

**§3 The levels of the window**  `SPEC §3`
> ¶ _“The side panel has three fixed tabs: Notes · Look up · Ask. Notes shows the notes and o…”_
>
> That is the part that we must rethink. I don't like tabs, especially for chat. AI must be everywhere and accessible at any point of the app. Even when looking a note or open point or a Codex or Notebook entry, we must be able to ask the AI, so it can't be a tab hidden when the other ones are open. What about a chat box floating that can be moved? I'm not sure about that. It could be automatically moved to show different parts (the book, the side panel). But I don't want it to not have a usual place.

**§3 The levels of the window**  `SPEC §3`
> ¶ _“Split view is a real second editor. A Split button divides the center into two editors …”_
>
> I don't understand where it is used.

**4a. Connection**  `SPEC › 4a. Connection`
> ¶ _“Way Chat inside Libreto Uses the Claude subscription Standing Libreto as a connector (M…”_
>
> I'd like to better understand the second option (Zed and Obsidian). But it is Claude Code instead of regular Claude? Is this a problem?
> We need to look at other alternatives. I think you told me that OpenAI allows the use of subscriptions.
> Also, we need to stay updated in case it is allowed at some point by Anthropic.

**4a. Connection**  `SPEC › 4a. Connection`
> ¶ _“Proposal. Ask talks to a "provider" and never handles a password or a token. Version 1 …”_
>
> We'll see... About "with no AI, Ask still...", we need AI to create the first index, right?

**4a. Connection**  `SPEC › 4a. Connection`
> Let's try it. We need to test it, of course.

**4b. What the AI does**  `SPEC › 4b. What the AI does`
> ¶ _“Six jobs: answer in Ask; research and save to the Notebook; act as editor (findings go …”_
>
> I understand Codex as a view of the Index, as I explained before. The Index is the heart of the app.

**4b. What the AI does**  `SPEC › 4b. What the AI does`
> ¶ _“Whatever the job, the result is one of three things the writer already knows: an answer…”_
>
> Not sure only that, but it's a beginning.

**4b. What the AI does**  `SPEC › 4b. What the AI does`
> ¶ _“One suggestion, any size. A suggestion is a stretch of text, its replacement and who it…”_
>
> When something is blue with Accept or Reject and the user edits the text, should both buttons disappear? Unless the text is deleted and it  becomes the original one, when it gets blue again with both buttons?

**4b. What the AI does**  `SPEC › 4b. What the AI does`
> ¶ _“From chat to knowledge. Every answer has "Save to Notebook". "Note that Lena hates rain…”_
>
> Info moving must be intuitive. Even having to ask "Note that..." can be excessive. It should be done even without asking, if part of a conversation. Our harness must understand that. We'll dedicate some session(s) to define that harness as a module of the app. Every possible instruction and prohibition must be clearly defined.

**4c. When it works, and the tokens**  `SPEC › 4c. When it works, and the tokens`
> ¶ _“AI passes, only on text changed since the last pass: new facts for the Codex, filing of…”_
>
> What about a continuous wor behind?

**4c. When it works, and the tokens**  `SPEC › 4c. When it works, and the tokens`
> ¶ _“When a pass runs: at the start of a session and on "Check now". Not while typing.”_
>
> Yes, but... that makes it less useful. At least, scripts should be preparing things for the next run.

**4c. When it works, and the tokens**  `SPEC › 4c. When it works, and the tokens`
> ¶ _“Question 4b. Three outputs only (answer, note, suggestion), one suggestion for any size…”_
>
> I'd like something more continuous or hybrid.

**4d. A browser inside Libreto**  `SPEC › 4d. A browser inside Libreto`
> ¶ _“Question 4d. No embedded browser in version 1: agreed?”_
>
> Ok.

**§5 Review, made smaller**  `SPEC §5`
> Not sure. A review round was a good idea. We need to recover that somehow. But how to filter which things are reviewed (other people, AI, own...)? Once a reviewer document is added to the book (making it grow), can it be removed from it later? It could be added by error, and it gets the doc dirty. There should be a place to find which reviews have been added to the book.

**§6 History and the file**  `SPEC §6`
> ¶ _“How many. As Time Machine does: every few minutes for a day, daily for a month, weekly …”_
>
> How much can it grow?

**§6 History and the file**  `SPEC §6`
> ¶ _“The file. The project stays a folder while you work. "Send as one file" writes a .libre…”_
>
> Hmm... Ok. But if we work in a folder, does it makes sense a .libreto file? What happens if we open a .libreto file in a place where we have or not the same project in a folder? We need to think about it a lot.

**§7 Styles in three layers**  `SPEC §7`
> ¶ _“Question 7. Agreed?”_
>
> Maybe. Not sure if all is managed. App, book, all books?

**§8 Two settings windows**  `SPEC §8`
> ¶ _“Settings (the app, every book): appearance, accessibility, keys, AI connection.”_
>
> Oh, much better.

**§8 Two settings windows**  `SPEC §8`
> ¶ _“Question 8. Agreed?”_
>
> Yep, but I need to see how it works.

**§9 A series**  `SPEC §9`
> ¶ _“Question 9. Later, or needed in version 1?”_
>
> Later.

**§10 Rules for the whole app**  `SPEC §10`
> ¶ _“Undo and Redo buttons come back, at the left of the toolbar, apart from Back and Forward.”_
>
> Yes.

**§10 Rules for the whole app**  `SPEC §10`
> ¶ _“Keys are shown in tooltips and in the Keys list, never painted on buttons.”_
>
> OK.

**§10 Rules for the whole app**  `SPEC §10`
> ¶ _“One set of controls everywhere (menus, switches, check boxes); nothing is invented for …”_
>
> Right.

**§10 Rules for the whole app**  `SPEC §10`
> ¶ _“Things appear and leave with a short fade. Nothing leaves by a timer or because you typed.”_
>
> But when clicking on a X? Otherwise, we would be talking of a timer.

**§10 Rules for the whole app**  `SPEC §10`
> ¶ _“Every correction of the interface updates Help in the same change.”_
>
> Yes, we need to keep all updated.

**§10 Rules for the whole app**  `SPEC §10`
> ¶ _“Typing help per language without AI (<< gives «, -- gives —), and a "Tidy up" pass that…”_
>
> Yes, perfect. Where the tidy up button will be? It's not a first need thing, so it can be a little hidden and automatically passed (or asked to) before exporting the book.
> About this, we need to think about which things are really needed the most and have shortcuts for them in the main screen, while the ones that are not used should be more hidden but accessible. Let's do a full check to see if we are breaking this new rule of UX.

**§10 Rules for the whole app**  `SPEC §10`
> ¶ _“Spelling without AI is built in. Grammar without AI is an optional download (LanguageTo…”_
>
> Yes. But don't focus only in Spanish, it should be able to manage other languages too.

**§10 Rules for the whole app**  `SPEC §10`
> ¶ _“The AI share of the book is a record the writer declares. It cannot be made proof, and …”_
>
> Ok.

**§11 Waits for the screens**  `SPEC §11`
> OK. Other questions:
> - The app must be updatable, so it must be designed in a way that everything is additional when possible, not breaking users' books and allowing to grow with new versions (which should grow as 0.1.0 to 0.1.1 when possible, not big leaps) It must be well-thought from the beginning.

<!-- SPEC-NOTES-DOC libreto-core-rethink-d9-v1 -->
<!-- SPEC-NOTES-DATA
{"s-spec-1~10r0br1":"About \"answers saved from the AI\": I'm thinking about a conversation which includes some research. This app must be AI-native and AI must be omnipresent, so each conversation may be a source of contents. How should we manage this? I think keeping all the chat history in the book is not nice. But keeping some summaries or rather have the AI to ask (with a button or just text) to add the new knowledge into the notebook could be an option. I think AI should be intelligent enough to know when something that has been researched and that has got the user's attention should be stored in the notebook.\nAbout that, I'll see what you propose in next paragraphs, but I think AI should keep the Notebook ordered and in good shape so the user can find everything. Maybe a button \"Organize Notebook\" or even done automatically, by themes or whatever.\nCodex is only a way for the user to see what Libreto knows about the book. The user should be able to live without it, given Libreto helps with everything. But if we have it, it must be shown in a very useful way to the user. Showing the writer EVERYTHING we have about a character would be like including a lot of the book (dialogs, scenes...), which is not realistic, so maybe a summary of it or a nice \"view\" of the character would be useful. For example: \"Lena starts as a secondary character, but she gains strength in chapters 3 and 4 [with links?] in the conversation with Kit. Then, she becomes the real main character when she shows everything she knows about the room (chapter 7)\". That could be a few paragraphs linked summary to some key scenes or chapters. Also with relationship with other characters or  the places she visits (linked) or whatever that can be useful (links to Notebook research, for example). The idea is that the writer can have at a glance a view of all elements in the novel in a way that makes it useful. I mean, as a skeleton of it. The novel has all details filled with dialogs, descriptions, etc. Here only a summarized and understandable view of them is shown. It has nothing to do with the Notebook. It's rather what the book is about, but not a list of links but something simple and, above all, useful. Each character, place, etc. could have a different structure, not all the same. But that should be AI's work. Of course, this must be updated with text, so inverse links must be added somehow for the system to work. I don't know how our index will be or work, but it must allow this kind of things. Since Codex is read-only, the user can't modify things. If it says Lena is too weak at chapter 3 and the writer wants that she shows some strength by then, writing it here won't be possible, so links to that chapter must be added in the right places or the ability to add notes to the Notebook or even getting help from the AI. AI must be always accessible, so if the user sees Codex is read only but wants to change something, it must be possible to ask the AI (or Libreto) to add a note or to modify it in the text so the change is effective. Then, the text must be shown to be accepted or rejected or edited, for example. AI must be ALWAYS one click away.\nAbout clicks, a task I want you to do is a list of things the writer may need at some point. For example, asking for something about the book, adding a reference, going from the book to the Notebook to search for something, comparing two versions... I don't know, a long list of things that may be needed. Then, check how many clicks or keyboard taps are needed to get it. If they are more than 3, something is wrong. I know it's too early now to know how many clicks are needed to do any task, but just keep that on mind, because the easiness of our UX depends in part of that. The minimum number of movements must be achieved for every task and it must be visually clear where to find each of them. I don't want obscure hidden menus unless they are for things that are almost never used. Moving along the text, doing simple things, querying, whatever... must be very easy to do and to understand. You know, our basic rule for all the project use should be EASY, PREDICTABLE, USEFUL and INTUITIVE for everything.\nAbout the contents indexed, we must work a lot on it. I think I told you we may need a spec only for this. It must work and also be understandable, at least for me as a designer, not for the user. The user must feel it is magical that answers can be obtained so quickly and reliably. We'll need to work out timing too. AI answers are slow sometimes, so we need fast models for easy things or scripts for even easier things. I don't know if we need a model to evaluate what is easy and what not first.\nAbout research: I told you to add a browser into the app. Maybe it's not so useful. Right now, many people asks AI or even get AI results first when searching on Google, so research should be part of AI chats (although a browser could help too somehow, maybe open inside the app by the AI, to get text or images, for example). Even Codex could slightly benefit with AI and research. For example, the user may want to have a character or place a picture added to be more inspired. That could be a nice feature: I can imagine the police cars with the police line in a rainy night looking at a body. An image next to the text can help the writer \"getting into the scene\" and write better things. But again, where to show it? Our app space is not big.\nI was also thinking about tutorials. I imagine a user opening the app for the first time and getting a very quick (two minutes at most) tutorial to understand what Libreto is and its main differences with what the user expects from other text processors. For example, giving the writer a fake chapter with a couple of paragraphs and ask them to write the next one just to show how Codex changes with their writing. Or adding a quick note to the Notebook (should we have a floating button similar to Ask to be able to take a note anytime, anywhere?). So, in a very practical way, the user will know where everything useful is and how to use it and do it by practicing it (search, write, add notes..., of course, in their language). Then, at the end, a That's all notice and the possibility to continue with an advanced tutorial or to start writing a new book or importing one from Word. I even thought about a character (a Clippy one? Noooooo!), maybe the \"prompter\" (apuntador), who could be the AI or the tutorial helper, even with an image like the prompter box in a theater. But I don't want to make the app too childish. It's just an idea, having the AI being a prompter instead of \"Ask\", we can evaluate it later.\nTutorials could teach the Notebook like this: \"You write a book, but we all know the book is just the result. You have much more than that. That's why you have the Notebook, a place to store...\". The user must understand the tooling available and how it is used and WHY. If some tool is not useful to most of writers, then we don't want it. We may change a little the way to work for new users, but it must pay, they must think: \"Now I have a toolbox at hand! How could I live without it before?\". That intuitive must be our tools. The user must need them and make use of them.","s-spec-1~10r0br1~q":"Place What it holds Who writes it Book The manuscript The writer Notebook Everything el…","s-spec-1~j3m90w":"If a note is a wish or not, it must be evaluated, and the AI must have a list of all of them and maybe create notes in the book or similar (AI-authored) to notice the writer. They must be automatically updated if it's clear the user solved them on their own.\nMaybe a place of unsolved things can be accessible to the writer too.","s-spec-1~j3m90w~q":"To do: the note is a wish or a task, open until it is done.","s-spec-1~a86l7o":"Should we add a button on those notes like \"Let Libreto manage it\"? Or better Libreto is expected to manage it?\n\"The Brief becomes the first page of the Notebook\". What exactly a page is in this context?","s-spec-1~a86l7o~q":"So the S25 case (\"in chapter 10 Lena does something, but I am not writing chapter 10 ye…","s-spec-1~jgrgiu":"We need to design how automatic Libreto is sorting info.","s-spec-1~jgrgiu~q":"Capture. One key from anywhere opens a one-line box, \"Jot\". The note is saved at once i…","s-spec-1~1o4lksa":"Ok, that's the to-do place. That's why it's so important the background of the app. It must have a lot of info available and a lot of ways to use it (and actually use it proactively).  I can imagine Libreto working all the time (without overloading the CPU or memory), organizing info each time something changes, keeping track of what was said before a text was replaced, etc. All that info must be accessible to Libreto and the AI.\nThis is another very important part of the app: we need to have a harness for the AI, instructions for each process, that are always accessible as context and read only when needed (as with claude-arsenal skills), but we can't make the AI read everything on each new query or chat. I mean, it can't start reading all files from scratch each time or it will be too slow doing calls only for short questions. So the context must be kept alive but short at the same time. Only what is needed is added to the context. If something else is needed, then, asking the Codex or index is the way to answer.\nAbout the Codex name, I like it more than Bible, but of course, OpenAI tool is too powerful right now to try to get its name. We can think of other names.","s-spec-1~1o4lksa~q":"Open points. One list holds everything pending: the writer's to-do notes, what Libreto …","s-spec-1~19o7d81":"As I told you, we should allow the user to add a note or talk to AI when reading the Codex, because it is read-only and we must allow the user to change something that is not expected.","s-spec-1~19o7d81~q":"The Codex is read-only. To change what it says, change the book, or tell Libreto \"this …","s-spec-1~132musu":"Yes. The About, Where and To do are to be best defined, maybe only something internal, but it's OK. It must be indexed just as the book, so Libreto can access that info whenever needed and propose solutions, ideas, etc.\nLibreto internals must work as a very well designed engine, which can read, write, modify, detect changes, etc. in a seamlessly way for the user. Maybe sometimes it may notice the user about a detected change...","s-spec-1~132musu~q":"Question 1. Is this the model: Book, Notebook, Codex; one kind of note with About, Wher…","s-spec-2~kas2da":"I like Codex, but it may be confusing if adding OpenAI as a provider.\nBy the way, off-topic, do we have \"code\" style in the book?","s-spec-2~kas2da~q":"Codex. It is not ours: Novelcrafter builds its whole product around a \"Codex\" with the …","s-spec-2~1rllzhs":"Notebook is OK.","s-spec-2~1rllzhs~q":"Notebook. Alternatives: Notes, Workshop, Desk. Dabble also calls its notes area \"Notebo…","s-spec-2~12ge2ti":"We need to see how it translates, but Jot sounds good.","s-spec-2~12ge2ti~q":"Jot for quick capture. Alternatives: Quick note, Scratchpad (Scrivener's word).","s-spec-2~heo4mz":"Not sure about this one. Pending could be good.","s-spec-2~heo4mz~q":"Open points. Alternatives: To do, Pending, Loose ends.","s-spec-2~1kdytwc":"Inspector sounds good, if it behaves always as an inspector.","s-spec-2~1kdytwc~q":"The right panel. Alternatives: Side panel, Inspector (Scrivener's word), Companion.","s-spec-3~11suc6v":"Word shows views at the bottom bar, I think. But I'm afraid they are too hidden.","s-spec-3~11suc6v~q":"Second level, on the document: Text · Board, shown only when the Book is open.","s-spec-3~1gnz6d1":"Yes, that's the idea. Having it as a view was for writers that wanted to know which page they are in, but I think at this point we need to \"educate\" the writer to work with chapters, scenes, etc. (that should be in the first tutorial as a different way of work).","s-spec-3~1gnz6d1~q":"Pages leaves the views. Laying out and exporting the book becomes its own full-window w…","s-spec-3~1qjb52g":"I like it. I need to see what the small dialog means. We need an (internal) word for the \"full-window workspace\".","s-spec-3~1qjb52g~q":"Three kinds of surface, no others. The main window; a full-window workspace with its ow…","s-spec-3~1ih2thw":"That is the part that we must rethink. I don't like tabs, especially for chat. AI must be everywhere and accessible at any point of the app. Even when looking a note or open point or a Codex or Notebook entry, we must be able to ask the AI, so it can't be a tab hidden when the other ones are open. What about a chat box floating that can be moved? I'm not sure about that. It could be automatically moved to show different parts (the book, the side panel). But I don't want it to not have a usual place.","s-spec-3~1ih2thw~q":"The side panel has three fixed tabs: Notes · Look up · Ask. Notes shows the notes and o…","s-spec-3~1uzg5d9":"I don't understand where it is used.","s-spec-3~1uzg5d9~q":"Split view is a real second editor. A Split button divides the center into two editors …","s-spec-4a-connection~1vpr750":"I'd like to better understand the second option (Zed and Obsidian). But it is Claude Code instead of regular Claude? Is this a problem?\nWe need to look at other alternatives. I think you told me that OpenAI allows the use of subscriptions.\nAlso, we need to stay updated in case it is allowed at some point by Anthropic.","s-spec-4a-connection~1vpr750~q":"Way Chat inside Libreto Uses the Claude subscription Standing Libreto as a connector (M…","s-spec-4a-connection~1drte3l":"We'll see... About \"with no AI, Ask still...\", we need AI to create the first index, right?","s-spec-4a-connection~1drte3l~q":"Proposal. Ask talks to a \"provider\" and never handles a password or a token. Version 1 …","s-spec-4a-connection":"Let's try it. We need to test it, of course.","s-spec-4b-what-the-ai-does~1g874pt":"I understand Codex as a view of the Index, as I explained before. The Index is the heart of the app.","s-spec-4b-what-the-ai-does~1g874pt~q":"Six jobs: answer in Ask; research and save to the Notebook; act as editor (findings go …","s-spec-4b-what-the-ai-does~15j7f8e":"Not sure only that, but it's a beginning.","s-spec-4b-what-the-ai-does~15j7f8e~q":"Whatever the job, the result is one of three things the writer already knows: an answer…","s-spec-4b-what-the-ai-does~w8ys1r":"When something is blue with Accept or Reject and the user edits the text, should both buttons disappear? Unless the text is deleted and it  becomes the original one, when it gets blue again with both buttons?","s-spec-4b-what-the-ai-does~w8ys1r~q":"One suggestion, any size. A suggestion is a stretch of text, its replacement and who it…","s-spec-4b-what-the-ai-does~6iwu5r":"Info moving must be intuitive. Even having to ask \"Note that...\" can be excessive. It should be done even without asking, if part of a conversation. Our harness must understand that. We'll dedicate some session(s) to define that harness as a module of the app. Every possible instruction and prohibition must be clearly defined.","s-spec-4b-what-the-ai-does~6iwu5r~q":"From chat to knowledge. Every answer has \"Save to Notebook\". \"Note that Lena hates rain…","s-spec-4c-when-it-works-and-the-tokens~ka5emc":"What about a continuous wor behind?","s-spec-4c-when-it-works-and-the-tokens~ka5emc~q":"AI passes, only on text changed since the last pass: new facts for the Codex, filing of…","s-spec-4c-when-it-works-and-the-tokens~1gxlxva":"Yes, but... that makes it less useful. At least, scripts should be preparing things for the next run.","s-spec-4c-when-it-works-and-the-tokens~1gxlxva~q":"When a pass runs: at the start of a session and on \"Check now\". Not while typing.","s-spec-4c-when-it-works-and-the-tokens~1hw22h":"I'd like something more continuous or hybrid.","s-spec-4c-when-it-works-and-the-tokens~1hw22h~q":"Question 4b. Three outputs only (answer, note, suggestion), one suggestion for any size…","s-spec-4d-a-browser-inside-libreto~t664al":"Ok.","s-spec-4d-a-browser-inside-libreto~t664al~q":"Question 4d. No embedded browser in version 1: agreed?","s-spec-5":"Not sure. A review round was a good idea. We need to recover that somehow. But how to filter which things are reviewed (other people, AI, own...)? Once a reviewer document is added to the book (making it grow), can it be removed from it later? It could be added by error, and it gets the doc dirty. There should be a place to find which reviews have been added to the book.","s-spec-6~1kjvmsv":"How much can it grow?","s-spec-6~1kjvmsv~q":"How many. As Time Machine does: every few minutes for a day, daily for a month, weekly …","s-spec-6~sxg4kx":"Hmm... Ok. But if we work in a folder, does it makes sense a .libreto file? What happens if we open a .libreto file in a place where we have or not the same project in a folder? We need to think about it a lot.","s-spec-6~sxg4kx~q":"The file. The project stays a folder while you work. \"Send as one file\" writes a .libre…","s-spec-7~19yjld5":"Maybe. Not sure if all is managed. App, book, all books?","s-spec-7~19yjld5~q":"Question 7. Agreed?","s-spec-8~16laj9h":"Oh, much better.","s-spec-8~16laj9h~q":"Settings (the app, every book): appearance, accessibility, keys, AI connection.","s-spec-8~1b2wt8q":"Yep, but I need to see how it works.","s-spec-8~1b2wt8q~q":"Question 8. Agreed?","s-spec-9~4haf97":"Later.","s-spec-9~4haf97~q":"Question 9. Later, or needed in version 1?","s-spec-10~s31vtd":"Yes.","s-spec-10~s31vtd~q":"Undo and Redo buttons come back, at the left of the toolbar, apart from Back and Forward.","s-spec-10~11twx2j":"OK.","s-spec-10~11twx2j~q":"Keys are shown in tooltips and in the Keys list, never painted on buttons.","s-spec-10~2pefha":"Right.","s-spec-10~2pefha~q":"One set of controls everywhere (menus, switches, check boxes); nothing is invented for …","s-spec-10~1rmetf8":"But when clicking on a X? Otherwise, we would be talking of a timer.","s-spec-10~1rmetf8~q":"Things appear and leave with a short fade. Nothing leaves by a timer or because you typed.","s-spec-10~l08wm8":"Yes, we need to keep all updated.","s-spec-10~l08wm8~q":"Every correction of the interface updates Help in the same change.","s-spec-10~5dx0x3":"Yes, perfect. Where the tidy up button will be? It's not a first need thing, so it can be a little hidden and automatically passed (or asked to) before exporting the book.\nAbout this, we need to think about which things are really needed the most and have shortcuts for them in the main screen, while the ones that are not used should be more hidden but accessible. Let's do a full check to see if we are breaking this new rule of UX.","s-spec-10~5dx0x3~q":"Typing help per language without AI (<< gives «, -- gives —), and a \"Tidy up\" pass that…","s-spec-10~4i5fj4":"Yes. But don't focus only in Spanish, it should be able to manage other languages too.","s-spec-10~4i5fj4~q":"Spelling without AI is built in. Grammar without AI is an optional download (LanguageTo…","s-spec-10~31ahqr":"Ok.","s-spec-10~31ahqr~q":"The AI share of the book is a record the writer declares. It cannot be made proof, and …","s-spec-11":"OK. Other questions:\n- The app must be updatable, so it must be designed in a way that everything is additional when possible, not breaking users' books and allowing to grow with new versions (which should grow as 0.1.0 to 0.1.1 when possible, not big leaps) It must be well-thought from the beginning."}
-->