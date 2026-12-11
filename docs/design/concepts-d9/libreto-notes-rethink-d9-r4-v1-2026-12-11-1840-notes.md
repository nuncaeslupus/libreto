# Specification notes

_Exported 2026-12-11 · 33 notes._

> Send this file back to continue the review. Notes are embedded as data at the bottom
> so importing this file restores them in the reader.

## Notes Rethink D9 R4

**Part A. Answers to the round 3 notes**  `SPEC › Part A. Answers to the round 3 notes`
> ¶ _“A title written by a cheap model. Yes, and it removes the title field. A note is just t…”_
>
> Ok.

**Part A. Answers to the round 3 notes**  `SPEC › Part A. Answers to the round 3 notes`
> ¶ _“Libreto's calls in the writer's Claude. They are not chats in the Claude app. The route…”_
>
> Well, maybe the user wants to keep them. But I don't want to fill their Calude with short chats, so let's check if they can be archived or similar. Same for other providers.

**Part A. Answers to the round 3 notes**  `SPEC › Part A. Answers to the round 3 notes`
> ¶ _“Preview and page numbers. A chapter starts on a new page, so laying it out does not nee…”_
>
> Ok.

**Part A. Answers to the round 3 notes**  `SPEC › Part A. Answers to the round 3 notes`
> ¶ _“The name "Beside". Dropped. It is Split, the word we already had.”_
>
> Ok, but does it have the Text · Canon · Notebook buttons? Can we improve that? Does really the user want to switch between them?

**Part A. Answers to the round 3 notes**  `SPEC › Part A. Answers to the round 3 notes`
> ¶ _“Is it the real Notebook and the real Canon? Yes, the same places, not small versions. W…”_
>
> Ok, let's see how it works.

**Part A. Answers to the round 3 notes**  `SPEC › Part A. Answers to the round 3 notes`
> ¶ _“The balloon sits at the end of its paragraph, not at the edge of the window.”_
>
> Ok.

**Part A. Answers to the round 3 notes**  `SPEC › Part A. Answers to the round 3 notes`
> ¶ _“"The end of a conversation". Defined by plain rules. Libreto updates its summary and it…”_
>
> But when you close the book, you want to exit, not waiting for background tasks... Unless they are really quick. Otherwise, at the start of the next session.

**Part A. Answers to the round 3 notes**  `SPEC › Part A. Answers to the round 3 notes`
> ¶ _“Where the memory is. Book settings ▸ What Libreto remembers. Asking "what do you rememb…”_
>
> Ok.

**Part A. Answers to the round 3 notes**  `SPEC › Part A. Answers to the round 3 notes`
> ¶ _“Old notes. You are right: a note nobody opens is probably dead, not waiting. The "notes…”_
>
> Ok, but maybe the user don't want to be re-reading old notes or cleaning the Notebook.

**Part A. Answers to the round 3 notes**  `SPEC › Part A. Answers to the round 3 notes`
> ¶ _“Can a tip come back? See B6: once as a card, later only as a bulb.”_
>
> Ok.

**Part A. Answers to the round 3 notes**  `SPEC › Part A. Answers to the round 3 notes`
> ¶ _“After "Do it". A notice: "Setting changed · Undo · Show me where". Notices leave by the…”_
>
> Ok.

**Part A. Answers to the round 3 notes**  `SPEC › Part A. Answers to the round 3 notes`
> ¶ _“Are tutorial offers tips? Yes. The welcome of each place is a tip beside that place, an…”_
>
> Ok, so we can show easy things and also bigger tutorials.

**Part A. Answers to the round 3 notes**  `SPEC › Part A. Answers to the round 3 notes`
> ¶ _“Labels. No row of chips. Only the search box, which suggests as you type, as Gmail does…”_
>
> Ok, but other words must be allowed too. I was thinking about only one search box.

**Part A. Answers to the round 3 notes**  `SPEC › Part A. Answers to the round 3 notes`
> ¶ _“Multi-level lists. You are right that a list is not a style. A list is a structure (Tab…”_
>
> Ok, let's think about how to implement it and other usual things that can be required. For example, adding a figure footer when adding an image or similar typographical things that could be wrong with our minimalistic UI.

**Part A. Answers to the round 3 notes**  `SPEC › Part A. Answers to the round 3 notes`
> ¶ _“"Just the text" is the focus mode. It is the last line of the Show button, with F11.”_
>
> I liked it more visible, but let's keep it there for now. What happened with keyboard shortcuts list? Maybe it should go inside Show button.

**B1. The window**  `SPEC › B1. The window`
> ¶ _“The Ask bar is short and centered under the text, and looks like any chat.”_
>
> Two Ask bars when screen is split? I don't think so, so it must be out of the text part.

**B1. The window**  `SPEC › B1. The window`
> ¶ _“Nothing opens, closes or changes by itself. Show chooses what is visible on the page an…”_
>
> Ok.

**B2. Comments**  `SPEC › B2. Comments`
> ¶ _“The Comments column sits on the paper with its own scrollbar, tied to the paragraphs bo…”_
>
> I'm afraid how much filters can appear here. We need a very clear way, a select box or similar. And how to call it "Marta · March" without an AI? We need a way to identify them (by full date and a number, in case there are two from the same date).

**B2. Comments**  `SPEC › B2. Comments`
> ¶ _“Closed, each commented paragraph shows a small balloon at its end.”_
>
> Ok. And, as we thought in previous specs, if more than one in the same line, a number. How are they added, does the balloon appears next to each paragraph when hovering? Is there a key for that?

**B2. Comments**  `SPEC › B2. Comments`
> ¶ _“A review is a reader's comments and suggested changes, nothing else.”_
>
> With suggested changes do you mean text with both versions, right? How do they show and how to make them appear or disappear? It looks like a versions comparison.

**B3. Split**  `SPEC › B3. Split`
> ¶ _“Split shows a second place beside the book, with the same Book · Notebook · Canon switc…”_
>
> I don't like the Book · Notebook · Canon repeated but at a different height (main one is in the bar), so we may choose to delete them (just a title "Canon" when a canon element is shown, but not a way to change between them) or try to put them at the same height.

**B4. The Notebook**  `SPEC › B4. The Notebook`
> ¶ _“A notes app: list, search with suggestions, pin, archive. No folders, no kinds, no titl…”_
>
> Title field is there, but automatically filled and editable. Actually, in the Notebook, we can add the title field, only when writing notes in the book we can skip it. Or not, I don't know. Maybe you're right, but a user may want to add a title and be bothered if the app adds it by itself.

**B4. The Notebook**  `SPEC › B4. The Notebook`
> ¶ _“A note holds text, lists, checklists, links (shown as a preview with picture), pictures…”_
>
> Ok.

**B4. The Notebook**  `SPEC › B4. The Notebook`
> ¶ _“From the book: a small box "Note for the Notebook", Save and Cancel, and it flies to th…”_
>
> Ok.

**B4. The Notebook**  `SPEC › B4. The Notebook`
> ¶ _“From the Prompter: a Keep sign on each answer.”_
>
> Do you mean like chatbots have a copy or a thumbs up buttons? Nobody will probably click on them. We can improve that later, let's do it that way for the moment. But the Prompter will keep memory updated though, which could include links to chat conversations.

**B5. Canon, Notebook and what Libreto does with them**  `SPEC › B5. Canon, Notebook and what Libreto does with them`
> ¶ _“Libreto uses notes in three ways: search and names, free; summaries in the Prompter's p…”_
>
> I understand it is like a hidden Prompter call with some context.

**B7. The Prompter and the toolbar**  `SPEC › B7. The Prompter and the toolbar`
> ¶ _“Where things go, by one rule: marks on words (bold, italics, comment) are in the select…”_
>
> So style, center and list in the toolbar? I liked the toolbar clean. Let's see it with screenshots later.

**C1. Comments while the window is split**  `SPEC › C1. Comments while the window is split`
> a)

**C2. How many buttons hide a style?**  `SPEC › C2. How many buttons hide a style?`
> a), but it could change in the future.

**C3. How often may Libreto offer to talk?**  `SPEC › C3. How often may Libreto offer to talk?`
> a), but it may depend on the user type and how usually it answers to those offers.

**C4. How paragraphs look while writing**  `SPEC › C4. How paragraphs look while writing`
> a) by default, but maybe it could be one of the few concessions we give to the user and add it like c).

**C5. A tip that was dismissed, long ago**  `SPEC › C5. A tip that was dismissed, long ago`
> a) but "a month" could be improved with experience.

**C6. Go?**  `SPEC › C6. Go?`
> I think so. Add my comments unless there is some of them that needs an answer.

<!-- SPEC-NOTES-DOC libreto-notes-rethink-d9-r4-v1 -->
<!-- review-notes {"v":1,"page":"libreto-notes-rethink-d9-r4-v1","built":"2026-12-11T17:00Z","source":"fdec7bb9f83402f42752c1d1841661d6192de0e82ce9ff0c2ebcb44e221e9b3b","items":{"s-spec-part-a-answers-to-the-round-3-no":{"verdict":null,"note":"","blocks":[{"quote":"A title written by a cheap model. Yes, and it removes the title field. A note is just t…","note":"Ok."},{"quote":"Libreto's calls in the writer's Claude. They are not chats in the Claude app. The route…","note":"Well, maybe the user wants to keep them. But I don't want to fill their Calude with short chats, so let's check if they can be archived or similar. Same for other providers."},{"quote":"Preview and page numbers. A chapter starts on a new page, so laying it out does not nee…","note":"Ok."},{"quote":"The name \"Beside\". Dropped. It is Split, the word we already had.","note":"Ok, but does it have the Text · Canon · Notebook buttons? Can we improve that? Does really the user want to switch between them?"},{"quote":"Is it the real Notebook and the real Canon? Yes, the same places, not small versions. W…","note":"Ok, let's see how it works."},{"quote":"The balloon sits at the end of its paragraph, not at the edge of the window.","note":"Ok."},{"quote":"\"The end of a conversation\". Defined by plain rules. Libreto updates its summary and it…","note":"But when you close the book, you want to exit, not waiting for background tasks... Unless they are really quick. Otherwise, at the start of the next session."},{"quote":"Where the memory is. Book settings ▸ What Libreto remembers. Asking \"what do you rememb…","note":"Ok."},{"quote":"Old notes. You are right: a note nobody opens is probably dead, not waiting. The \"notes…","note":"Ok, but maybe the user don't want to be re-reading old notes or cleaning the Notebook."},{"quote":"Can a tip come back? See B6: once as a card, later only as a bulb.","note":"Ok."},{"quote":"After \"Do it\". A notice: \"Setting changed · Undo · Show me where\". Notices leave by the…","note":"Ok."},{"quote":"Are tutorial offers tips? Yes. The welcome of each place is a tip beside that place, an…","note":"Ok, so we can show easy things and also bigger tutorials."},{"quote":"Labels. No row of chips. Only the search box, which suggests as you type, as Gmail does…","note":"Ok, but other words must be allowed too. I was thinking about only one search box."},{"quote":"Multi-level lists. You are right that a list is not a style. A list is a structure (Tab…","note":"Ok, let's think about how to implement it and other usual things that can be required. For example, adding a figure footer when adding an image or similar typographical things that could be wrong with our minimalistic UI."},{"quote":"\"Just the text\" is the focus mode. It is the last line of the Show button, with F11.","note":"I liked it more visible, but let's keep it there for now. What happened with keyboard shortcuts list? Maybe it should go inside Show button."}]},"s-spec-b1-the-window":{"verdict":null,"note":"","blocks":[{"quote":"The Ask bar is short and centered under the text, and looks like any chat.","note":"Two Ask bars when screen is split? I don't think so, so it must be out of the text part."},{"quote":"Nothing opens, closes or changes by itself. Show chooses what is visible on the page an…","note":"Ok."}]},"s-spec-b2-comments":{"verdict":null,"note":"","blocks":[{"quote":"The Comments column sits on the paper with its own scrollbar, tied to the paragraphs bo…","note":"I'm afraid how much filters can appear here. We need a very clear way, a select box or similar. And how to call it \"Marta · March\" without an AI? We need a way to identify them (by full date and a number, in case there are two from the same date)."},{"quote":"Closed, each commented paragraph shows a small balloon at its end.","note":"Ok. And, as we thought in previous specs, if more than one in the same line, a number. How are they added, does the balloon appears next to each paragraph when hovering? Is there a key for that?"},{"quote":"A review is a reader's comments and suggested changes, nothing else.","note":"With suggested changes do you mean text with both versions, right? How do they show and how to make them appear or disappear? It looks like a versions comparison."}]},"s-spec-b3-split":{"verdict":null,"note":"","blocks":[{"quote":"Split shows a second place beside the book, with the same Book · Notebook · Canon switc…","note":"I don't like the Book · Notebook · Canon repeated but at a different height (main one is in the bar), so we may choose to delete them (just a title \"Canon\" when a canon element is shown, but not a way to change between them) or try to put them at the same height."}]},"s-spec-b4-the-notebook":{"verdict":null,"note":"","blocks":[{"quote":"A notes app: list, search with suggestions, pin, archive. No folders, no kinds, no titl…","note":"Title field is there, but automatically filled and editable. Actually, in the Notebook, we can add the title field, only when writing notes in the book we can skip it. Or not, I don't know. Maybe you're right, but a user may want to add a title and be bothered if the app adds it by itself."},{"quote":"A note holds text, lists, checklists, links (shown as a preview with picture), pictures…","note":"Ok."},{"quote":"From the book: a small box \"Note for the Notebook\", Save and Cancel, and it flies to th…","note":"Ok."},{"quote":"From the Prompter: a Keep sign on each answer.","note":"Do you mean like chatbots have a copy or a thumbs up buttons? Nobody will probably click on them. We can improve that later, let's do it that way for the moment. But the Prompter will keep memory updated though, which could include links to chat conversations."}]},"s-spec-b5-canon-notebook-and-what-libre":{"verdict":null,"note":"","blocks":[{"quote":"Libreto uses notes in three ways: search and names, free; summaries in the Prompter's p…","note":"I understand it is like a hidden Prompter call with some context."}]},"s-spec-b7-the-prompter-and-the-toolbar":{"verdict":null,"note":"","blocks":[{"quote":"Where things go, by one rule: marks on words (bold, italics, comment) are in the select…","note":"So style, center and list in the toolbar? I liked the toolbar clean. Let's see it with screenshots later."}]},"s-spec-c1-comments-while-the-window-is":{"verdict":null,"note":"a)","blocks":[]},"s-spec-c2-how-many-buttons-hide-a-style":{"verdict":null,"note":"a), but it could change in the future.","blocks":[]},"s-spec-c3-how-often-may-libreto-offer-t":{"verdict":null,"note":"a), but it may depend on the user type and how usually it answers to those offers.","blocks":[]},"s-spec-c4-how-paragraphs-look-while-wri":{"verdict":null,"note":"a) by default, but maybe it could be one of the few concessions we give to the user and add it like c).","blocks":[]},"s-spec-c5-a-tip-that-was-dismissed-long":{"verdict":null,"note":"a) but \"a month\" could be improved with experience.","blocks":[]},"s-spec-c6-go":{"verdict":null,"note":"I think so. Add my comments unless there is some of them that needs an answer.","blocks":[]}}} -->
<!-- SPEC-NOTES-DATA
{"s-spec-part-a-answers-to-the-round-3-no~zxfm5g":"Ok.","s-spec-part-a-answers-to-the-round-3-no~zxfm5g~q":"A title written by a cheap model. Yes, and it removes the title field. A note is just t…","s-spec-part-a-answers-to-the-round-3-no~l3fc6p":"Well, maybe the user wants to keep them. But I don't want to fill their Calude with short chats, so let's check if they can be archived or similar. Same for other providers.","s-spec-part-a-answers-to-the-round-3-no~l3fc6p~q":"Libreto's calls in the writer's Claude. They are not chats in the Claude app. The route…","s-spec-part-a-answers-to-the-round-3-no~1sfol2i":"Ok.","s-spec-part-a-answers-to-the-round-3-no~1sfol2i~q":"Preview and page numbers. A chapter starts on a new page, so laying it out does not nee…","s-spec-part-a-answers-to-the-round-3-no~vid36w":"Ok, but does it have the Text · Canon · Notebook buttons? Can we improve that? Does really the user want to switch between them?","s-spec-part-a-answers-to-the-round-3-no~vid36w~q":"The name \"Beside\". Dropped. It is Split, the word we already had.","s-spec-part-a-answers-to-the-round-3-no~ysfc7n":"Ok, let's see how it works.","s-spec-part-a-answers-to-the-round-3-no~ysfc7n~q":"Is it the real Notebook and the real Canon? Yes, the same places, not small versions. W…","s-spec-part-a-answers-to-the-round-3-no~bulbi4":"Ok.","s-spec-part-a-answers-to-the-round-3-no~bulbi4~q":"The balloon sits at the end of its paragraph, not at the edge of the window.","s-spec-part-a-answers-to-the-round-3-no~4tvufc":"But when you close the book, you want to exit, not waiting for background tasks... Unless they are really quick. Otherwise, at the start of the next session.","s-spec-part-a-answers-to-the-round-3-no~4tvufc~q":"\"The end of a conversation\". Defined by plain rules. Libreto updates its summary and it…","s-spec-part-a-answers-to-the-round-3-no~1gevyir":"Ok.","s-spec-part-a-answers-to-the-round-3-no~1gevyir~q":"Where the memory is. Book settings ▸ What Libreto remembers. Asking \"what do you rememb…","s-spec-part-a-answers-to-the-round-3-no~zu4eb4":"Ok, but maybe the user don't want to be re-reading old notes or cleaning the Notebook.","s-spec-part-a-answers-to-the-round-3-no~zu4eb4~q":"Old notes. You are right: a note nobody opens is probably dead, not waiting. The \"notes…","s-spec-part-a-answers-to-the-round-3-no~1cjfc0a":"Ok.","s-spec-part-a-answers-to-the-round-3-no~1cjfc0a~q":"Can a tip come back? See B6: once as a card, later only as a bulb.","s-spec-part-a-answers-to-the-round-3-no~9pg55j":"Ok.","s-spec-part-a-answers-to-the-round-3-no~9pg55j~q":"After \"Do it\". A notice: \"Setting changed · Undo · Show me where\". Notices leave by the…","s-spec-part-a-answers-to-the-round-3-no~fft7qs":"Ok, so we can show easy things and also bigger tutorials.","s-spec-part-a-answers-to-the-round-3-no~fft7qs~q":"Are tutorial offers tips? Yes. The welcome of each place is a tip beside that place, an…","s-spec-part-a-answers-to-the-round-3-no~4gjhx7":"Ok, but other words must be allowed too. I was thinking about only one search box.","s-spec-part-a-answers-to-the-round-3-no~4gjhx7~q":"Labels. No row of chips. Only the search box, which suggests as you type, as Gmail does…","s-spec-part-a-answers-to-the-round-3-no~1ncijh3":"Ok, let's think about how to implement it and other usual things that can be required. For example, adding a figure footer when adding an image or similar typographical things that could be wrong with our minimalistic UI.","s-spec-part-a-answers-to-the-round-3-no~1ncijh3~q":"Multi-level lists. You are right that a list is not a style. A list is a structure (Tab…","s-spec-part-a-answers-to-the-round-3-no~5caz64":"I liked it more visible, but let's keep it there for now. What happened with keyboard shortcuts list? Maybe it should go inside Show button.","s-spec-part-a-answers-to-the-round-3-no~5caz64~q":"\"Just the text\" is the focus mode. It is the last line of the Show button, with F11.","s-spec-b1-the-window~zwyw7d":"Two Ask bars when screen is split? I don't think so, so it must be out of the text part.","s-spec-b1-the-window~zwyw7d~q":"The Ask bar is short and centered under the text, and looks like any chat.","s-spec-b1-the-window~2x0n9d":"Ok.","s-spec-b1-the-window~2x0n9d~q":"Nothing opens, closes or changes by itself. Show chooses what is visible on the page an…","s-spec-b2-comments~y17gs4":"I'm afraid how much filters can appear here. We need a very clear way, a select box or similar. And how to call it \"Marta · March\" without an AI? We need a way to identify them (by full date and a number, in case there are two from the same date).","s-spec-b2-comments~y17gs4~q":"The Comments column sits on the paper with its own scrollbar, tied to the paragraphs bo…","s-spec-b2-comments~1ifrdjh":"Ok. And, as we thought in previous specs, if more than one in the same line, a number. How are they added, does the balloon appears next to each paragraph when hovering? Is there a key for that?","s-spec-b2-comments~1ifrdjh~q":"Closed, each commented paragraph shows a small balloon at its end.","s-spec-b2-comments~1ykxzx5":"With suggested changes do you mean text with both versions, right? How do they show and how to make them appear or disappear? It looks like a versions comparison.","s-spec-b2-comments~1ykxzx5~q":"A review is a reader's comments and suggested changes, nothing else.","s-spec-b3-split~1oamwta":"I don't like the Book · Notebook · Canon repeated but at a different height (main one is in the bar), so we may choose to delete them (just a title \"Canon\" when a canon element is shown, but not a way to change between them) or try to put them at the same height.","s-spec-b3-split~1oamwta~q":"Split shows a second place beside the book, with the same Book · Notebook · Canon switc…","s-spec-b4-the-notebook~lon4bd":"Title field is there, but automatically filled and editable. Actually, in the Notebook, we can add the title field, only when writing notes in the book we can skip it. Or not, I don't know. Maybe you're right, but a user may want to add a title and be bothered if the app adds it by itself.","s-spec-b4-the-notebook~lon4bd~q":"A notes app: list, search with suggestions, pin, archive. No folders, no kinds, no titl…","s-spec-b4-the-notebook~1oqq2wt":"Ok.","s-spec-b4-the-notebook~1oqq2wt~q":"A note holds text, lists, checklists, links (shown as a preview with picture), pictures…","s-spec-b4-the-notebook~13ntvkn":"Ok.","s-spec-b4-the-notebook~13ntvkn~q":"From the book: a small box \"Note for the Notebook\", Save and Cancel, and it flies to th…","s-spec-b4-the-notebook~f0rqy8":"Do you mean like chatbots have a copy or a thumbs up buttons? Nobody will probably click on them. We can improve that later, let's do it that way for the moment. But the Prompter will keep memory updated though, which could include links to chat conversations.","s-spec-b4-the-notebook~f0rqy8~q":"From the Prompter: a Keep sign on each answer.","s-spec-b5-canon-notebook-and-what-libre~80mrii":"I understand it is like a hidden Prompter call with some context.","s-spec-b5-canon-notebook-and-what-libre~80mrii~q":"Libreto uses notes in three ways: search and names, free; summaries in the Prompter's p…","s-spec-b7-the-prompter-and-the-toolbar~19t2j4z":"So style, center and list in the toolbar? I liked the toolbar clean. Let's see it with screenshots later.","s-spec-b7-the-prompter-and-the-toolbar~19t2j4z~q":"Where things go, by one rule: marks on words (bold, italics, comment) are in the select…","s-spec-c1-comments-while-the-window-is":"a)","s-spec-c2-how-many-buttons-hide-a-style":"a), but it could change in the future.","s-spec-c3-how-often-may-libreto-offer-t":"a), but it may depend on the user type and how usually it answers to those offers.","s-spec-c4-how-paragraphs-look-while-wri":"a) by default, but maybe it could be one of the few concessions we give to the user and add it like c).","s-spec-c5-a-tip-that-was-dismissed-long":"a) but \"a month\" could be improved with experience.","s-spec-c6-go":"I think so. Add my comments unless there is some of them that needs an answer."}
-->