# Specification notes

_Exported 2026-12-09 · 132 notes._

> Send this file back to continue the review. Notes are embedded as data at the bottom
> so importing this file restores them in the reader.

## Screens D8

**S00 · The map of the whole app**  `SPEC › S00 · The map of the whole app`
> I miss the undo/redo buttons. They were next to navigation buttons and could be confusing, but I think they were useful. We'll see if you added bold and italics buttons too. Not sure if we need them.
> I didn't see what you did with Codex and Research yet, but I'm just thinking... Can someone write to Codex things like: "Lena is a very resolutive woman, she is always looking around, at people faces...", etc., that kind of thing. This is between a research and what the text already says, so do we have an intermediate place to "force" things so that AI can also help? For example: "Your intention in Codex/Research/Whatever was that Lena was a resolutive woman, but I can't see it anywhere". I mean, maybe we still need to rethink again what Codex and Research are, if they are the same thing or not, if they are editable or not, what AI and Codex read from. Let's see later what you did, it's just my first idea now.

**S01 · Start**  `SPEC › S01 · Start`
> ¶ _“When Libreto opens with no project, the window holds one card, "New project", and a sho…”_
>
> How is default goal set? Where can it be modified later? Maybe people don't know what 1000 words exactly are. We could say (x words is one page approx). Or you set words and the page equivalent is shown. Or the user can choose between words or pages and the equivalency is also shown.
> About the letter, icon and color, I expected them to not be seen at this point. Rather an "Edit" or pencil icon that opens a dialog to choose between a bunch of icons or the initial or whatever and the color. Not an image at all, maximum an icon, similar to how Claude Desktop allows to change a project name and icon. That step should be possible to do later in the project settings.
> How is "B" chosen for "The Blue Lamp"? Should the user be able to also choose the letter? I don't think so, but why didn't it choose the "T"?
>
> ![picture 1](<libreto-screens-d8-v1-2026-12-09-0219-notes-img/01.png>)

**S01 · Start**  `SPEC › S01 · Start`
> ¶ _“Under the folder field, in gray, Libreto shows the folder it will create, so nobody typ…”_
>
> If the folder name is long, the gray text can not fit. I'd prefer folder choosing on its own line, not next to language.
> If the folder is already taken, a warning should show it clearly: The name will include a 2 because there already exists a project with that name. Don't let the user create a new project by error. Give them the option to open the existing one. Simple, don't overload the screen.
> 

**S01 · Start**  `SPEC › S01 · Start`
> ¶ _“The right column holds Recent projects (each with its look), "Explore a sample book", w…”_
>
> Is the sample book reset each time? Just to learn and try, but not modified? It could include a tutorial or be a tutorial in itself.
> Regarding to Word, we need a bidirectional way to import and export. Everything we can add to a Word file from our system must be thought and specified when doing that part. Same from importing. The user must be assured nothing will be lost or be told what will be kept or what can be lost if importing and then exporting. Styles, etc. Maybe they could be stored to reexport in the same way it came in.
> Should we include a brief to start? Title: The Blue Lamp. Brief [Optional]: A story about...
> This could help AI to start something.

**S02 · The empty first chapter**  `SPEC › S02 · The empty first chapter`
> ¶ _“A new book opens on its first chapter, empty, with the cursor already in it and the hea…”_
>
> Please, things go away in a fade out: one, two, three. :-)
> If typing is undone or the text is deleted to let it to the first state, will cards appear again?
> What happens with the gray Chapter title?

**S02 · The empty first chapter**  `SPEC › S02 · The empty first chapter`
> ¶ _“Only the third door uses the AI, and the spark says so. It opens the conversation in th…”_
>
> What if AI is not (yet) enabled? The first time the app is open, for example, AI can't be used yet. The card should say it so: Start from an idea. Configure AI first. That wouldn't happen in an online version of the tool.
> A longer conversation may be usual at this point. It may not only create a brief but something else (AI help as it will be during the writing), so we must know exactly what AI will do during book writing.

**S02 · The empty first chapter**  `SPEC › S02 · The empty first chapter`
> ¶ _“The status bar says "0 words · Saved": nothing is missing and nothing is lost, and the …”_
>
> Goals should be disabled if the writer does not want that pressure. Maybe when clicking on the words button, a shortcut to do that (also in settings). App settings decides if they are shown. Project settings the goal numbers for this project.

**S03 · Write, the first minute**  `SPEC › S03 · Write, the first minute`
> ¶ _“Libreto marks four things, each with its own shape so color is never the only clue. A w…”_
>
> How do grammar or semantic corrections work when there is no AI? Unknown words are easier.
> What if a note is not in a selected text but in just a place? Is it also shown teinted somehow (a vertical line)?

**S03 · Write, the first minute**  `SPEC › S03 · Write, the first minute`
> ¶ _“Resting the mouse on a marked word opens one small card. It names the kind of mark, sho…”_
>
> The "Who" must be clear. Maybe Libreto could be the Libreto icon once we decide it (it could be an L, but different), while people can be by initials and colors (a fixed color for You?). Hovering it must show the name.
> We need a way to show keyboard shortcuts. You sometimes paint them here and there, but I don't understand if that is real or only info for me. I'd expect them to be shown when hovering buttons, for example, so people can go learning them, but not filling the screen with them.
> Going to next or previous when an action is expected by you (Accept, Reject...) is not clear to understand, unless the card doesn't disappear and buttons change, what would look weird. What if some change is undone with Ctrl+Z? Underline and card are reset and appear again?

**S03 · Write, the first minute**  `SPEC › S03 · Write, the first minute`
> ¶ _“The status bar shows the style at the cursor, words against today's goal (the ring), th…”_
>
> The style is dangerous, because each word has a different width (Thought, Strong, Title...) and buttons will move around. That will also happen with page numbers and words. Is there a way to keep them at place? The only way I can see is keeping a fixed space and widths, but I don't like it...
> With spell checking, I understand one or two (or how many?) options are shown with the cursor selecting one, so Intro would select that one. What about buttons? Currently, "Leave as is" looks as the selected option to be clicked too.

**S03 · Write, the first minute**  `SPEC › S03 · Write, the first minute`
> The keys button would show all interesting keys? For example, if a word correction card is open, will those keys be shown there too?

**S04 · The marks, up close**  `SPEC › S04 · The marks, up close`
> ¶ _“Every card carries a round initial for who it is from: L for a Libreto rule, You, M for…”_
>
> Agent's name or better agent's logo.

**S04 · The marks, up close**  `SPEC › S04 · The marks, up close`
> How Change by Marta got here? Through an import of another version? We'll see it in laterscreenshots.

**S05 · Coming back**  `SPEC › S05 · Coming back`
> ¶ _“It says when you last worked and how much ("1,240 words, goal 1,000"), then "Where you …”_
>
> In a session, a lot of things can be done, so making a summary can be complex. How will things be summarized? I don't understand what Catch up is. "Where you were" is exactly where the cursor is, so it can look redundant.
> Cards, clipping and inbox could not be understood.

**S05 · Coming back**  `SPEC › S05 · Coming back`
> ¶ _“The card stays until you press ✕ or type on; it does not use a timer. When it goes, a s…”_
>
> With the animation.

**S05 · Coming back**  `SPEC › S05 · Coming back`
> ¶ _“After a long gap the same card says how long it has been ("Sunday Nov 8 · 10 days ago")…”_
>
> Only if goals are enabled. Option to disable them too.

**S06 · The Navigator on Book**  `SPEC › S06 · The Navigator on Book`
> ¶ _“The Navigator is the left column. At its head is a three-way switch, Book · Codex · Res…”_
>
> How are Prologue and other front and back matters parts are written? We need to make sure we know all needed parts in usual books. I mean, the order of the parts, what can exist in a front matter... We could need some research. That is also valid to formatting pages. We must give the user enough options: page numbers, dedication before quotes or after... I don't know.

**S06 · The Navigator on Book**  `SPEC › S06 · The Navigator on Book`
> ¶ _“A long title keeps its place: it is clamped to two lines and ends with "…", and the ful…”_
>
> It must be easy to discard text (with right click, for example). Even moving a scene into Discarded or Unplaced should work.

**S06 · The Navigator on Book**  `SPEC › S06 · The Navigator on Book`
> ¶ _“Changed from draft 7: the section switch, Front and Back groups, unnumbered chapters, c…”_
>
> I like the unnumbered chapter. What about unnumbered parts? Or that doesn't make sense?
> How do chapters differentiate from Front if no part exists? In left panel, I mean. Now they are clearly differentiated because of Part One. Maybe a line between Front, Contents and Back would help.
> We'll see if we can configure scene breaks to be printed as a line, or "***" or a space, etc.

**S07 · The Navigator on Codex, Research, and a filter**  `SPEC › S07 · The Navigator on Codex, Research, and a filter`
> ¶ _“The same left column changes with the switch at its head. On Codex it starts with the B…”_
>
> So Threads are what I missed, the step between Codex and Research. What I want is that the user can motivate changes in the book. For example, the writer wants a character to be somehow or a place to appear. These are notes to build the book. They are not exactly research and they are not from the Codex (built from the book). Also, they can't be just notes next to a paragraph. This looks more like the brief, but in a more long and complex way. I think Codex should be read only, mainly used by Libreto and AI, while Research could change its name or include ideas for the book. Those ideas may be read by Libreto and AI to tell "Remember you wanted to include Machu Picchu in the book and it's not there yet", for example. It looks more part of the research and the wishes of the writer, because research must not only be "which kind of bullets were used in WWII" but also notes about "how actual urgency doctors behave in a hospital", or even "how I want Lena to react to critiques", so things that can be translated into the real book. In this sense, we need a way to store and keep sorted notes from the author so that they are useful and findable. I don't know if we need to create categories or let the user create "folders" or tags or whatever to find the things to be used in the book. And then we need to define how Libreto and AI read that info and remember the writer to use it or modify it, etc. It should be like a parallel book, with ideas here and there that can be organized (maybe AI can do that) so that they can be found. Research and Ideas (or the name we can find to it) must be more important to the user than Codex, which only reflects what the book says, in an indexed way. Discrepancies between Codex and Research must be noticed to the writer by the app, but not bothering the user every 5 minutes. Just when the context asks for it. Do you think Research and Ideas should be together in the same place? Should the brief be part of that section instead of Codex, which is taken from real book contents?
> BTW, I don't still get what's the Inbox function. I think we need to restructure Research to be a more complex and useful tool. Look at how other tools like Scrivener approach that. Research can be filled in by AI, that's where it can shine: "How people lived in XIV century?", "Here is some info about day-to-day in XIV century. Do you want me to add it to your research?". AI Ask button in research must be used for that.

**S07 · The Navigator on Codex, Research, and a filter**  `SPEC › S07 · The Navigator on Codex, Research, and a filter`
> ¶ _“On Book, typing in the filter replaces the list with what matches: titles and text, eac…”_
>
> What if a word appears in more than one place in a chapter? Is it only shown once (maybe the first appearance)?

**S07 · The Navigator on Codex, Research, and a filter**  `SPEC › S07 · The Navigator on Codex, Research, and a filter`
> We have People, Places, Things and Motifs. Why not other things? Are there other items than any kind of project could  need? Maybe by document type. Even images, figures, charts, etc. Codex could also serve as an index of other items.
> Research must be kept ordered. Also, AI should be able to create things like maps, building planes, etc. They can be useful to create some things.
> One structural question: It seems that the three modes at the top center of the page are the ones that change the setup and the big tools, but now I'm doubting. It looks like Book, Codex and Research are rather the three important blocks of the app and only when selecting Book we can have the three modes (Text, Board, Pages). I mean, maybe Book, Codex and Research should be shown as a first level while Text, Board and Pages are like a second level of Book. Is this true or I'm misunderstanding it? Everything must be clear and easy to understand. 

**S08 · Scene breaks and structure edits**  `SPEC › S08 · Scene breaks and structure edits`
> ¶ _“Structure is made by typing and corrected by notices. A line of only *** (or - - -, or …”_
>
> We don't have bullet points or ordered lists. How to add them? Adding a "-", a "·" or "1" and autodetected?
> What if I reject a scene break suggestion? Will it be suggested again? What if then I add a scene break there manually?

**S08 · Scene breaks and structure edits**  `SPEC › S08 · Scene breaks and structure edits`
> ¶ _“Structural edits never ask first; they say what happened, in words and numbers. After d…”_
>
> Is it possible to revert a deleted chapter after another chapter is added in its place? At least saying it: Another chapter was added, put it before or after  the new chapter? With both options like buttons. Or whatever, an intelligent revert.

**S08 · Scene breaks and structure edits**  `SPEC › S08 · Scene breaks and structure edits`
> ¶ _“A paste that contains headings could start many chapters at once. Libreto pastes first,…”_
>
> Good. Same for parts, scenes or whatever other blocks?
> I can't see the dashed guide in the chapters list. We should make it more visible as a "ghost" scene to be approved and an easy way to approve it also from the list.
> Deleting a scene or chapter or part should offer the option to "Send to discarded material" or actually delete it.
> The notice should not disappear when typing or it can be ignored. We talked about this problem before. The notice should say clearly it has been moved to Discarded if that's the case, not deleted.

**S08 · Scene breaks and structure edits**  `SPEC › S08 · Scene breaks and structure edits`
> What if no one confirms "Make them chapters"? Are they auto-confirmed?

**S09 · Styles**  `SPEC › S09 · Styles`
> ¶ _“Select some words and a small bar appears above them with "I Italic", "B Bold" and "Sty…”_
>
> Italic and Bold in the small bar are not vertically aligned.
> What is Not printed?

**S09 · Styles**  `SPEC › S09 · Styles`
> ¶ _“"+ New style…" opens a small dialog. A style has a name, whether it is for paragraphs o…”_
>
> Are the same category Body, Heading, Sans and Mono? First, what Body means here? I think we should choose between Serif, Sans and Mono on one side and, on the other side and... not sure about body and heading. A heading should be a paragraph style. Maybe I'm wrong, but I can't understand the use of Face role. One thing is a face and the other the role.
> What about adding underline with bold, italic and small caps?
> I'd like to see two different dialogs, one for Paragraphs and the other one for A few words. I mean, when choosing one or the other, fields will change as needed.
> How is the key added? Similar to the keyboard shortcuts screen?
> The "Use Emphasis" link is not clear.

**S09 · Styles**  `SPEC › S09 · Styles`
> ¶ _“Styles belong to the book, so it prints the same anywhere; "Save to my styles" also add…”_
>
> Hmm... It's Ok that not everybody sees the same styles when writing (although I'd prefer they all used the same), but we have:
> - Styles, that we are defining here
> - How they are shown at render time in the app
> - How they will look in the printed book or PDF
> This is too much. Could we simplify it? How to set all three things apart? Styles per book, styles per app, styles per output...
> When creating (or editing, if possible) a style, it must be clear that this view is how it will be seen in Libreto, not when exporting (there are options for that).

**S10 · Ask while typing**  `SPEC › S10 · Ask while typing`
> ¶ _“Whether the box thinks you are asking a question decides what is preselected. The quest…”_
>
> Yes, but what about other languages?

**S10 · Ask while typing**  `SPEC › S10 · Ask while typing`
> ¶ _“With no AI connected there is no AI actions group, and the last row is gray and reads "…”_
>
> I'd like to see it live. Something tells me we'll find some issues.

**S11 · Ask, a conversation**  `SPEC › S11 · Ask, a conversation`
> ¶ _“When a question is asked, the conversation opens in the side panel, beside the text, no…”_
>
> An animation moving from ask panel to chat?
> That clock icon is not easy to understand. What is it, a list of chats, a search box for older chats (which could be useful, it's becoming like a web AI chatbot)?
> What if right panel had some contents?
> What if I close the chat box and click ask again? Is there a way to just open the chat(s), now it has its own place?
> So, to use Claude, we need to have Claude Desktop installed and open? But could we keep conversation here? Will it appear as a new chat in Claude Desktop? Then, will older chats not originated in Libreto appear in Libreto? We need to make clear how Claude and other bots will work.

**S11 · Ask, a conversation**  `SPEC › S11 · Ask, a conversation`
> ¶ _“Answers point at the book. A chapter link moves the page (Back returns); a name opens i…”_
>
> "a name opens its entry in this same panel".
> Does it mean Codex or whatever takes the place of the chat? How to come back then? Same as left panel has Text, Research and Codex (or similar), shouldn't right panel be like that? Or show it on the left panel? I don't know.

**S11 · Ask, a conversation**  `SPEC › S11 · Ask, a conversation`
> ¶ _“Every suggestion stores the text it was based on. If that text has changed since, the c…”_
>
> So the system realizes that. For example, the user asks "do this line harder", the AI gives an option to be accepted but the user, free as a bird, changes it manually by that thing or another thing. Do the system detects it at the moment? Same as when Claude tells you "run this command" and when you run it it notices and continue its work?

**S12 · Quick look and the side panel**  `SPEC › S12 · Quick look and the side panel`
> ¶ _“Ctrl+click a name in the text, or right-click it and choose Look up, and a small card a…”_
>
> Ctrl+click is good, but what if the text is a URL? Sometimes clicking is useful to edit it and Ctrl+click just opens the page. BTW, should we have an internal browser to do the research? Otherwise, the user must be going back and forth through two apps copying and pasting.
> How to know what is Ctrl+clickable?
> What's the difference between "Ask the AI" and clicking the Ask button? Where does the chat appears in each of both cases?

**S12 · Quick look and the side panel**  `SPEC › S12 · Quick look and the side panel`
> ¶ _“The same panel shows other things beside the text. Choosing a Research topic puts it th…”_
>
> Is it possible to get to split reading another way or we always need to Ctrl+Click an element, search for a chapter in the results, etc.? Split reading should be very easy to do, like something absolutely expected: you search something and you open it to the side. I understand, the panel part can't be edited. That is not fair... If you have the screen split you usually need to do both things. Maybe we can have a split screen that takes ALL the screen with the same book twice, in two editable text panels. So it is nice to get there through more than one way, but an "Open split view" button can help get there easily, especially when there is some text contradiction.

**S12 · Quick look and the side panel**  `SPEC › S12 · Quick look and the side panel`
> ¶ _“A link to the text moves the page and Back returns; a link to another entry moves the p…”_
>
> "Alt+← and Alt+→ walk both." What does it mean? They both follow the same back list? I don't see it, what if someone clicks one of the buttons? The back list gets broken.

**S12 · Quick look and the side panel**  `SPEC › S12 · Quick look and the side panel`
> In the split view with chapter 7 and chapter 2, isn't it possible to go to chapters 1 or 3 by scrolling in the right panel?

**S13 · Show names and styles**  `SPEC › S13 · Show names and styles`
> ¶ _“Ctrl+Shift+A, or Show ▾ ▸ Show names and styles in the status bar, lets the page show w…”_
>
> So marks and styles are exclusive? Is it clear for the user? Is it like a radio-box in the menu? I mean, this or that, but not both?
> About styles being shown at the left margin, what if there are more than one? Even a word can be bold and italics at once.

**S13 · Show names and styles**  `SPEC › S13 · Show names and styles`
> ¶ _“Provenance is shown the same quiet way. A sentence that the AI wrote, that you accepted…”_
>
> Could it fill the text with too many provenance lines, which can be overlapped?
> Is the "story of a paragraph" visible somewhere? I mean, the writer can see how much text is written by AI, but which text? How to know, just in case the writer wanted to delete all AI texts, for example, and rewrite things?
> Maybe when showing tinted names, hovering should do the same as Ctrl+click in the regular view? I don't know. I still don't know how to find what is ctrl+clickable when text is not tinted.
> If Alt has issues, should we replace Alt by Ctrl? Maybe pressing and holding for one second?

**S13 · Show names and styles**  `SPEC › S13 · Show names and styles`
> Again, what if there are more things apart from names, places, things and motifs? Maybe Codex evolve in multiple ways...
> What does the "Show" button at the bottom bar has to do with this?

**S14 · Everything open, the text in the middle**  `SPEC › S14 · Everything open, the text in the middle`
> ¶ _“The inset is the honest version at 1280 px. There the Navigator and the side panel need…”_
>
> We need to have a name for fobth panels. Navigator is fine, but what about the right one? Reference panel? Or something similar.
> Not sure if panels should be closed with Esc. Esc was for other things, right?

**S14 · Everything open, the text in the middle**  `SPEC › S14 · Everything open, the text in the middle`
> ¶ _“Changed from draft 7: the chapter list and Reference panel became the Navigator and the…”_
>
> You say navigator 280 px and side panel 350 px, but I see the left one wider than the right one.

**S14 · Everything open, the text in the middle**  `SPEC › S14 · Everything open, the text in the middle`
> We need to see what happens when you resize the window to stretch its width. What resizes, what disappears...

**S15 · Focus and the sprint**  `SPEC › S15 · Focus and the sprint`
> ¶ _“A sprint is started from View ▸ Sprint (25 minutes by default) and adds one thing to Fo…”_
>
> I didn't know about sprints. Is it your idea? Not bad, if we have a way to show it.

**S15 · Focus and the sprint**  `SPEC › S15 · Focus and the sprint`
> Not bad. But make sure the dialog is not closed if the writer doesn't notice it appeared. The writer could continue writing when it appears. Some sound could help ("Tada!").

**S16 · Notes while you write**  `SPEC › S16 · Notes while you write`
> ¶ _“In the Text view a note is written where the sentence is. Select words and press Ctrl+S…”_
>
> Why not the other way? Enter adds a new line and Ctrl+enter adds the note.

**S16 · Notes while you write**  `SPEC › S16 · Notes while you write`
> ¶ _“Someone else's note is quieter. A note from Marta, Teo or the AI shows as a hollow gray…”_
>
> Wasn't tint something related to showing Persons, Places...? Could they be mixed at some time? Are at least colors different?
> But review margin and right panel can collide, right?

**S16 · Notes while you write**  `SPEC › S16 · Notes while you write`
> ¶ _“Which notes the gutter shows is a choice in the status bar's Show menu: Notes: Mine (th…”_
>
> Gray bubble is strange, it doesn't look the same as the orange one. About the orange one, the line crosses it and breaks the "1".

**S16 · Notes while you write**  `SPEC › S16 · Notes while you write`
> Check boxes in Show menu are too vertical. Let's make them horizontal as always and same in all the app.
> Whole book and one chapter should be exclusive, not a check box but rather a switch or similar.

**S17 · The Review margin**  `SPEC › S17 · The Review margin`
> It looks complex...Too many different items: filters that are not exclusive, collapsed notes, a summary, out of date, hidden chats... How will this be shown if I click on them? Also, what is Page and List? Here is the button to import from another version too... That is dangerous, someone could start adding versions to compare and then it is unclear which is the right text and which version those notes were for. I think we need to rethink and simplify it again.
> Oh, I just saw what review as a list is, just below.

**S18 · Review as a list**  `SPEC › S18 · Review as a list`
> Ok, but I just see the list, I expected to click on one item and see the problem somehow, without the need to go back to text.
> Why, if Marta's review is selected, Teo's comments are there too?

**S19 · Review all**  `SPEC › S19 · Review all`
> ¶ _“The keys act on the card only while it has focus. Clicking in the text lets you type, a…”_
>
> So, if you don't click Edit but you just edit, how does the card react to that?
> I don't like the keys shown in the buttons if we don't do that anywhere else in the app.

**S19 · Review all**  `SPEC › S19 · Review all`
> Revert this round must come with a big alert! Or a lot of work can be undone.

**S20 · A reader's copy comes back**  `SPEC › S20 · A reader's copy comes back`
> Looks good. Let's see how it works.

**S21 · Readers' changes in the text**  `SPEC › S21 · Readers' changes in the text`
> I hope it can work, but I'm not sure... Again, we already talked about Review process.

**S22 · Send a copy**  `SPEC › S22 · Send a copy`
> I don't know how you'll manage "Mark my changes...". What other options are there for notes and AI notes?
> How many versions are stored and how often?
> About libreto format again, do we keep it as a folder? Or could we convert it into a zipped file like docx or xlsx... Maybe something that can be easily shared, with .libreto or similar extension. But then, how and where are other versions stored inside a document. Can they be deleted from there once they are in? How are they stored? As docx files inside the libreto file directory structure? Or just the differences computed?

**S23 · Undo and Revert**  `SPEC › S23 · Undo and Revert`
> I don't get images 2 and 3 (when they appear).

**S24 · Board view**  `SPEC › S24 · Board view`
> What are storylines?
> Is Navigator needed here? How is horizontal scroll handled here?
> Shouldn't Add to review be automatic? What if a lot of things move around? Many things should be noticed...
> What should be shown in the scene panel? We must think more of it.

**S25 · A Codex entry**  `SPEC › S25 · A Codex entry`
> Why the select wit the "Person" text?
> What are those notes? Can we add more? Or there are only two of them, one for AI and the other one not?
> Appears, facts, open questions and threads look good here, but there could be hundreds of them. How can this page be useful?
> We really need a way to do this: I am the writer and want to read what the system knows about a person. But I also want to add new info for that person. For example, I want that in chapter 10 that person does something. But I don't want to write chapter 10 yet, so I want to make it a note. How do I do it? Do I create that chapter and write a note into it? Do I add something to research? Or do I take a note in Codex? I want to be able to take notes, to anticipate things, to generate new stuff before writing it... How does it work with the board, the text, the notes, the research? I think we still don't have it clear how info is moved from one place to another to make it really useful for the writer. We need to find out writer's processes and ways to help him working on the book. Things must be easy to do, to find and to learn. Everything intuitive, we need to know which kind of things the writer needs to do.
> Again, we need to redefine Research, Codex, the book, notes, the board cards...
> There are writers who first write and others that first plan and everything in between. Every flow must be allowed and well implemented.

**S26 · The Brief**  `SPEC › S26 · The Brief`
> ¶ _“"Fill in by interview" asks a few questions and proposes fields. A proposed field appea…”_
>
> The interview can be good, but the book is a living being. Everything talked with the writer in a chat is susceptible to be part of the brief, the codex, the research... As I told you, we need to improve the relationships between Research, Codex, Notes, Book, etc. and we must add the chat or Ask button. Chats with AI are a big part of it. We need to make a set of rules that stores all info in the right place, wherever it comes from: text, research, chats... Research and chats should be more related. I think I also talked about a possible browser for research inside chats and research. Info must be easily added from chat or web research. An instruction from the writer to store something must be followed, and even things that are not explicitly said.
> Not sure if "What the AI may do in this book" should be here.

**S27 · A research topic**  `SPEC › S27 · A research topic`
> ¶ _“Research is the writer's own material: things you gathered about the world of the book.…”_
>
> I don't get the Inbox yet. Adding things should be easier. Even a browser in the app could help.

**S27 · A research topic**  `SPEC › S27 · A research topic`
> ¶ _“A topic is connected to the book in two ways. Codex names typed in it (Lena, the Blue L…”_
>
> What if Lena is a character but also an old woman that appears in some research document that has nothing to do with the book?

**S27 · A research topic**  `SPEC › S27 · A research topic`
> It's not clear how to add things to the inbox, it should be much easier.
> About "Add to the Codex as a fact of...", what does Codex do with that? That is info in the Codex that is not from the book. Will it generate some note at some place saying "Lena had to do this and she hadn't yet"? Maybe we would need a place where everything missing can be found. It should be like AI notes, that already exist, but they should automatically appear and disappear when something is fixed. But for something that is not a small fix, like "Lena must be more aggressive", which is important for all the book, how do we handle that kind of feedback? Do we have a place with more generic feedback can be found? Even if the user is not the source of that, it could be the AI saying "Lena should be gaining some strength around chapter 4 or the power at the end will be too sudden". Again, I think we need to redo what the writer added, what he wants to be added, what AI detected and how and where to show it, what is research, what is static Codex from the text, should Codex include notes or research topics knowing they are not yet in the book? How to quickly add info for a later chapter like "I want that Lena gets stronger". What I want is that the writer is free to add things and notes when he gets them on mind and that Libreto or the AI organize that info in a way that is useful for him: adding notes to the right places, having them on mind to tell the writer... For example, the AI could keep track of many things and, when the writer is stuck or rather when chatting about something specific, the AI can tell him "Remember you wanted the character to be stronger later, maybe you should be preparing this". And help the writer add it to the right place or, if the writer changes his mind, then delete that restriction. So, there must be a place where the AI can go to get extra info for the book, but that info must be accessible for the writer too, especially if he added that info, but also if it comes from other sources or are AI ideas. It's like writing a parallel book, where ideas and "I want to do"s are, and contradictions are found, the AI as an editor corrects or suggest things... I think we need to rethink the ways info moves through the app. It must be VERY easy for the writer to take notes and to use them at the right places and be noticed of missing things or things to rework. Even a TODO list that the writer + AI keep updated, but that shows up at the right moment. For example, the writer takes a note, like a TODO: "This character must be stronger", then the writer writes at some place of the book "Lena started crying" and the AI can say "It's OK, but at this point maybe she should already be stronger". Info must flow in a very natural way, without bothering the writer. Maybe a button to "analyze what I have for now" could do that job anytime. Since all info will be indexed, it won't duplicate work, it will only find new things. But for that to work, AI or libreto scripts must be working on the background while the writer creates new text or deletes or edit old text. That way, Codex or how we want to call the indexing engine can be updated and know everything about the book even before the writer continues writing and notices he made a mistake.
> Do you understand what I mean? We need to make all this feel natural and intuitive and not bothering (unless the writer wants a lot of help from AI). It should be the work of AI to organize all info and let the user focus on what is important, not having to assign things to other things, link articles to characters... Al of this should be understood by the AI and keep it near the user for him to find that info easily, read everything he wants and skip what not and use it the way it wants, but the most transparent way possible. He must have all the gathered info where he expects, but the AI links things on the background and tells him when to look where if it seems the right approach.
> So all info must be accessible and it must be al written by the author if he wants to, but ALSO, Libreto must help keep, sort and understand that info in an easy way. Like a new Codex for all research, maybe? And both Codexes talk to each other? I don't know, but I want things to flow very easily and that info that was important for the writer is shown to him when he needs it, not only when he asks for it or tries to search for it.

**S28 · Find, Replace and Rename**  `SPEC › S28 · Find, Replace and Rename`
> ¶ _“Replace changes the current hit. Replace all… never replaces blindly: it opens a dialog…”_
>
> Can Ctrl+Z be pressed when a dialog is open, in general?

**S28 · Find, Replace and Rename**  `SPEC › S28 · Find, Replace and Rename`
> ¶ _“A name is not an ordinary word. When the Find field reads a name in the Codex, the box …”_
>
> How does Libreto know if a name is a Person or another thing? I mean, is AI in the process of identifying ids?

**S28 · Find, Replace and Rename**  `SPEC › S28 · Find, Replace and Rename`
> I don't like the Replace [arrow] Options [arrow] design. Let's try to make it different, but coherent in all the app. It must be a rule: all the app must keep the same artifacts and elements and a coherent look and feel. Don't reinvent things that already exist and reuse them where possible. "Only in style" allows to select more than one?
> What happened to the Regex help?
> Replace all and Rename everywhere lists should come with some warnings if the app detects something can be broken (first-aid kit).

**S29 · Versions and history**  `SPEC › S29 · Versions and history`
> ¶ _“History is File ▸ Versions & history, and also the History button in the status bar, wh…”_
>
> Should the system propose to save a version (maybe with a suggested name) before a big change?

**S29 · Versions and history**  `SPEC › S29 · Versions and history`
> ¶ _“The list is grouped by day, and under each day by activity block, a stretch of work wit…”_
>
> Is this like a git diff? How does it work with paragraph identification? Are there specific algorithms for that that we can use? GitHub usually struggles with things moved before or after other things. Can we have a solid and well-performing algorithm that allows us to keep versions as just diffs? Or it is too dangerous?

**S29 · Versions and history**  `SPEC › S29 · Versions and history`
> ¶ _“The field at the top searches the past, not the present. Typing a phrase finds it in th…”_
>
> We should learn from tools like Time Machine. How to keep versions, how to restore things, how to store and query and show info in an efficient way...
> Things must work as a naive user would expect, making the complexities of it totally transparent.

**S29 · Versions and history**  `SPEC › S29 · Versions and history`
> Why do we still see Text, Board and Pages when a "window" or whatever is over the screen?
> Even doing it easy, this process can be hard to do without breaking or fear of breaking anything. AI should be very near nere to help with text requests: "I deleted that part, but I want it again, can you help me?". Libreto can do everything the user can do, so the AI could return that text back AND tell where/if that affects other parts, which should also be shown if it's the user who does it.
> "Ask" should always be able to return to old parts that were deleted if the user ask for.

**S30 · Changes since**  `SPEC › S30 · Changes since`
> ¶ _“Show changes, on an activity block in History or from View ▸ Show changes since…, draws…”_
>
> With Only changed, the rest of paragraphs are folded, but can they be viewed and unfolded? "---13 paragraphs---".
> Can multiple versions be compared with today? For example: all the changes I made last week.

**S30 · Changes since**  `SPEC › S30 · Changes since`
> ¶ _“Inline, words taken out are struck through and words put in are underlined and tinted; …”_
>
> Are style changes shown here too? For example, Word has a lot of complex things to show when something changed. Here we control styles very well (no simple underline exists, no font size can be changed if it is not part of a style...), so it should be easier.

**S30 · Changes since**  `SPEC › S30 · Changes since`
> ¶ _“Hover a paragraph and Restore appears: it puts that paragraph back as it was at the sta…”_
>
> Yes, but what if I want it restored but with changes? Must I just restore it and later find it and modify it or I can take "my" new version of it by just deleting the old text and write mine? I know it makes things harder to control, but maybe a writer sees both texts and wants to make a new mix of both at the moment. I mean, what if a paragraph has a lot of changes and only one is wanted to be restored? In this case, updating some text and clicking Done should keep the rest as of today. That idea must be made clear, that "Done" means the changes you did in this screen are kept and the rest is as it was before opening this screen, so today's version.
> So "hover a paragraph" could be better "hover a text change" and maybe a small dialog should be shown floating without covering the text, allowing to get old version back, keep new or maybe even edit it. The old and new text must be clearly stated.

**S31 · Pages**  `SPEC › S31 · Pages`
> See? Here it's weird to see Codex and Research...
> I'd like to see the rest of windows derived from here.
> Where are copyright, dedication, etc. info filled in? Does the regular zoom works here? Is there a full-page view of the result? Maybe only with zoom or one/two pages view. One thing that was useful in Word was the ability to zoom out and see a lot (30, for example) of pages at once. That way you could detect pages with only one line or word, texts or notes you put in bold (that shouldn't happen here if the user knows how to add notes) and things out of place. Since here format is correctly applied to all the book, it shouldn't be a so big problem, but a way to see a lot of pages at once can give the user a sense of control.
> Do clicking on "Half-title" opens that page (unless I click on the checkbox)?

**S32 · Pages, an element clicked**  `SPEC › S32 · Pages, an element clicked`
> ¶ _“In Pages you edit what you see. Click the chapter heading on the spread and it gets an …”_
>
> That's a good addition! But what if we don't have any chapter yet and I want to define how chapters will look? Is there a way to edit a random element of the book?
> "Chapters start on a right-hand page" should only be shown if a two page layout is selected. Maybe someone only wants to print it in A4 in one side.

**S32 · Pages, an element clicked**  `SPEC › S32 · Pages, an element clicked`
> ¶ _“These settings belong to the theme, so they apply to all chapter openers, not just this…”_
>
> Reset to Classic means "Reset to default"? Or it is the selected theme?
> If you unnumber a chapter (for example, prologue) and you go back to the book, is that kept? Shouldn't it be shown as unnumbered chapter style or something like that?

**S32 · Pages, an element clicked**  `SPEC › S32 · Pages, an element clicked`
> A question out of topic: can we import or drag and drop images into a book text when writing? Do they become figures or similar?

**S33 · Book details**  `SPEC › S33 · Book details`
> ¶ _“File ▸ Book details… is the one place for facts about the book rather than its pages. T…”_
>
> Is a pen name a pseudonym? Some users will write for contests and prizes. Each one has its own rules. It is VERY important that no user info is in the exported file if the book is being exported for a contest with a pseudonym, for example. Others use "Lema" that I'm not sure if are to replace author or author and title... We should research a little for this.
> When you say ISBN you mean this tool could be used by editors, for example. Are we ready enough for them or they will use other specialized software for it? Maybe in the future...

**S33 · Book details**  `SPEC › S33 · Book details`
> ¶ _“The second tab, Language & typography, decides how the book is written and set. The boo…”_
>
> This sounds very good, but it also looks dangerous. A wrongly put dash could break the algorithm that changes from English to Spanish dialogue and quotes. I mean, are we only fixing the printed version or are we also making the book correct?
> By the way, Spanish quotes « » are expected in Spanish books, but they are not accessible from the keyboard. Which solution do we offer to the writer for this? Allow them to write "" and change them at the end? Just "Ask" to the AI? A preprocessing step that checks everything? A  book can have a lot of errors. Do we have that previous step? We should have a list of usual suspects and help fixing those when the user asks for or sometimes at the beginning of a session, Libreto could propose that: delete double spaces (which actually could be prohibited by default) or ". \n" (which could be fixed by default) o "\n Text" (which could be autofixed). We need to think about autofixing formatting things that are clearly errors and about tooling to do a pass to fix all those things, asking the user about them.

**S34 · Export and Print**  `SPEC › S34 · Export and Print`
> ¶ _“Export… (File ▸ Export…, or the button at the foot of the Book layout panel) is one dia…”_
>
> But opening and configuring the pages part is a pre-requisite before exporting?

**S34 · Export and Print**  `SPEC › S34 · Export and Print`
> How do you choose to print in A4 instead of Letter? Can double spaced and notes be selected on each own, not all together?
> Why do you choose Chapter 7? Is the current one? What if another one is wanted? About pages, that means we come from the Pages view, right? Otherwise, we don't have pages. Is there a preview of what will be printed?

**S35 · Bring in a Word manuscript**  `SPEC › S35 · Bring in a Word manuscript`
> ¶ _“A writer arriving with a manuscript in Word chooses Bring in a Word manuscript… on the …”_
>
> Will we be able to import from other type of files, using AI to detect structure? Maybe PDF, txt, MD...

**S35 · Bring in a Word manuscript**  `SPEC › S35 · Bring in a Word manuscript`
> ¶ _“Styles the writer made in Word are matched to Libreto styles: ‘Letter body’ becomes a n…”_
>
> Ok, but how do we now that Letter body is Letter and Inner voice is Thought? We need an LLM here, right?
> I never understood how Word manages notes, tracked changes, reviews... So I trust you, but I'd like it explained to me.

**S35 · Bring in a Word manuscript**  `SPEC › S35 · Bring in a Word manuscript`
> ¶ _“After Import the book opens, and a card at the top of the Navigator says what Libreto r…”_
>
> So there is an initial review of all the doc before importing, typos included?

**S35 · Bring in a Word manuscript**  `SPEC › S35 · Bring in a Word manuscript`
> Not sure about the flow: "Add all to the Codex", is there any other option? About typos, why not allow reviewing now or reviewing later? Same with notes: just "Add notes" and "Add findings as notes (typos, etc.)" or whatever. Or just "212 possible typos. They will be added to review" or similar.
> What is "Start" in "Start -> Bring in a Word manuscript"?

**S36 · Statistics, goals and shape**  `SPEC › S36 · Statistics, goals and shape`
> ¶ _“Statistics opens from the word count in the status bar or View ▸ Statistics, as a sheet…”_
>
> Why sheets keep showing "Text", "Board" and "Pages"? It looks confusing. It should be clear it is something over the app, like a dialog, maybe with a border of the rest of the app darkened or blurry.
> Not everyone works with goals and it can add an extra pressure.

**S36 · Statistics, goals and shape**  `SPEC › S36 · Statistics, goals and shape`
> ¶ _“The Shape tab looks at the book rather than at the days. One column per chapter shows h…”_
>
> What are "chosen characters"? Why Kit and not Lena? Who decides what are stats?
> Does hovering show numbers? Like number of words by sentence.

**S36 · Statistics, goals and shape**  `SPEC › S36 · Statistics, goals and shape`
> How can someone know what is a "regular" number of words for a book, for a chapter or for a day of writing?

**S37 · Settings, AI**  `SPEC › S37 · Settings, AI`
> ¶ _“Tools ▸ Settings… (Ctrl+,) opens the one Settings window; the AI section holds everythi…”_
>
> Will there be a way to connect our app to Claude Desktop or Claude account? Maybe a Claude Project? I'm not yet sure it is possible without an API key. We have the OpenAI option.

**S37 · Settings, AI**  `SPEC › S37 · Settings, AI`
> ¶ _“The disclosure is a live line, not a warning box: "This book: 1,204 AI words, 2.2 % · R…”_
>
> How can AI words be counted while working? I hope you have an algorithm for that.
> Maybe in the future we should add even local models to be used.
> "with a key, ≈ 2 € / month" only makes sense if key added.

**S37 · Settings, AI**  `SPEC › S37 · Settings, AI`
> If Claude Desktop is not open, we must show how to open it, maybe not everybody knows how. Also, when first installing Libreto, it all must be explained somehow.

**S38 · An agent at work**  `SPEC › S38 · An agent at work`
> ¶ _“While the agent works, a chip appears in the strip beside Review: "✦ Claude Code · draf…”_
>
> How has this process started? By chat? I mean, why is it writing chapters 12-14?

**S38 · An agent at work**  `SPEC › S38 · An agent at work`
> ¶ _“Nothing the agent writes lands in the manuscript text. Edits to existing text arrive as…”_
>
> I can see the new scenes in blue in the navigator, but are they also shown blue in the text somehow? Is there only one option to accept or reject all? Or the user can overwrite part of the text? Do we have a way to show AI-written words like we can show styles and other things?

**S38 · An agent at work**  `SPEC › S38 · An agent at work`
> Sometimes Claude Desktop asks for logging in again. If we can connect to Desktop but it can't connect to the account, we should tell it to the user with instructions.
> Why is there the "Change the text directly" check box if it can't be marked?
> I don't understand how the scope and quotas are filled or what exactly they mean or even when this dialog appears.

**S39 · A draft from an agent**  `SPEC › S39 · A draft from an agent`
> ¶ _“A scene written by an agent opens in the page like any scene, so the writer reads it in…”_
>
> So the user needs to accept it first? All of it?
> When does Libreto gets the order to draft a scene? Just by adding a card or a card plus "draft the scene with AI"?

**S39 · A draft from an agent**  `SPEC › S39 · A draft from an agent`
> ¶ _“The writer can leave notes on a draft exactly as in the book: an amber tint behind the …”_
>
> I like it, I think. How can the writer know he can write notes before accepting? I mean, how is this flow understood by the user? Some tips, some help or instructions?
> What if AI only adds some paragraphs or part of a scene? During a chat, the user asks to fix some things and the AI does it. Would it work the same? In this case, it won't appear in the navigator, so a paragraph or part of it should show the changes to be accepted, rejected or edited. This must be a more generic process, since AI will be fixing or editing things during all the writing process, so we should have a standard way that is intuitive here and always.

**S40 · AI activity**  `SPEC › S40 · AI activity`
> ¶ _“In the book: how much of the text is still the AI's. The total ("1,204 words of 54,300 …”_
>
> It's a shame the exported report can be edited... I mean, it would be nice to have a way to ensure a book hasn't been written more than an X percent by an AI.

**S40 · AI activity**  `SPEC › S40 · AI activity`
> ¶ _“Sessions: each agent session with its goal and what it changed. A running or finished s…”_
>
> It's hard to know what is a session. Also, how is this translated in Claude chats? If we could even connect to Claude Desktop, how all chats in Libreto will be converted into Claude Desktop? A Claude project with threads? Will they be parallelized into Libreto somehow? We need first to know if that connection is even possible.
> Can we compute the cost of each single request to the AI? Do we show sessions as a whole or each chat turn with its cost? I mean, this will look as a summarized AI chat session. I don't know if it can be useful here. What would it be? A summary like "The user asked for a small change"?

**S40 · AI activity**  `SPEC › S40 · AI activity`
> How to know what would you revert with the button? Some preview?
> Or if only part of the original changes can be reverted?

**S41 · Settings**  `SPEC › S41 · Settings`
> ¶ _“Tools ▸ Settings… (Ctrl+, ; also Edit ▸ Settings on Linux) opens one window with two sc…”_
>
> So settings are for the app, for all books or for this book? Must all settings be in the same place? Isn't it confusing?
> I see "Language, title..." and a link. Doesn't it mean things are not clear enough?
> Any "Reset" button to return to defaults?

**S41 · Settings**  `SPEC › S41 · Settings`
> ¶ _“The search box looks in both scopes and every section at once. Typing "chapter heading"…”_
>
> Weird finding in both types at the same time...

**S41 · Settings**  `SPEC › S41 · Settings`
> I don't like these mixed settings. I think app should be in one place and document settings in another one. But I don't know how. Can we rethink it again?
> Page color is weird with just a radio box with three buttons.

**S42 · Reading & seeing**  `SPEC › S42 · Reading & seeing`
> ¶ _“Settings ▸ Reading & seeing gathers everything that changes how Libreto looks and reads…”_
>
> Should accessibility settings be apart?
> I think underline is too thin to even view the color.
> What does it mean a "system size"?

**S43 · Help, tips and tutorials**  `SPEC › S43 · Help, tips and tutorials`
> ¶ _“Help is a floating window opened with F1 or the Help menu. It opens on the topic of wha…”_
>
> How can "Show" button be focused with the mouse? I mean, if it's with the keyboard, OK, but with the mouse it can be a random thing.
> When anything on the interface or functionality is modified, we need to update the help (including the line drawings).

**S43 · Help, tips and tutorials**  `SPEC › S43 · Help, tips and tutorials`
> When do tips appear? And tutorials? Can they come up inside an AI chat conversation? For example: "How can I review errors?" and the answer shows a button with "Show me the tutorial" or similar.
> Do tips appear over all? For example, over navigation or panel?

**S44 · A long book and long names**  `SPEC › S44 · A long book and long names`
> ¶ _“A book of two hundred chapters is still one list. Parts are collapsed to one line each …”_
>
> It's OK that long titles are cut in the navigator, but not in the text.

**S44 · A long book and long names**  `SPEC › S44 · A long book and long names`
> Now I see you doing multiple parts with their own prologues, I'm thinking about a multibook document. For example, the writer writes one book and then wants to continue with the next one. One option would be to use the same file for all. That way, Codex and context are kept for all books. It does not look ideal, but in that case, could a second book include somehow the first book's Codex or similar?
> In a very long book with many chapters, what if you lose the one you are working on? Is there a way to find it in the navigator? Maybe it's not needed, but I mean something similar to "Go to Today" in calendar apps. I think clicking on the breadcrumb should also take the text to the place.

**S45 · Zoom, interface size and window width**  `SPEC › S45 · Zoom, interface size and window width`
> In a so wide screen, shouldn't it be used to increase UI and text size (if the user does it, of course)? So all the screen is used if needed.
> I understand Ctrl++ and Ctrl+- changes vooke text size.

**S46 · When things go wrong**  `SPEC › S46 · When things go wrong`
> ¶ _“Libreto never shows a calm "Saved 19:32" while nothing is being saved. If the folder di…”_
>
> It should be shown more clearly, almost like when an enemy hits you in a video game, with the screen red XD

**S46 · When things go wrong**  `SPEC › S46 · When things go wrong`
> ¶ _“After a crash, the next start says "Recovered 43 words after Libreto closed unexpectedl…”_
>
> I hope recovery works much better than Word, which gives you a lot of versions and you never know which one to keep.

**S46 · When things go wrong**  `SPEC › S46 · When things go wrong`
> What is going to be merged, the differences between two texts, etc. need to be shown in a very easy way. Users don't need to understand how git works. So each time something unexpected or expected, like comparing versions, happens, the user must know what will happen.
> The cloud example is good, it must be explained what just happened and how to fix it. Same with a project open in another computer (btw, how do you know that?).

**S47 · All the menus**  `SPEC › S47 · All the menus`
> ¶ _“Every menu of the menu bar is opened at once so that anything a writer might look for c…”_
>
> I don't get how to change between the three Navigator settings. Anyway, check what I said before about views and navigator sections in case we change it.
> What about the zoom? All in one line??
> Does "Clear style" means "Plain"?
> What are "Language of this passage" and "Book layout"?
> How does "Check spelling" works? And "Language & typography"?
> Does "Keys here" mean "Keys available here"?

**S47 · All the menus**  `SPEC › S47 · All the menus`
> ¶ _“Below are the right-click menus for six places: text with a selection, text without one…”_
>
> What is "Open beside the text"? Does "Not numbered" mean "Convert into not numbered"?

**S48 · Settings, Keys, on a Spanish keyboard**  `SPEC › S48 · Settings, Keys, on a Spanish keyboard`
> I don't get Next mark and previous mark in the same line.
> If Ctrl+click is already decided, there is no need for those warnings and check box.

**S49 · Empty places**  `SPEC › S49 · Empty places`
> How do you create a Codex entry?
> I don't get where Review message appears.

**Questions**  `SPEC › Questions`
> ¶ _“No modes (one window, Navigator sections, three views, Review as a toggle), or the four…”_
>
> We must decide with the rest of comments.

**Questions**  `SPEC › Questions`
> ¶ _“"Codex", or a plainer name (Story bible, Cast & world)? A five-person test would settle…”_
>
> I've seen Bible in other apps. Codex would be "ours".

**Questions**  `SPEC › Questions`
> ¶ _“Plain words (Accept / Reject, Fixed for you, Leave as is, versions, Italic and Bold lab…”_
>
> Yes, ok. Italic and Bold have a counterparty as Emphasis and Strong or similar?

**Questions**  `SPEC › Questions`
> ¶ _“Marks by shape (wavy, dashed, thin, tint): right, or too busy?”_
>
> Right, but underline is too thin and hard to see.

**Questions**  `SPEC › Questions`
> ¶ _“Others' notes in the text as hollow bubbles, with Show ▸ Notes: Mine / All / None: right?”_
>
> I think so.

**Questions**  `SPEC › Questions`
> ¶ _“Readers' changes inline (per change, per reader) instead of draft 7's two columns per p…”_
>
> I liked the two-column view, but if they are too long, it can be hard to see.

**Questions**  `SPEC › Questions`
> ¶ _“Undo and Revert as two words for two acts: acceptable?”_
>
> Yes.

**Questions**  `SPEC › Questions`
> ¶ _“No bell; messages stay until you have typed on, then go to History ▸ Today: right?”_
>
> Hmm... I thought we had to close them. If you type too fast it can be easily missed.

**Questions**  `SPEC › Questions`
> ¶ _“Styles in the book with one look, your writing font apart: right?”_
>
> Yes.

**Questions**  `SPEC › Questions`
> ¶ _“Play and Paper in version 1: shown as "later" (as drawn), or minimal tools for one of t…”_
>
> I don't know what you mean.

**Questions**  `SPEC › Questions`
> ¶ _“The AI through your Claude subscription first, the API key as advanced: right? And the …”_
>
> If Claude subscription is possible, much better!

**Questions**  `SPEC › Questions`
> ¶ _“The Brief at the top of the Codex: the right home?”_
>
> Read the rest of notes.

**Questions**  `SPEC › Questions`
> ¶ _“Agents' new scenes as drafts accepted whole, their edits as a review round: right?”_
>
> Read notes.

**Questions**  `SPEC › Questions`
> ¶ _“Goals visible from day one (the ring in the status bar): or only when you set one?”_
>
> When you set one. Not everybody wants goals.

**Questions**  `SPEC › Questions`
> ¶ _“The Board moves at once, with Undo, no Apply: right?”_
>
> Not yet sure... But I think so.

**Questions**  `SPEC › Questions`
> ¶ _“No Undo arrows in the strip (Edit menu and Ctrl+Z): fine?”_
>
> I preferred them to be there, not everyone knows Ctrl+Z. But they can be confusing next to Back and Forward.

<!-- SPEC-NOTES-DOC libreto-screens-d8-v1 -->
<!-- SPEC-NOTES-PICTURES
{"s-spec-s01-start~1ex2zg1":["libreto-screens-d8-v1-2026-12-09-0219-notes-img/01.png"]}
-->
<!-- SPEC-NOTES-DATA
{"s-spec-s00-the-map-of-the-whole-app":"I miss the undo/redo buttons. They were next to navigation buttons and could be confusing, but I think they were useful. We'll see if you added bold and italics buttons too. Not sure if we need them.\nI didn't see what you did with Codex and Research yet, but I'm just thinking... Can someone write to Codex things like: \"Lena is a very resolutive woman, she is always looking around, at people faces...\", etc., that kind of thing. This is between a research and what the text already says, so do we have an intermediate place to \"force\" things so that AI can also help? For example: \"Your intention in Codex/Research/Whatever was that Lena was a resolutive woman, but I can't see it anywhere\". I mean, maybe we still need to rethink again what Codex and Research are, if they are the same thing or not, if they are editable or not, what AI and Codex read from. Let's see later what you did, it's just my first idea now.","s-spec-s01-start~1ex2zg1":"How is default goal set? Where can it be modified later? Maybe people don't know what 1000 words exactly are. We could say (x words is one page approx). Or you set words and the page equivalent is shown. Or the user can choose between words or pages and the equivalency is also shown.\nAbout the letter, icon and color, I expected them to not be seen at this point. Rather an \"Edit\" or pencil icon that opens a dialog to choose between a bunch of icons or the initial or whatever and the color. Not an image at all, maximum an icon, similar to how Claude Desktop allows to change a project name and icon. That step should be possible to do later in the project settings.\nHow is \"B\" chosen for \"The Blue Lamp\"? Should the user be able to also choose the letter? I don't think so, but why didn't it choose the \"T\"?","s-spec-s01-start~1ex2zg1~q":"When Libreto opens with no project, the window holds one card, \"New project\", and a sho…","s-spec-s01-start~jrt3ys":"If the folder name is long, the gray text can not fit. I'd prefer folder choosing on its own line, not next to language.\nIf the folder is already taken, a warning should show it clearly: The name will include a 2 because there already exists a project with that name. Don't let the user create a new project by error. Give them the option to open the existing one. Simple, don't overload the screen.\n","s-spec-s01-start~jrt3ys~q":"Under the folder field, in gray, Libreto shows the folder it will create, so nobody typ…","s-spec-s01-start~1bqyc5f":"Is the sample book reset each time? Just to learn and try, but not modified? It could include a tutorial or be a tutorial in itself.\nRegarding to Word, we need a bidirectional way to import and export. Everything we can add to a Word file from our system must be thought and specified when doing that part. Same from importing. The user must be assured nothing will be lost or be told what will be kept or what can be lost if importing and then exporting. Styles, etc. Maybe they could be stored to reexport in the same way it came in.\nShould we include a brief to start? Title: The Blue Lamp. Brief [Optional]: A story about...\nThis could help AI to start something.","s-spec-s01-start~1bqyc5f~q":"The right column holds Recent projects (each with its look), \"Explore a sample book\", w…","s-spec-s02-the-empty-first-chapter~1bh47ab":"Please, things go away in a fade out: one, two, three. :-)\nIf typing is undone or the text is deleted to let it to the first state, will cards appear again?\nWhat happens with the gray Chapter title?","s-spec-s02-the-empty-first-chapter~1bh47ab~q":"A new book opens on its first chapter, empty, with the cursor already in it and the hea…","s-spec-s02-the-empty-first-chapter~77r83u":"What if AI is not (yet) enabled? The first time the app is open, for example, AI can't be used yet. The card should say it so: Start from an idea. Configure AI first. That wouldn't happen in an online version of the tool.\nA longer conversation may be usual at this point. It may not only create a brief but something else (AI help as it will be during the writing), so we must know exactly what AI will do during book writing.","s-spec-s02-the-empty-first-chapter~77r83u~q":"Only the third door uses the AI, and the spark says so. It opens the conversation in th…","s-spec-s02-the-empty-first-chapter~14v03gr":"Goals should be disabled if the writer does not want that pressure. Maybe when clicking on the words button, a shortcut to do that (also in settings). App settings decides if they are shown. Project settings the goal numbers for this project.","s-spec-s02-the-empty-first-chapter~14v03gr~q":"The status bar says \"0 words · Saved\": nothing is missing and nothing is lost, and the …","s-spec-s03-write-the-first-minute~16hft4d":"How do grammar or semantic corrections work when there is no AI? Unknown words are easier.\nWhat if a note is not in a selected text but in just a place? Is it also shown teinted somehow (a vertical line)?","s-spec-s03-write-the-first-minute~16hft4d~q":"Libreto marks four things, each with its own shape so color is never the only clue. A w…","s-spec-s03-write-the-first-minute~9z0rca":"The \"Who\" must be clear. Maybe Libreto could be the Libreto icon once we decide it (it could be an L, but different), while people can be by initials and colors (a fixed color for You?). Hovering it must show the name.\nWe need a way to show keyboard shortcuts. You sometimes paint them here and there, but I don't understand if that is real or only info for me. I'd expect them to be shown when hovering buttons, for example, so people can go learning them, but not filling the screen with them.\nGoing to next or previous when an action is expected by you (Accept, Reject...) is not clear to understand, unless the card doesn't disappear and buttons change, what would look weird. What if some change is undone with Ctrl+Z? Underline and card are reset and appear again?","s-spec-s03-write-the-first-minute~9z0rca~q":"Resting the mouse on a marked word opens one small card. It names the kind of mark, sho…","s-spec-s03-write-the-first-minute~6f3nvo":"The style is dangerous, because each word has a different width (Thought, Strong, Title...) and buttons will move around. That will also happen with page numbers and words. Is there a way to keep them at place? The only way I can see is keeping a fixed space and widths, but I don't like it...\nWith spell checking, I understand one or two (or how many?) options are shown with the cursor selecting one, so Intro would select that one. What about buttons? Currently, \"Leave as is\" looks as the selected option to be clicked too.","s-spec-s03-write-the-first-minute~6f3nvo~q":"The status bar shows the style at the cursor, words against today's goal (the ring), th…","s-spec-s03-write-the-first-minute":"The keys button would show all interesting keys? For example, if a word correction card is open, will those keys be shown there too?","s-spec-s04-the-marks-up-close~w8p9mv":"Agent's name or better agent's logo.","s-spec-s04-the-marks-up-close~w8p9mv~q":"Every card carries a round initial for who it is from: L for a Libreto rule, You, M for…","s-spec-s04-the-marks-up-close":"How Change by Marta got here? Through an import of another version? We'll see it in laterscreenshots.","s-spec-s05-coming-back~iuqj3o":"In a session, a lot of things can be done, so making a summary can be complex. How will things be summarized? I don't understand what Catch up is. \"Where you were\" is exactly where the cursor is, so it can look redundant.\nCards, clipping and inbox could not be understood.","s-spec-s05-coming-back~iuqj3o~q":"It says when you last worked and how much (\"1,240 words, goal 1,000\"), then \"Where you …","s-spec-s05-coming-back~94jo7w":"With the animation.","s-spec-s05-coming-back~94jo7w~q":"The card stays until you press ✕ or type on; it does not use a timer. When it goes, a s…","s-spec-s05-coming-back~1fh2yhh":"Only if goals are enabled. Option to disable them too.","s-spec-s05-coming-back~1fh2yhh~q":"After a long gap the same card says how long it has been (\"Sunday Nov 8 · 10 days ago\")…","s-spec-s06-the-navigator-on-book~11va0go":"How are Prologue and other front and back matters parts are written? We need to make sure we know all needed parts in usual books. I mean, the order of the parts, what can exist in a front matter... We could need some research. That is also valid to formatting pages. We must give the user enough options: page numbers, dedication before quotes or after... I don't know.","s-spec-s06-the-navigator-on-book~11va0go~q":"The Navigator is the left column. At its head is a three-way switch, Book · Codex · Res…","s-spec-s06-the-navigator-on-book~m7392m":"It must be easy to discard text (with right click, for example). Even moving a scene into Discarded or Unplaced should work.","s-spec-s06-the-navigator-on-book~m7392m~q":"A long title keeps its place: it is clamped to two lines and ends with \"…\", and the ful…","s-spec-s06-the-navigator-on-book~1di1erw":"I like the unnumbered chapter. What about unnumbered parts? Or that doesn't make sense?\nHow do chapters differentiate from Front if no part exists? In left panel, I mean. Now they are clearly differentiated because of Part One. Maybe a line between Front, Contents and Back would help.\nWe'll see if we can configure scene breaks to be printed as a line, or \"***\" or a space, etc.","s-spec-s06-the-navigator-on-book~1di1erw~q":"Changed from draft 7: the section switch, Front and Back groups, unnumbered chapters, c…","s-spec-s07-the-navigator-on-codex-resea~a2oo7w":"So Threads are what I missed, the step between Codex and Research. What I want is that the user can motivate changes in the book. For example, the writer wants a character to be somehow or a place to appear. These are notes to build the book. They are not exactly research and they are not from the Codex (built from the book). Also, they can't be just notes next to a paragraph. This looks more like the brief, but in a more long and complex way. I think Codex should be read only, mainly used by Libreto and AI, while Research could change its name or include ideas for the book. Those ideas may be read by Libreto and AI to tell \"Remember you wanted to include Machu Picchu in the book and it's not there yet\", for example. It looks more part of the research and the wishes of the writer, because research must not only be \"which kind of bullets were used in WWII\" but also notes about \"how actual urgency doctors behave in a hospital\", or even \"how I want Lena to react to critiques\", so things that can be translated into the real book. In this sense, we need a way to store and keep sorted notes from the author so that they are useful and findable. I don't know if we need to create categories or let the user create \"folders\" or tags or whatever to find the things to be used in the book. And then we need to define how Libreto and AI read that info and remember the writer to use it or modify it, etc. It should be like a parallel book, with ideas here and there that can be organized (maybe AI can do that) so that they can be found. Research and Ideas (or the name we can find to it) must be more important to the user than Codex, which only reflects what the book says, in an indexed way. Discrepancies between Codex and Research must be noticed to the writer by the app, but not bothering the user every 5 minutes. Just when the context asks for it. Do you think Research and Ideas should be together in the same place? Should the brief be part of that section instead of Codex, which is taken from real book contents?\nBTW, I don't still get what's the Inbox function. I think we need to restructure Research to be a more complex and useful tool. Look at how other tools like Scrivener approach that. Research can be filled in by AI, that's where it can shine: \"How people lived in XIV century?\", \"Here is some info about day-to-day in XIV century. Do you want me to add it to your research?\". AI Ask button in research must be used for that.","s-spec-s07-the-navigator-on-codex-resea~a2oo7w~q":"The same left column changes with the switch at its head. On Codex it starts with the B…","s-spec-s07-the-navigator-on-codex-resea~puist3":"What if a word appears in more than one place in a chapter? Is it only shown once (maybe the first appearance)?","s-spec-s07-the-navigator-on-codex-resea~puist3~q":"On Book, typing in the filter replaces the list with what matches: titles and text, eac…","s-spec-s07-the-navigator-on-codex-resea":"We have People, Places, Things and Motifs. Why not other things? Are there other items than any kind of project could  need? Maybe by document type. Even images, figures, charts, etc. Codex could also serve as an index of other items.\nResearch must be kept ordered. Also, AI should be able to create things like maps, building planes, etc. They can be useful to create some things.\nOne structural question: It seems that the three modes at the top center of the page are the ones that change the setup and the big tools, but now I'm doubting. It looks like Book, Codex and Research are rather the three important blocks of the app and only when selecting Book we can have the three modes (Text, Board, Pages). I mean, maybe Book, Codex and Research should be shown as a first level while Text, Board and Pages are like a second level of Book. Is this true or I'm misunderstanding it? Everything must be clear and easy to understand. ","s-spec-s08-scene-breaks-and-structure-e~9v4b5n":"We don't have bullet points or ordered lists. How to add them? Adding a \"-\", a \"·\" or \"1\" and autodetected?\nWhat if I reject a scene break suggestion? Will it be suggested again? What if then I add a scene break there manually?","s-spec-s08-scene-breaks-and-structure-e~9v4b5n~q":"Structure is made by typing and corrected by notices. A line of only *** (or - - -, or …","s-spec-s08-scene-breaks-and-structure-e~1ofkpxm":"Is it possible to revert a deleted chapter after another chapter is added in its place? At least saying it: Another chapter was added, put it before or after  the new chapter? With both options like buttons. Or whatever, an intelligent revert.","s-spec-s08-scene-breaks-and-structure-e~1ofkpxm~q":"Structural edits never ask first; they say what happened, in words and numbers. After d…","s-spec-s08-scene-breaks-and-structure-e~1ma7nuk":"Good. Same for parts, scenes or whatever other blocks?\nI can't see the dashed guide in the chapters list. We should make it more visible as a \"ghost\" scene to be approved and an easy way to approve it also from the list.\nDeleting a scene or chapter or part should offer the option to \"Send to discarded material\" or actually delete it.\nThe notice should not disappear when typing or it can be ignored. We talked about this problem before. The notice should say clearly it has been moved to Discarded if that's the case, not deleted.","s-spec-s08-scene-breaks-and-structure-e~1ma7nuk~q":"A paste that contains headings could start many chapters at once. Libreto pastes first,…","s-spec-s08-scene-breaks-and-structure-e":"What if no one confirms \"Make them chapters\"? Are they auto-confirmed?","s-spec-s09-styles~20gv63":"Italic and Bold in the small bar are not vertically aligned.\nWhat is Not printed?","s-spec-s09-styles~20gv63~q":"Select some words and a small bar appears above them with \"I Italic\", \"B Bold\" and \"Sty…","s-spec-s09-styles~1gttw9x":"Are the same category Body, Heading, Sans and Mono? First, what Body means here? I think we should choose between Serif, Sans and Mono on one side and, on the other side and... not sure about body and heading. A heading should be a paragraph style. Maybe I'm wrong, but I can't understand the use of Face role. One thing is a face and the other the role.\nWhat about adding underline with bold, italic and small caps?\nI'd like to see two different dialogs, one for Paragraphs and the other one for A few words. I mean, when choosing one or the other, fields will change as needed.\nHow is the key added? Similar to the keyboard shortcuts screen?\nThe \"Use Emphasis\" link is not clear.","s-spec-s09-styles~1gttw9x~q":"\"+ New style…\" opens a small dialog. A style has a name, whether it is for paragraphs o…","s-spec-s09-styles~1wzfvm0":"Hmm... It's Ok that not everybody sees the same styles when writing (although I'd prefer they all used the same), but we have:\n- Styles, that we are defining here\n- How they are shown at render time in the app\n- How they will look in the printed book or PDF\nThis is too much. Could we simplify it? How to set all three things apart? Styles per book, styles per app, styles per output...\nWhen creating (or editing, if possible) a style, it must be clear that this view is how it will be seen in Libreto, not when exporting (there are options for that).","s-spec-s09-styles~1wzfvm0~q":"Styles belong to the book, so it prints the same anywhere; \"Save to my styles\" also add…","s-spec-s10-ask-while-typing~14qiuzg":"Yes, but what about other languages?","s-spec-s10-ask-while-typing~14qiuzg~q":"Whether the box thinks you are asking a question decides what is preselected. The quest…","s-spec-s10-ask-while-typing~xsq7x3":"I'd like to see it live. Something tells me we'll find some issues.","s-spec-s10-ask-while-typing~xsq7x3~q":"With no AI connected there is no AI actions group, and the last row is gray and reads \"…","s-spec-s11-ask-a-conversation~2r67fr":"An animation moving from ask panel to chat?\nThat clock icon is not easy to understand. What is it, a list of chats, a search box for older chats (which could be useful, it's becoming like a web AI chatbot)?\nWhat if right panel had some contents?\nWhat if I close the chat box and click ask again? Is there a way to just open the chat(s), now it has its own place?\nSo, to use Claude, we need to have Claude Desktop installed and open? But could we keep conversation here? Will it appear as a new chat in Claude Desktop? Then, will older chats not originated in Libreto appear in Libreto? We need to make clear how Claude and other bots will work.","s-spec-s11-ask-a-conversation~2r67fr~q":"When a question is asked, the conversation opens in the side panel, beside the text, no…","s-spec-s11-ask-a-conversation~4zmwri":"\"a name opens its entry in this same panel\".\nDoes it mean Codex or whatever takes the place of the chat? How to come back then? Same as left panel has Text, Research and Codex (or similar), shouldn't right panel be like that? Or show it on the left panel? I don't know.","s-spec-s11-ask-a-conversation~4zmwri~q":"Answers point at the book. A chapter link moves the page (Back returns); a name opens i…","s-spec-s11-ask-a-conversation~1d4h57u":"So the system realizes that. For example, the user asks \"do this line harder\", the AI gives an option to be accepted but the user, free as a bird, changes it manually by that thing or another thing. Do the system detects it at the moment? Same as when Claude tells you \"run this command\" and when you run it it notices and continue its work?","s-spec-s11-ask-a-conversation~1d4h57u~q":"Every suggestion stores the text it was based on. If that text has changed since, the c…","s-spec-s12-quick-look-and-the-side-pane~1iikxjo":"Ctrl+click is good, but what if the text is a URL? Sometimes clicking is useful to edit it and Ctrl+click just opens the page. BTW, should we have an internal browser to do the research? Otherwise, the user must be going back and forth through two apps copying and pasting.\nHow to know what is Ctrl+clickable?\nWhat's the difference between \"Ask the AI\" and clicking the Ask button? Where does the chat appears in each of both cases?","s-spec-s12-quick-look-and-the-side-pane~1iikxjo~q":"Ctrl+click a name in the text, or right-click it and choose Look up, and a small card a…","s-spec-s12-quick-look-and-the-side-pane~t2epv9":"Is it possible to get to split reading another way or we always need to Ctrl+Click an element, search for a chapter in the results, etc.? Split reading should be very easy to do, like something absolutely expected: you search something and you open it to the side. I understand, the panel part can't be edited. That is not fair... If you have the screen split you usually need to do both things. Maybe we can have a split screen that takes ALL the screen with the same book twice, in two editable text panels. So it is nice to get there through more than one way, but an \"Open split view\" button can help get there easily, especially when there is some text contradiction.","s-spec-s12-quick-look-and-the-side-pane~t2epv9~q":"The same panel shows other things beside the text. Choosing a Research topic puts it th…","s-spec-s12-quick-look-and-the-side-pane~oumgtr":"\"Alt+← and Alt+→ walk both.\" What does it mean? They both follow the same back list? I don't see it, what if someone clicks one of the buttons? The back list gets broken.","s-spec-s12-quick-look-and-the-side-pane~oumgtr~q":"A link to the text moves the page and Back returns; a link to another entry moves the p…","s-spec-s12-quick-look-and-the-side-pane":"In the split view with chapter 7 and chapter 2, isn't it possible to go to chapters 1 or 3 by scrolling in the right panel?","s-spec-s13-show-names-and-styles~zuck2w":"So marks and styles are exclusive? Is it clear for the user? Is it like a radio-box in the menu? I mean, this or that, but not both?\nAbout styles being shown at the left margin, what if there are more than one? Even a word can be bold and italics at once.","s-spec-s13-show-names-and-styles~zuck2w~q":"Ctrl+Shift+A, or Show ▾ ▸ Show names and styles in the status bar, lets the page show w…","s-spec-s13-show-names-and-styles~d7418x":"Could it fill the text with too many provenance lines, which can be overlapped?\nIs the \"story of a paragraph\" visible somewhere? I mean, the writer can see how much text is written by AI, but which text? How to know, just in case the writer wanted to delete all AI texts, for example, and rewrite things?\nMaybe when showing tinted names, hovering should do the same as Ctrl+click in the regular view? I don't know. I still don't know how to find what is ctrl+clickable when text is not tinted.\nIf Alt has issues, should we replace Alt by Ctrl? Maybe pressing and holding for one second?","s-spec-s13-show-names-and-styles~d7418x~q":"Provenance is shown the same quiet way. A sentence that the AI wrote, that you accepted…","s-spec-s13-show-names-and-styles":"Again, what if there are more things apart from names, places, things and motifs? Maybe Codex evolve in multiple ways...\nWhat does the \"Show\" button at the bottom bar has to do with this?","s-spec-s14-everything-open-the-text-in~ea2zcf":"We need to have a name for fobth panels. Navigator is fine, but what about the right one? Reference panel? Or something similar.\nNot sure if panels should be closed with Esc. Esc was for other things, right?","s-spec-s14-everything-open-the-text-in~ea2zcf~q":"The inset is the honest version at 1280 px. There the Navigator and the side panel need…","s-spec-s14-everything-open-the-text-in~1rib19v":"You say navigator 280 px and side panel 350 px, but I see the left one wider than the right one.","s-spec-s14-everything-open-the-text-in~1rib19v~q":"Changed from draft 7: the chapter list and Reference panel became the Navigator and the…","s-spec-s14-everything-open-the-text-in":"We need to see what happens when you resize the window to stretch its width. What resizes, what disappears...","s-spec-s15-focus-and-the-sprint~l1errh":"I didn't know about sprints. Is it your idea? Not bad, if we have a way to show it.","s-spec-s15-focus-and-the-sprint~l1errh~q":"A sprint is started from View ▸ Sprint (25 minutes by default) and adds one thing to Fo…","s-spec-s15-focus-and-the-sprint":"Not bad. But make sure the dialog is not closed if the writer doesn't notice it appeared. The writer could continue writing when it appears. Some sound could help (\"Tada!\").","s-spec-s16-notes-while-you-write~4110rg":"Why not the other way? Enter adds a new line and Ctrl+enter adds the note.","s-spec-s16-notes-while-you-write~4110rg~q":"In the Text view a note is written where the sentence is. Select words and press Ctrl+S…","s-spec-s16-notes-while-you-write~srojgp":"Wasn't tint something related to showing Persons, Places...? Could they be mixed at some time? Are at least colors different?\nBut review margin and right panel can collide, right?","s-spec-s16-notes-while-you-write~srojgp~q":"Someone else's note is quieter. A note from Marta, Teo or the AI shows as a hollow gray…","s-spec-s16-notes-while-you-write~sxgywd":"Gray bubble is strange, it doesn't look the same as the orange one. About the orange one, the line crosses it and breaks the \"1\".","s-spec-s16-notes-while-you-write~sxgywd~q":"Which notes the gutter shows is a choice in the status bar's Show menu: Notes: Mine (th…","s-spec-s16-notes-while-you-write":"Check boxes in Show menu are too vertical. Let's make them horizontal as always and same in all the app.\nWhole book and one chapter should be exclusive, not a check box but rather a switch or similar.","s-spec-s17-the-review-margin":"It looks complex...Too many different items: filters that are not exclusive, collapsed notes, a summary, out of date, hidden chats... How will this be shown if I click on them? Also, what is Page and List? Here is the button to import from another version too... That is dangerous, someone could start adding versions to compare and then it is unclear which is the right text and which version those notes were for. I think we need to rethink and simplify it again.\nOh, I just saw what review as a list is, just below.","s-spec-s18-review-as-a-list":"Ok, but I just see the list, I expected to click on one item and see the problem somehow, without the need to go back to text.\nWhy, if Marta's review is selected, Teo's comments are there too?","s-spec-s19-review-all~p9hdn9":"So, if you don't click Edit but you just edit, how does the card react to that?\nI don't like the keys shown in the buttons if we don't do that anywhere else in the app.","s-spec-s19-review-all~p9hdn9~q":"The keys act on the card only while it has focus. Clicking in the text lets you type, a…","s-spec-s19-review-all":"Revert this round must come with a big alert! Or a lot of work can be undone.","s-spec-s20-a-reader-s-copy-comes-back":"Looks good. Let's see how it works.","s-spec-s21-readers-changes-in-the-text":"I hope it can work, but I'm not sure... Again, we already talked about Review process.","s-spec-s22-send-a-copy":"I don't know how you'll manage \"Mark my changes...\". What other options are there for notes and AI notes?\nHow many versions are stored and how often?\nAbout libreto format again, do we keep it as a folder? Or could we convert it into a zipped file like docx or xlsx... Maybe something that can be easily shared, with .libreto or similar extension. But then, how and where are other versions stored inside a document. Can they be deleted from there once they are in? How are they stored? As docx files inside the libreto file directory structure? Or just the differences computed?","s-spec-s23-undo-and-revert":"I don't get images 2 and 3 (when they appear).","s-spec-s24-board-view":"What are storylines?\nIs Navigator needed here? How is horizontal scroll handled here?\nShouldn't Add to review be automatic? What if a lot of things move around? Many things should be noticed...\nWhat should be shown in the scene panel? We must think more of it.","s-spec-s25-a-codex-entry":"Why the select wit the \"Person\" text?\nWhat are those notes? Can we add more? Or there are only two of them, one for AI and the other one not?\nAppears, facts, open questions and threads look good here, but there could be hundreds of them. How can this page be useful?\nWe really need a way to do this: I am the writer and want to read what the system knows about a person. But I also want to add new info for that person. For example, I want that in chapter 10 that person does something. But I don't want to write chapter 10 yet, so I want to make it a note. How do I do it? Do I create that chapter and write a note into it? Do I add something to research? Or do I take a note in Codex? I want to be able to take notes, to anticipate things, to generate new stuff before writing it... How does it work with the board, the text, the notes, the research? I think we still don't have it clear how info is moved from one place to another to make it really useful for the writer. We need to find out writer's processes and ways to help him working on the book. Things must be easy to do, to find and to learn. Everything intuitive, we need to know which kind of things the writer needs to do.\nAgain, we need to redefine Research, Codex, the book, notes, the board cards...\nThere are writers who first write and others that first plan and everything in between. Every flow must be allowed and well implemented.","s-spec-s26-the-brief~1prv3l9":"The interview can be good, but the book is a living being. Everything talked with the writer in a chat is susceptible to be part of the brief, the codex, the research... As I told you, we need to improve the relationships between Research, Codex, Notes, Book, etc. and we must add the chat or Ask button. Chats with AI are a big part of it. We need to make a set of rules that stores all info in the right place, wherever it comes from: text, research, chats... Research and chats should be more related. I think I also talked about a possible browser for research inside chats and research. Info must be easily added from chat or web research. An instruction from the writer to store something must be followed, and even things that are not explicitly said.\nNot sure if \"What the AI may do in this book\" should be here.","s-spec-s26-the-brief~1prv3l9~q":"\"Fill in by interview\" asks a few questions and proposes fields. A proposed field appea…","s-spec-s27-a-research-topic~uccpv5":"I don't get the Inbox yet. Adding things should be easier. Even a browser in the app could help.","s-spec-s27-a-research-topic~uccpv5~q":"Research is the writer's own material: things you gathered about the world of the book.…","s-spec-s27-a-research-topic~bv97o8":"What if Lena is a character but also an old woman that appears in some research document that has nothing to do with the book?","s-spec-s27-a-research-topic~bv97o8~q":"A topic is connected to the book in two ways. Codex names typed in it (Lena, the Blue L…","s-spec-s27-a-research-topic":"It's not clear how to add things to the inbox, it should be much easier.\nAbout \"Add to the Codex as a fact of...\", what does Codex do with that? That is info in the Codex that is not from the book. Will it generate some note at some place saying \"Lena had to do this and she hadn't yet\"? Maybe we would need a place where everything missing can be found. It should be like AI notes, that already exist, but they should automatically appear and disappear when something is fixed. But for something that is not a small fix, like \"Lena must be more aggressive\", which is important for all the book, how do we handle that kind of feedback? Do we have a place with more generic feedback can be found? Even if the user is not the source of that, it could be the AI saying \"Lena should be gaining some strength around chapter 4 or the power at the end will be too sudden\". Again, I think we need to redo what the writer added, what he wants to be added, what AI detected and how and where to show it, what is research, what is static Codex from the text, should Codex include notes or research topics knowing they are not yet in the book? How to quickly add info for a later chapter like \"I want that Lena gets stronger\". What I want is that the writer is free to add things and notes when he gets them on mind and that Libreto or the AI organize that info in a way that is useful for him: adding notes to the right places, having them on mind to tell the writer... For example, the AI could keep track of many things and, when the writer is stuck or rather when chatting about something specific, the AI can tell him \"Remember you wanted the character to be stronger later, maybe you should be preparing this\". And help the writer add it to the right place or, if the writer changes his mind, then delete that restriction. So, there must be a place where the AI can go to get extra info for the book, but that info must be accessible for the writer too, especially if he added that info, but also if it comes from other sources or are AI ideas. It's like writing a parallel book, where ideas and \"I want to do\"s are, and contradictions are found, the AI as an editor corrects or suggest things... I think we need to rethink the ways info moves through the app. It must be VERY easy for the writer to take notes and to use them at the right places and be noticed of missing things or things to rework. Even a TODO list that the writer + AI keep updated, but that shows up at the right moment. For example, the writer takes a note, like a TODO: \"This character must be stronger\", then the writer writes at some place of the book \"Lena started crying\" and the AI can say \"It's OK, but at this point maybe she should already be stronger\". Info must flow in a very natural way, without bothering the writer. Maybe a button to \"analyze what I have for now\" could do that job anytime. Since all info will be indexed, it won't duplicate work, it will only find new things. But for that to work, AI or libreto scripts must be working on the background while the writer creates new text or deletes or edit old text. That way, Codex or how we want to call the indexing engine can be updated and know everything about the book even before the writer continues writing and notices he made a mistake.\nDo you understand what I mean? We need to make all this feel natural and intuitive and not bothering (unless the writer wants a lot of help from AI). It should be the work of AI to organize all info and let the user focus on what is important, not having to assign things to other things, link articles to characters... Al of this should be understood by the AI and keep it near the user for him to find that info easily, read everything he wants and skip what not and use it the way it wants, but the most transparent way possible. He must have all the gathered info where he expects, but the AI links things on the background and tells him when to look where if it seems the right approach.\nSo all info must be accessible and it must be al written by the author if he wants to, but ALSO, Libreto must help keep, sort and understand that info in an easy way. Like a new Codex for all research, maybe? And both Codexes talk to each other? I don't know, but I want things to flow very easily and that info that was important for the writer is shown to him when he needs it, not only when he asks for it or tries to search for it.","s-spec-s28-find-replace-and-rename~55gvnd":"Can Ctrl+Z be pressed when a dialog is open, in general?","s-spec-s28-find-replace-and-rename~55gvnd~q":"Replace changes the current hit. Replace all… never replaces blindly: it opens a dialog…","s-spec-s28-find-replace-and-rename~1mfrlze":"How does Libreto know if a name is a Person or another thing? I mean, is AI in the process of identifying ids?","s-spec-s28-find-replace-and-rename~1mfrlze~q":"A name is not an ordinary word. When the Find field reads a name in the Codex, the box …","s-spec-s28-find-replace-and-rename":"I don't like the Replace [arrow] Options [arrow] design. Let's try to make it different, but coherent in all the app. It must be a rule: all the app must keep the same artifacts and elements and a coherent look and feel. Don't reinvent things that already exist and reuse them where possible. \"Only in style\" allows to select more than one?\nWhat happened to the Regex help?\nReplace all and Rename everywhere lists should come with some warnings if the app detects something can be broken (first-aid kit).","s-spec-s29-versions-and-history~3fbt4y":"Should the system propose to save a version (maybe with a suggested name) before a big change?","s-spec-s29-versions-and-history~3fbt4y~q":"History is File ▸ Versions & history, and also the History button in the status bar, wh…","s-spec-s29-versions-and-history~1dfgpqs":"Is this like a git diff? How does it work with paragraph identification? Are there specific algorithms for that that we can use? GitHub usually struggles with things moved before or after other things. Can we have a solid and well-performing algorithm that allows us to keep versions as just diffs? Or it is too dangerous?","s-spec-s29-versions-and-history~1dfgpqs~q":"The list is grouped by day, and under each day by activity block, a stretch of work wit…","s-spec-s29-versions-and-history~1kbw7jn":"We should learn from tools like Time Machine. How to keep versions, how to restore things, how to store and query and show info in an efficient way...\nThings must work as a naive user would expect, making the complexities of it totally transparent.","s-spec-s29-versions-and-history~1kbw7jn~q":"The field at the top searches the past, not the present. Typing a phrase finds it in th…","s-spec-s29-versions-and-history":"Why do we still see Text, Board and Pages when a \"window\" or whatever is over the screen?\nEven doing it easy, this process can be hard to do without breaking or fear of breaking anything. AI should be very near nere to help with text requests: \"I deleted that part, but I want it again, can you help me?\". Libreto can do everything the user can do, so the AI could return that text back AND tell where/if that affects other parts, which should also be shown if it's the user who does it.\n\"Ask\" should always be able to return to old parts that were deleted if the user ask for.","s-spec-s30-changes-since~1nwtr72":"With Only changed, the rest of paragraphs are folded, but can they be viewed and unfolded? \"---13 paragraphs---\".\nCan multiple versions be compared with today? For example: all the changes I made last week.","s-spec-s30-changes-since~1nwtr72~q":"Show changes, on an activity block in History or from View ▸ Show changes since…, draws…","s-spec-s30-changes-since~1l65umf":"Are style changes shown here too? For example, Word has a lot of complex things to show when something changed. Here we control styles very well (no simple underline exists, no font size can be changed if it is not part of a style...), so it should be easier.","s-spec-s30-changes-since~1l65umf~q":"Inline, words taken out are struck through and words put in are underlined and tinted; …","s-spec-s30-changes-since~1l1574m":"Yes, but what if I want it restored but with changes? Must I just restore it and later find it and modify it or I can take \"my\" new version of it by just deleting the old text and write mine? I know it makes things harder to control, but maybe a writer sees both texts and wants to make a new mix of both at the moment. I mean, what if a paragraph has a lot of changes and only one is wanted to be restored? In this case, updating some text and clicking Done should keep the rest as of today. That idea must be made clear, that \"Done\" means the changes you did in this screen are kept and the rest is as it was before opening this screen, so today's version.\nSo \"hover a paragraph\" could be better \"hover a text change\" and maybe a small dialog should be shown floating without covering the text, allowing to get old version back, keep new or maybe even edit it. The old and new text must be clearly stated.","s-spec-s30-changes-since~1l1574m~q":"Hover a paragraph and Restore appears: it puts that paragraph back as it was at the sta…","s-spec-s31-pages":"See? Here it's weird to see Codex and Research...\nI'd like to see the rest of windows derived from here.\nWhere are copyright, dedication, etc. info filled in? Does the regular zoom works here? Is there a full-page view of the result? Maybe only with zoom or one/two pages view. One thing that was useful in Word was the ability to zoom out and see a lot (30, for example) of pages at once. That way you could detect pages with only one line or word, texts or notes you put in bold (that shouldn't happen here if the user knows how to add notes) and things out of place. Since here format is correctly applied to all the book, it shouldn't be a so big problem, but a way to see a lot of pages at once can give the user a sense of control.\nDo clicking on \"Half-title\" opens that page (unless I click on the checkbox)?","s-spec-s32-pages-an-element-clicked~n6d51g":"That's a good addition! But what if we don't have any chapter yet and I want to define how chapters will look? Is there a way to edit a random element of the book?\n\"Chapters start on a right-hand page\" should only be shown if a two page layout is selected. Maybe someone only wants to print it in A4 in one side.","s-spec-s32-pages-an-element-clicked~n6d51g~q":"In Pages you edit what you see. Click the chapter heading on the spread and it gets an …","s-spec-s32-pages-an-element-clicked~aj34l3":"Reset to Classic means \"Reset to default\"? Or it is the selected theme?\nIf you unnumber a chapter (for example, prologue) and you go back to the book, is that kept? Shouldn't it be shown as unnumbered chapter style or something like that?","s-spec-s32-pages-an-element-clicked~aj34l3~q":"These settings belong to the theme, so they apply to all chapter openers, not just this…","s-spec-s32-pages-an-element-clicked":"A question out of topic: can we import or drag and drop images into a book text when writing? Do they become figures or similar?","s-spec-s33-book-details~rfzsjx":"Is a pen name a pseudonym? Some users will write for contests and prizes. Each one has its own rules. It is VERY important that no user info is in the exported file if the book is being exported for a contest with a pseudonym, for example. Others use \"Lema\" that I'm not sure if are to replace author or author and title... We should research a little for this.\nWhen you say ISBN you mean this tool could be used by editors, for example. Are we ready enough for them or they will use other specialized software for it? Maybe in the future...","s-spec-s33-book-details~rfzsjx~q":"File ▸ Book details… is the one place for facts about the book rather than its pages. T…","s-spec-s33-book-details~n7zhn3":"This sounds very good, but it also looks dangerous. A wrongly put dash could break the algorithm that changes from English to Spanish dialogue and quotes. I mean, are we only fixing the printed version or are we also making the book correct?\nBy the way, Spanish quotes « » are expected in Spanish books, but they are not accessible from the keyboard. Which solution do we offer to the writer for this? Allow them to write \"\" and change them at the end? Just \"Ask\" to the AI? A preprocessing step that checks everything? A  book can have a lot of errors. Do we have that previous step? We should have a list of usual suspects and help fixing those when the user asks for or sometimes at the beginning of a session, Libreto could propose that: delete double spaces (which actually could be prohibited by default) or \". \\n\" (which could be fixed by default) o \"\\n Text\" (which could be autofixed). We need to think about autofixing formatting things that are clearly errors and about tooling to do a pass to fix all those things, asking the user about them.","s-spec-s33-book-details~n7zhn3~q":"The second tab, Language & typography, decides how the book is written and set. The boo…","s-spec-s34-export-and-print~151iowa":"But opening and configuring the pages part is a pre-requisite before exporting?","s-spec-s34-export-and-print~151iowa~q":"Export… (File ▸ Export…, or the button at the foot of the Book layout panel) is one dia…","s-spec-s34-export-and-print":"How do you choose to print in A4 instead of Letter? Can double spaced and notes be selected on each own, not all together?\nWhy do you choose Chapter 7? Is the current one? What if another one is wanted? About pages, that means we come from the Pages view, right? Otherwise, we don't have pages. Is there a preview of what will be printed?","s-spec-s35-bring-in-a-word-manuscript~1ljyg0k":"Will we be able to import from other type of files, using AI to detect structure? Maybe PDF, txt, MD...","s-spec-s35-bring-in-a-word-manuscript~1ljyg0k~q":"A writer arriving with a manuscript in Word chooses Bring in a Word manuscript… on the …","s-spec-s35-bring-in-a-word-manuscript~akdzlw":"Ok, but how do we now that Letter body is Letter and Inner voice is Thought? We need an LLM here, right?\nI never understood how Word manages notes, tracked changes, reviews... So I trust you, but I'd like it explained to me.","s-spec-s35-bring-in-a-word-manuscript~akdzlw~q":"Styles the writer made in Word are matched to Libreto styles: ‘Letter body’ becomes a n…","s-spec-s35-bring-in-a-word-manuscript~u7amff":"So there is an initial review of all the doc before importing, typos included?","s-spec-s35-bring-in-a-word-manuscript~u7amff~q":"After Import the book opens, and a card at the top of the Navigator says what Libreto r…","s-spec-s35-bring-in-a-word-manuscript":"Not sure about the flow: \"Add all to the Codex\", is there any other option? About typos, why not allow reviewing now or reviewing later? Same with notes: just \"Add notes\" and \"Add findings as notes (typos, etc.)\" or whatever. Or just \"212 possible typos. They will be added to review\" or similar.\nWhat is \"Start\" in \"Start -> Bring in a Word manuscript\"?","s-spec-s36-statistics-goals-and-shape~1bsi7zo":"Why sheets keep showing \"Text\", \"Board\" and \"Pages\"? It looks confusing. It should be clear it is something over the app, like a dialog, maybe with a border of the rest of the app darkened or blurry.\nNot everyone works with goals and it can add an extra pressure.","s-spec-s36-statistics-goals-and-shape~1bsi7zo~q":"Statistics opens from the word count in the status bar or View ▸ Statistics, as a sheet…","s-spec-s36-statistics-goals-and-shape~vyamk2":"What are \"chosen characters\"? Why Kit and not Lena? Who decides what are stats?\nDoes hovering show numbers? Like number of words by sentence.","s-spec-s36-statistics-goals-and-shape~vyamk2~q":"The Shape tab looks at the book rather than at the days. One column per chapter shows h…","s-spec-s36-statistics-goals-and-shape":"How can someone know what is a \"regular\" number of words for a book, for a chapter or for a day of writing?","s-spec-s37-settings-ai~iix1uj":"Will there be a way to connect our app to Claude Desktop or Claude account? Maybe a Claude Project? I'm not yet sure it is possible without an API key. We have the OpenAI option.","s-spec-s37-settings-ai~iix1uj~q":"Tools ▸ Settings… (Ctrl+,) opens the one Settings window; the AI section holds everythi…","s-spec-s37-settings-ai~1qj3iuq":"How can AI words be counted while working? I hope you have an algorithm for that.\nMaybe in the future we should add even local models to be used.\n\"with a key, ≈ 2 € / month\" only makes sense if key added.","s-spec-s37-settings-ai~1qj3iuq~q":"The disclosure is a live line, not a warning box: \"This book: 1,204 AI words, 2.2 % · R…","s-spec-s37-settings-ai":"If Claude Desktop is not open, we must show how to open it, maybe not everybody knows how. Also, when first installing Libreto, it all must be explained somehow.","s-spec-s38-an-agent-at-work~1v2ihpk":"How has this process started? By chat? I mean, why is it writing chapters 12-14?","s-spec-s38-an-agent-at-work~1v2ihpk~q":"While the agent works, a chip appears in the strip beside Review: \"✦ Claude Code · draf…","s-spec-s38-an-agent-at-work~9t1qlq":"I can see the new scenes in blue in the navigator, but are they also shown blue in the text somehow? Is there only one option to accept or reject all? Or the user can overwrite part of the text? Do we have a way to show AI-written words like we can show styles and other things?","s-spec-s38-an-agent-at-work~9t1qlq~q":"Nothing the agent writes lands in the manuscript text. Edits to existing text arrive as…","s-spec-s38-an-agent-at-work":"Sometimes Claude Desktop asks for logging in again. If we can connect to Desktop but it can't connect to the account, we should tell it to the user with instructions.\nWhy is there the \"Change the text directly\" check box if it can't be marked?\nI don't understand how the scope and quotas are filled or what exactly they mean or even when this dialog appears.","s-spec-s39-a-draft-from-an-agent~ko9nf6":"So the user needs to accept it first? All of it?\nWhen does Libreto gets the order to draft a scene? Just by adding a card or a card plus \"draft the scene with AI\"?","s-spec-s39-a-draft-from-an-agent~ko9nf6~q":"A scene written by an agent opens in the page like any scene, so the writer reads it in…","s-spec-s39-a-draft-from-an-agent~1f417et":"I like it, I think. How can the writer know he can write notes before accepting? I mean, how is this flow understood by the user? Some tips, some help or instructions?\nWhat if AI only adds some paragraphs or part of a scene? During a chat, the user asks to fix some things and the AI does it. Would it work the same? In this case, it won't appear in the navigator, so a paragraph or part of it should show the changes to be accepted, rejected or edited. This must be a more generic process, since AI will be fixing or editing things during all the writing process, so we should have a standard way that is intuitive here and always.","s-spec-s39-a-draft-from-an-agent~1f417et~q":"The writer can leave notes on a draft exactly as in the book: an amber tint behind the …","s-spec-s40-ai-activity~1pvyvap":"It's a shame the exported report can be edited... I mean, it would be nice to have a way to ensure a book hasn't been written more than an X percent by an AI.","s-spec-s40-ai-activity~1pvyvap~q":"In the book: how much of the text is still the AI's. The total (\"1,204 words of 54,300 …","s-spec-s40-ai-activity~1g8109v":"It's hard to know what is a session. Also, how is this translated in Claude chats? If we could even connect to Claude Desktop, how all chats in Libreto will be converted into Claude Desktop? A Claude project with threads? Will they be parallelized into Libreto somehow? We need first to know if that connection is even possible.\nCan we compute the cost of each single request to the AI? Do we show sessions as a whole or each chat turn with its cost? I mean, this will look as a summarized AI chat session. I don't know if it can be useful here. What would it be? A summary like \"The user asked for a small change\"?","s-spec-s40-ai-activity~1g8109v~q":"Sessions: each agent session with its goal and what it changed. A running or finished s…","s-spec-s40-ai-activity":"How to know what would you revert with the button? Some preview?\nOr if only part of the original changes can be reverted?","s-spec-s41-settings~2ej3i2":"So settings are for the app, for all books or for this book? Must all settings be in the same place? Isn't it confusing?\nI see \"Language, title...\" and a link. Doesn't it mean things are not clear enough?\nAny \"Reset\" button to return to defaults?","s-spec-s41-settings~2ej3i2~q":"Tools ▸ Settings… (Ctrl+, ; also Edit ▸ Settings on Linux) opens one window with two sc…","s-spec-s41-settings~1ryq7uj":"Weird finding in both types at the same time...","s-spec-s41-settings~1ryq7uj~q":"The search box looks in both scopes and every section at once. Typing \"chapter heading\"…","s-spec-s41-settings":"I don't like these mixed settings. I think app should be in one place and document settings in another one. But I don't know how. Can we rethink it again?\nPage color is weird with just a radio box with three buttons.","s-spec-s42-reading-seeing~cd0hmw":"Should accessibility settings be apart?\nI think underline is too thin to even view the color.\nWhat does it mean a \"system size\"?","s-spec-s42-reading-seeing~cd0hmw~q":"Settings ▸ Reading & seeing gathers everything that changes how Libreto looks and reads…","s-spec-s43-help-tips-and-tutorials~1ud4elu":"How can \"Show\" button be focused with the mouse? I mean, if it's with the keyboard, OK, but with the mouse it can be a random thing.\nWhen anything on the interface or functionality is modified, we need to update the help (including the line drawings).","s-spec-s43-help-tips-and-tutorials~1ud4elu~q":"Help is a floating window opened with F1 or the Help menu. It opens on the topic of wha…","s-spec-s43-help-tips-and-tutorials":"When do tips appear? And tutorials? Can they come up inside an AI chat conversation? For example: \"How can I review errors?\" and the answer shows a button with \"Show me the tutorial\" or similar.\nDo tips appear over all? For example, over navigation or panel?","s-spec-s44-a-long-book-and-long-names~6ycwgz":"It's OK that long titles are cut in the navigator, but not in the text.","s-spec-s44-a-long-book-and-long-names~6ycwgz~q":"A book of two hundred chapters is still one list. Parts are collapsed to one line each …","s-spec-s44-a-long-book-and-long-names":"Now I see you doing multiple parts with their own prologues, I'm thinking about a multibook document. For example, the writer writes one book and then wants to continue with the next one. One option would be to use the same file for all. That way, Codex and context are kept for all books. It does not look ideal, but in that case, could a second book include somehow the first book's Codex or similar?\nIn a very long book with many chapters, what if you lose the one you are working on? Is there a way to find it in the navigator? Maybe it's not needed, but I mean something similar to \"Go to Today\" in calendar apps. I think clicking on the breadcrumb should also take the text to the place.","s-spec-s45-zoom-interface-size-and-wind":"In a so wide screen, shouldn't it be used to increase UI and text size (if the user does it, of course)? So all the screen is used if needed.\nI understand Ctrl++ and Ctrl+- changes vooke text size.","s-spec-s46-when-things-go-wrong~1rj8q7u":"It should be shown more clearly, almost like when an enemy hits you in a video game, with the screen red XD","s-spec-s46-when-things-go-wrong~1rj8q7u~q":"Libreto never shows a calm \"Saved 19:32\" while nothing is being saved. If the folder di…","s-spec-s46-when-things-go-wrong~6utr6v":"I hope recovery works much better than Word, which gives you a lot of versions and you never know which one to keep.","s-spec-s46-when-things-go-wrong~6utr6v~q":"After a crash, the next start says \"Recovered 43 words after Libreto closed unexpectedl…","s-spec-s46-when-things-go-wrong":"What is going to be merged, the differences between two texts, etc. need to be shown in a very easy way. Users don't need to understand how git works. So each time something unexpected or expected, like comparing versions, happens, the user must know what will happen.\nThe cloud example is good, it must be explained what just happened and how to fix it. Same with a project open in another computer (btw, how do you know that?).","s-spec-s47-all-the-menus~abnexg":"I don't get how to change between the three Navigator settings. Anyway, check what I said before about views and navigator sections in case we change it.\nWhat about the zoom? All in one line??\nDoes \"Clear style\" means \"Plain\"?\nWhat are \"Language of this passage\" and \"Book layout\"?\nHow does \"Check spelling\" works? And \"Language & typography\"?\nDoes \"Keys here\" mean \"Keys available here\"?","s-spec-s47-all-the-menus~abnexg~q":"Every menu of the menu bar is opened at once so that anything a writer might look for c…","s-spec-s47-all-the-menus~1ozyb2u":"What is \"Open beside the text\"? Does \"Not numbered\" mean \"Convert into not numbered\"?","s-spec-s47-all-the-menus~1ozyb2u~q":"Below are the right-click menus for six places: text with a selection, text without one…","s-spec-s48-settings-keys-on-a-spanish-k":"I don't get Next mark and previous mark in the same line.\nIf Ctrl+click is already decided, there is no need for those warnings and check box.","s-spec-s49-empty-places":"How do you create a Codex entry?\nI don't get where Review message appears.","s-spec-questions~1ciwklq":"We must decide with the rest of comments.","s-spec-questions~1ciwklq~q":"No modes (one window, Navigator sections, three views, Review as a toggle), or the four…","s-spec-questions~7wh1uo":"I've seen Bible in other apps. Codex would be \"ours\".","s-spec-questions~7wh1uo~q":"\"Codex\", or a plainer name (Story bible, Cast & world)? A five-person test would settle…","s-spec-questions~1rij7qr":"Yes, ok. Italic and Bold have a counterparty as Emphasis and Strong or similar?","s-spec-questions~1rij7qr~q":"Plain words (Accept / Reject, Fixed for you, Leave as is, versions, Italic and Bold lab…","s-spec-questions~phiq3j":"Right, but underline is too thin and hard to see.","s-spec-questions~phiq3j~q":"Marks by shape (wavy, dashed, thin, tint): right, or too busy?","s-spec-questions~blenve":"I think so.","s-spec-questions~blenve~q":"Others' notes in the text as hollow bubbles, with Show ▸ Notes: Mine / All / None: right?","s-spec-questions~1cgltek":"I liked the two-column view, but if they are too long, it can be hard to see.","s-spec-questions~1cgltek~q":"Readers' changes inline (per change, per reader) instead of draft 7's two columns per p…","s-spec-questions~1ed623w":"Yes.","s-spec-questions~1ed623w~q":"Undo and Revert as two words for two acts: acceptable?","s-spec-questions~1n92p23":"Hmm... I thought we had to close them. If you type too fast it can be easily missed.","s-spec-questions~1n92p23~q":"No bell; messages stay until you have typed on, then go to History ▸ Today: right?","s-spec-questions~12j58qs":"Yes.","s-spec-questions~12j58qs~q":"Styles in the book with one look, your writing font apart: right?","s-spec-questions~vwusny":"I don't know what you mean.","s-spec-questions~vwusny~q":"Play and Paper in version 1: shown as \"later\" (as drawn), or minimal tools for one of t…","s-spec-questions~bokivn":"If Claude subscription is possible, much better!","s-spec-questions~bokivn~q":"The AI through your Claude subscription first, the API key as advanced: right? And the …","s-spec-questions~1bgezdt":"Read the rest of notes.","s-spec-questions~1bgezdt~q":"The Brief at the top of the Codex: the right home?","s-spec-questions~aj44k0":"Read notes.","s-spec-questions~aj44k0~q":"Agents' new scenes as drafts accepted whole, their edits as a review round: right?","s-spec-questions~1ehzkg9":"When you set one. Not everybody wants goals.","s-spec-questions~1ehzkg9~q":"Goals visible from day one (the ring in the status bar): or only when you set one?","s-spec-questions~vwubyu":"Not yet sure... But I think so.","s-spec-questions~vwubyu~q":"The Board moves at once, with Undo, no Apply: right?","s-spec-questions~x5pp04":"I preferred them to be there, not everyone knows Ctrl+Z. But they can be confusing next to Back and Forward.","s-spec-questions~x5pp04~q":"No Undo arrows in the strip (Edit menu and Ctrl+Z): fine?"}
-->