# Specification notes

_Exported 2026-12-11 · 26 notes._

> Send this file back to continue the review. Notes are embedded as data at the bottom
> so importing this file restores them in the reader.

## Notes Rethink D9 R3

**Part A. Settled in round 2**  `SPEC › Part A. Settled in round 2`
> ¶ _“The Notebook is a notes app without folders: list, search, pin, archive. The first line…”_
>
> Could a call to a cheap model add a title at the moment (or at idle) in the background if the user just forgot it? That way, we could also skip the title field and let just the user write a note (title could be changed later), just like Claude do with conversations. By the way, how multiple different conversation calls will show on the user Claude, for example? As hundreds of short conversations? Or they can be archived/hidden?

**Part A. Settled in round 2**  `SPEC › Part A. Settled in round 2`
> ¶ _“Preview shows the chapter you are in, with "Whole book" on request.”_
>
> But computing the current page doesn't need to compute previous pages?

**Part A. Settled in round 2**  `SPEC › Part A. Settled in round 2`
> ¶ _“Keeping from a conversation: each answer has a small Keep sign beside Copy, always ther…”_
>
> Ok, Prompter can ask for it if it considers it's needed (harness again).

**B2. Two things, each with its own look and its own button**  `SPEC › B2. Two things, each with its own look and its own button`
> ¶ _“Beside is not a panel. It is the Split we already agreed, made narrow: a second place n…”_
>
> I think I like it if we can make it work. I'm thinking about comments with a split window...

**B3. Four sketches**  `SPEC › B3. Four sketches`
> ¶ _“1. Just writing. Both closed. A small balloon marks a commented paragraph.”_
>
> Ok, but the balloon next to the paragraph, not at the right.

**B3. Four sketches**  `SPEC › B3. Four sketches`
> ¶ _“2. Comments open. The column sits on the paper, with its own scrollbar.”_
>
> I like it for now!

**B3. Four sketches**  `SPEC › B3. Four sketches`
> ¶ _“3. Notebook beside the book. A second place with its own switch and a close mark. Comme…”_
>
> Ok, but it doesn't look like a split window. I guess we could move the separator to make it bigger or smaller. Or maybe remember it for Book, Notebook and Codex, with double click to do exact halves. But then, what we see is the real Notebook and the real Codex or just smaller versions of them? About comments, I think if the user clicks on one, we could even show them by making the main text smaller (given we don't have pages). If there is no room, we can decide to just close the Beside (I don't like the name) and show comments, but when two books are open, that doesn't look right.

**C2. What Libreto remembers**  `SPEC › C2. What Libreto remembers`
> ¶ _“It is updated at the end of each conversation from the summary Libreto already makes, s…”_
>
> You keep talking of "the end of a conversation", but this is not easy to define.
> But I like the idea of "What I remember".

**C2. What Libreto remembers**  `SPEC › C2. What Libreto remembers`
> ¶ _“One condition I would hold: the writer can open this page and correct it. It opens from…”_
>
> Good, but I see it more like Claude's memory. It does the same and it is found in some Settings. MAybe we can put it more accessible, but not so visible on each chat.

**C2. What Libreto remembers**  `SPEC › C2. What Libreto remembers`
> ¶ _“It does not replace the Notebook. The Notebook is the writer's own words and research, …”_
>
> Good! Maybe the memory can have links to notes or to the Index, that should be updated when changed.

**C3. Speaking first without bothering**  `SPEC › C3. Speaking first without bothering`
> ¶ _“you are in a scene with a person or place that has notes you have not opened in a long …”_
>
> Notes from the Notebook? Hmm... Maybe they are not opened because there is no more interest on them. There may be hundreds of notes and most of them become obsolete. Libreto should try to detect that.

**C3. Speaking first without bothering**  `SPEC › C3. Speaking first without bothering`
> ¶ _“Then one line appears beside the paragraph (a tip, Part D), with Talk about it, Not now…”_
>
> In Settings and in the note: "Don't bother me with these offers".

**Part D. Three kinds of message, not five**  `SPEC › Part D. Three kinds of message, not five`
> ¶ _“A tip is the Clippy you describe, done politely: a small dashed box with Libreto's sign…”_
>
> Can a tip come back in the future, if the user seems to have forgotten it?

**Part D. Three kinds of message, not five**  `SPEC › Part D. Three kinds of message, not five`
> ¶ _“A tip can change a setting ("Indent first lines automatically? · Do it").”_
>
> Perfect! We must help the user to prevent them having to go to settings if possible. We could also show them where that setting is ("Show me how"). And show "Setting changed" after "Do it". It should disappear with a timer and with an X.

**Part E. Center, lists and spaces**  `SPEC › Part E. Center, lists and spaces`
> ¶ _“Buttons the writer knows, styles underneath. A Center button exists. It applies a built…”_
>
> What about multi-level lists? I hope we'll be able to manage that. It's just I'm not sure this is a style.

**Part E. Center, lists and spaces**  `SPEC › Part E. Center, lists and spaces`
> ¶ _“First-line indent belongs to the body style and is on by default for a novel.”_
>
> To be shown while writing or for exporting? I think I've seen there are two ways of doing it: First-line indent or adding margin between paragraphs. We'll need to save a session to research good practices and how publishers work, so we can at least offer those options in the export. We can just ignore it in the writing screen given we can show a very nice and understandable typography and styles.

**Part E. Center, lists and spaces**  `SPEC › Part E. Center, lists and spaces`
> ¶ _“Several spaces in a row. I agree they should never exist: the second space is not typed…”_
>
> Yes, but it may be a habit hard to remove. Maybe we may have two type of tips for that: One with a card and then, for next times, a more discrete one with a "?" or a bulb or similar that opens that same card when clicked. That way, the user doesn't see the same message again and again, but just the bulb can remember them what happened. Since the bulb will disappear soon, they can continue working. But only if they insist. For example, three spaces, or insisting typing spaces when they see they don't appear. For this kind of things, we'll have a list with specific algorithms for each one. We must get a long list of similar behaviors by the user and how to detect and show each of them. It should be a finite list, so having specific solutions for each of them should not be a problem.

**F1. The right side (Part B)**  `SPEC › F1. The right side (Part B)`
> a) with my previous comments. But I like your idea.

**F2. Hiding by itself**  `SPEC › F2. Hiding by itself`
> Never. Is "Just the text" the Focus mode or similar? Is it in the Show button?

**F3. "What I remember" (C2)**  `SPEC › F3. "What I remember" (C2)`
> a) with my comments.

**F4. Offers to talk (C3)**  `SPEC › F4. Offers to talk (C3)`
> a), but one per session can be more flexible, we need to adjust that, given the type of user.

**F5. Three kinds of message (Part D)**  `SPEC › F5. Three kinds of message (Part D)`
> Yes, but also adding the bulb or similar as a short version of tips. By the way, are tutorials offering part of it too?

**F6. Labels in the Notebook**  `SPEC › F6. Labels in the Notebook`
> I like b), but I don't want a filter with hundreds of labels. What about autocomplete filters when searching, as when you type a person to write an email in Gmail? With an X to delete it. I'm not sure... If the user just writes Lena, it could be understood as label Lena, but labels could be outdated, and text would be more useful there.

**F7. Center and "+" (Part E)**  `SPEC › F7. Center and "+" (Part E)`
> Ok. Then "+" should include Bold and Italics? I'm afraid we are adding many exceptions for things the user expects to make it work with our styles system. We must be very careful choosing what to add.

**F8. Several spaces**  `SPEC › F8. Several spaces`
> a) with my comments.

**F9. What next**  `SPEC › F9. What next`
> a), unless we do a last revision of this first.

<!-- SPEC-NOTES-DOC libreto-notes-rethink-d9-r3-v1 -->
<!-- review-notes {"v":1,"page":"libreto-notes-rethink-d9-r3-v1","built":"2026-12-11T16:07Z","source":"6f5c58e711a5dd5c025113a25df365abb2f49d78d85b5a1277448df83d0a70d6","items":{"s-spec-part-a-settled-in-round-2":{"verdict":null,"note":"","blocks":[{"quote":"The Notebook is a notes app without folders: list, search, pin, archive. The first line…","note":"Could a call to a cheap model add a title at the moment (or at idle) in the background if the user just forgot it? That way, we could also skip the title field and let just the user write a note (title could be changed later), just like Claude do with conversations. By the way, how multiple different conversation calls will show on the user Claude, for example? As hundreds of short conversations? Or they can be archived/hidden?"},{"quote":"Preview shows the chapter you are in, with \"Whole book\" on request.","note":"But computing the current page doesn't need to compute previous pages?"},{"quote":"Keeping from a conversation: each answer has a small Keep sign beside Copy, always ther…","note":"Ok, Prompter can ask for it if it considers it's needed (harness again)."}]},"s-spec-b2-two-things-each-with-its-own":{"verdict":null,"note":"","blocks":[{"quote":"Beside is not a panel. It is the Split we already agreed, made narrow: a second place n…","note":"I think I like it if we can make it work. I'm thinking about comments with a split window..."}]},"s-spec-b3-four-sketches":{"verdict":null,"note":"","blocks":[{"quote":"1. Just writing. Both closed. A small balloon marks a commented paragraph.","note":"Ok, but the balloon next to the paragraph, not at the right."},{"quote":"2. Comments open. The column sits on the paper, with its own scrollbar.","note":"I like it for now!"},{"quote":"3. Notebook beside the book. A second place with its own switch and a close mark. Comme…","note":"Ok, but it doesn't look like a split window. I guess we could move the separator to make it bigger or smaller. Or maybe remember it for Book, Notebook and Codex, with double click to do exact halves. But then, what we see is the real Notebook and the real Codex or just smaller versions of them? About comments, I think if the user clicks on one, we could even show them by making the main text smaller (given we don't have pages). If there is no room, we can decide to just close the Beside (I don't like the name) and show comments, but when two books are open, that doesn't look right."}]},"s-spec-c2-what-libreto-remembers":{"verdict":null,"note":"","blocks":[{"quote":"It is updated at the end of each conversation from the summary Libreto already makes, s…","note":"You keep talking of \"the end of a conversation\", but this is not easy to define.\nBut I like the idea of \"What I remember\"."},{"quote":"One condition I would hold: the writer can open this page and correct it. It opens from…","note":"Good, but I see it more like Claude's memory. It does the same and it is found in some Settings. MAybe we can put it more accessible, but not so visible on each chat."},{"quote":"It does not replace the Notebook. The Notebook is the writer's own words and research, …","note":"Good! Maybe the memory can have links to notes or to the Index, that should be updated when changed."}]},"s-spec-c3-speaking-first-without-bother":{"verdict":null,"note":"","blocks":[{"quote":"you are in a scene with a person or place that has notes you have not opened in a long …","note":"Notes from the Notebook? Hmm... Maybe they are not opened because there is no more interest on them. There may be hundreds of notes and most of them become obsolete. Libreto should try to detect that."},{"quote":"Then one line appears beside the paragraph (a tip, Part D), with Talk about it, Not now…","note":"In Settings and in the note: \"Don't bother me with these offers\"."}]},"s-spec-part-d-three-kinds-of-message-no":{"verdict":null,"note":"","blocks":[{"quote":"A tip is the Clippy you describe, done politely: a small dashed box with Libreto's sign…","note":"Can a tip come back in the future, if the user seems to have forgotten it?"},{"quote":"A tip can change a setting (\"Indent first lines automatically? · Do it\").","note":"Perfect! We must help the user to prevent them having to go to settings if possible. We could also show them where that setting is (\"Show me how\"). And show \"Setting changed\" after \"Do it\". It should disappear with a timer and with an X."}]},"s-spec-part-e-center-lists-and-spaces":{"verdict":null,"note":"","blocks":[{"quote":"Buttons the writer knows, styles underneath. A Center button exists. It applies a built…","note":"What about multi-level lists? I hope we'll be able to manage that. It's just I'm not sure this is a style."},{"quote":"First-line indent belongs to the body style and is on by default for a novel.","note":"To be shown while writing or for exporting? I think I've seen there are two ways of doing it: First-line indent or adding margin between paragraphs. We'll need to save a session to research good practices and how publishers work, so we can at least offer those options in the export. We can just ignore it in the writing screen given we can show a very nice and understandable typography and styles."},{"quote":"Several spaces in a row. I agree they should never exist: the second space is not typed…","note":"Yes, but it may be a habit hard to remove. Maybe we may have two type of tips for that: One with a card and then, for next times, a more discrete one with a \"?\" or a bulb or similar that opens that same card when clicked. That way, the user doesn't see the same message again and again, but just the bulb can remember them what happened. Since the bulb will disappear soon, they can continue working. But only if they insist. For example, three spaces, or insisting typing spaces when they see they don't appear. For this kind of things, we'll have a list with specific algorithms for each one. We must get a long list of similar behaviors by the user and how to detect and show each of them. It should be a finite list, so having specific solutions for each of them should not be a problem."}]},"s-spec-f1-the-right-side-part-b":{"verdict":null,"note":"a) with my previous comments. But I like your idea.","blocks":[]},"s-spec-f2-hiding-by-itself":{"verdict":null,"note":"Never. Is \"Just the text\" the Focus mode or similar? Is it in the Show button?","blocks":[]},"s-spec-f3-what-i-remember-c2":{"verdict":null,"note":"a) with my comments.","blocks":[]},"s-spec-f4-offers-to-talk-c3":{"verdict":null,"note":"a), but one per session can be more flexible, we need to adjust that, given the type of user.","blocks":[]},"s-spec-f5-three-kinds-of-message-part-d":{"verdict":null,"note":"Yes, but also adding the bulb or similar as a short version of tips. By the way, are tutorials offering part of it too?","blocks":[]},"s-spec-f6-labels-in-the-notebook":{"verdict":null,"note":"I like b), but I don't want a filter with hundreds of labels. What about autocomplete filters when searching, as when you type a person to write an email in Gmail? With an X to delete it. I'm not sure... If the user just writes Lena, it could be understood as label Lena, but labels could be outdated, and text would be more useful there.","blocks":[]},"s-spec-f7-center-and-part-e":{"verdict":null,"note":"Ok. Then \"+\" should include Bold and Italics? I'm afraid we are adding many exceptions for things the user expects to make it work with our styles system. We must be very careful choosing what to add.","blocks":[]},"s-spec-f8-several-spaces":{"verdict":null,"note":"a) with my comments.","blocks":[]},"s-spec-f9-what-next":{"verdict":null,"note":"a), unless we do a last revision of this first.","blocks":[]}}} -->
<!-- SPEC-NOTES-DATA
{"s-spec-part-a-settled-in-round-2~gobqj0":"Could a call to a cheap model add a title at the moment (or at idle) in the background if the user just forgot it? That way, we could also skip the title field and let just the user write a note (title could be changed later), just like Claude do with conversations. By the way, how multiple different conversation calls will show on the user Claude, for example? As hundreds of short conversations? Or they can be archived/hidden?","s-spec-part-a-settled-in-round-2~gobqj0~q":"The Notebook is a notes app without folders: list, search, pin, archive. The first line…","s-spec-part-a-settled-in-round-2~16niw6x":"But computing the current page doesn't need to compute previous pages?","s-spec-part-a-settled-in-round-2~16niw6x~q":"Preview shows the chapter you are in, with \"Whole book\" on request.","s-spec-part-a-settled-in-round-2~1nplp78":"Ok, Prompter can ask for it if it considers it's needed (harness again).","s-spec-part-a-settled-in-round-2~1nplp78~q":"Keeping from a conversation: each answer has a small Keep sign beside Copy, always ther…","s-spec-b2-two-things-each-with-its-own~1dzd7q7":"I think I like it if we can make it work. I'm thinking about comments with a split window...","s-spec-b2-two-things-each-with-its-own~1dzd7q7~q":"Beside is not a panel. It is the Split we already agreed, made narrow: a second place n…","s-spec-b3-four-sketches~bya4c1":"Ok, but the balloon next to the paragraph, not at the right.","s-spec-b3-four-sketches~bya4c1~q":"1. Just writing. Both closed. A small balloon marks a commented paragraph.","s-spec-b3-four-sketches~1m9c39t":"I like it for now!","s-spec-b3-four-sketches~1m9c39t~q":"2. Comments open. The column sits on the paper, with its own scrollbar.","s-spec-b3-four-sketches~yeew12":"Ok, but it doesn't look like a split window. I guess we could move the separator to make it bigger or smaller. Or maybe remember it for Book, Notebook and Codex, with double click to do exact halves. But then, what we see is the real Notebook and the real Codex or just smaller versions of them? About comments, I think if the user clicks on one, we could even show them by making the main text smaller (given we don't have pages). If there is no room, we can decide to just close the Beside (I don't like the name) and show comments, but when two books are open, that doesn't look right.","s-spec-b3-four-sketches~yeew12~q":"3. Notebook beside the book. A second place with its own switch and a close mark. Comme…","s-spec-c2-what-libreto-remembers~14xjodp":"You keep talking of \"the end of a conversation\", but this is not easy to define.\nBut I like the idea of \"What I remember\".","s-spec-c2-what-libreto-remembers~14xjodp~q":"It is updated at the end of each conversation from the summary Libreto already makes, s…","s-spec-c2-what-libreto-remembers~1307wpl":"Good, but I see it more like Claude's memory. It does the same and it is found in some Settings. MAybe we can put it more accessible, but not so visible on each chat.","s-spec-c2-what-libreto-remembers~1307wpl~q":"One condition I would hold: the writer can open this page and correct it. It opens from…","s-spec-c2-what-libreto-remembers~suzkq2":"Good! Maybe the memory can have links to notes or to the Index, that should be updated when changed.","s-spec-c2-what-libreto-remembers~suzkq2~q":"It does not replace the Notebook. The Notebook is the writer's own words and research, …","s-spec-c3-speaking-first-without-bother~2icz3j":"Notes from the Notebook? Hmm... Maybe they are not opened because there is no more interest on them. There may be hundreds of notes and most of them become obsolete. Libreto should try to detect that.","s-spec-c3-speaking-first-without-bother~2icz3j~q":"you are in a scene with a person or place that has notes you have not opened in a long …","s-spec-c3-speaking-first-without-bother~15r0xde":"In Settings and in the note: \"Don't bother me with these offers\".","s-spec-c3-speaking-first-without-bother~15r0xde~q":"Then one line appears beside the paragraph (a tip, Part D), with Talk about it, Not now…","s-spec-part-d-three-kinds-of-message-no~1grw4d":"Can a tip come back in the future, if the user seems to have forgotten it?","s-spec-part-d-three-kinds-of-message-no~1grw4d~q":"A tip is the Clippy you describe, done politely: a small dashed box with Libreto's sign…","s-spec-part-d-three-kinds-of-message-no~n11ms1":"Perfect! We must help the user to prevent them having to go to settings if possible. We could also show them where that setting is (\"Show me how\"). And show \"Setting changed\" after \"Do it\". It should disappear with a timer and with an X.","s-spec-part-d-three-kinds-of-message-no~n11ms1~q":"A tip can change a setting (\"Indent first lines automatically? · Do it\").","s-spec-part-e-center-lists-and-spaces~1nqmucs":"What about multi-level lists? I hope we'll be able to manage that. It's just I'm not sure this is a style.","s-spec-part-e-center-lists-and-spaces~1nqmucs~q":"Buttons the writer knows, styles underneath. A Center button exists. It applies a built…","s-spec-part-e-center-lists-and-spaces~1ky1e53":"To be shown while writing or for exporting? I think I've seen there are two ways of doing it: First-line indent or adding margin between paragraphs. We'll need to save a session to research good practices and how publishers work, so we can at least offer those options in the export. We can just ignore it in the writing screen given we can show a very nice and understandable typography and styles.","s-spec-part-e-center-lists-and-spaces~1ky1e53~q":"First-line indent belongs to the body style and is on by default for a novel.","s-spec-part-e-center-lists-and-spaces~fw95yq":"Yes, but it may be a habit hard to remove. Maybe we may have two type of tips for that: One with a card and then, for next times, a more discrete one with a \"?\" or a bulb or similar that opens that same card when clicked. That way, the user doesn't see the same message again and again, but just the bulb can remember them what happened. Since the bulb will disappear soon, they can continue working. But only if they insist. For example, three spaces, or insisting typing spaces when they see they don't appear. For this kind of things, we'll have a list with specific algorithms for each one. We must get a long list of similar behaviors by the user and how to detect and show each of them. It should be a finite list, so having specific solutions for each of them should not be a problem.","s-spec-part-e-center-lists-and-spaces~fw95yq~q":"Several spaces in a row. I agree they should never exist: the second space is not typed…","s-spec-f1-the-right-side-part-b":"a) with my previous comments. But I like your idea.","s-spec-f2-hiding-by-itself":"Never. Is \"Just the text\" the Focus mode or similar? Is it in the Show button?","s-spec-f3-what-i-remember-c2":"a) with my comments.","s-spec-f4-offers-to-talk-c3":"a), but one per session can be more flexible, we need to adjust that, given the type of user.","s-spec-f5-three-kinds-of-message-part-d":"Yes, but also adding the bulb or similar as a short version of tips. By the way, are tutorials offering part of it too?","s-spec-f6-labels-in-the-notebook":"I like b), but I don't want a filter with hundreds of labels. What about autocomplete filters when searching, as when you type a person to write an email in Gmail? With an X to delete it. I'm not sure... If the user just writes Lena, it could be understood as label Lena, but labels could be outdated, and text would be more useful there.","s-spec-f7-center-and-part-e":"Ok. Then \"+\" should include Bold and Italics? I'm afraid we are adding many exceptions for things the user expects to make it work with our styles system. We must be very careful choosing what to add.","s-spec-f8-several-spaces":"a) with my comments.","s-spec-f9-what-next":"a), unless we do a last revision of this first."}
-->