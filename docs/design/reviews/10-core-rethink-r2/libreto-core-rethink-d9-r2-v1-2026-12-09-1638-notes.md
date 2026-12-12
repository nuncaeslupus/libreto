# Specification notes

_Exported 2026-12-09 · 32 notes._

> Send this file back to continue the review. Notes are embedded as data at the bottom
> so importing this file restores them in the reader.

## Core Rethink D9 R2

**B1. The Index, and how continuously Libreto works**  `SPEC › B1. The Index, and how continuously Libreto works`
> ¶ _“The AI never rereads the book. Every conversation starts with a "book card" of about on…”_
>
> But this may take time by using tools.
> BTW, what is a conversation in this context? Each time a new question is asked a new chat opens or the previous one continues? Because a new question may have to do with the last one. What about something similar to Claude Projects? There is a manager and then threads, and the manager even controls how context grows. It's not super-intuitive, but you get used to it.

**B1. The Index, and how continuously Libreto works**  `SPEC › B1. The Index, and how continuously Libreto works`
> ¶ _“Easy questions go to the small model, hard ones to the large one, decided by simple rul…”_
>
> Rules in each language? Anyway, should each model check first if it's the ideal model for that task?

**B1. The Index, and how continuously Libreto works**  `SPEC › B1. The Index, and how continuously Libreto works`
> ¶ _“The Index is a cache. It can always be rebuilt from the book and the Notebook, so an up…”_
>
> But if a new version regenerates a new, different index, would that change notes or to-dos, for example?

**B1. The Index, and how continuously Libreto works**  `SPEC › B1. The Index, and how continuously Libreto works`
> ¶ _“Without any AI, layer 0 still gives search, names, appearances and counts. Facts, summa…”_
>
> What if the book is new and it's being written? Will the index grow the same way it would if it was a full pass to the book? It's important they are the same or very similar, so adding text must create additions to the index but in the same way that a new, full pass would do. Otherwise, different books will end up with different types of indexes that don't work the same.

**B1. The Index, and how continuously Libreto works**  `SPEC › B1. The Index, and how continuously Libreto works`
> ¶ _“Honest limits found in the research: models are still poor at finding contradictions in…”_
>
> Yes, contradictions can be found precisely because we have the Index, which must take note of every fact in ways they can be recovered, compared and found, similar to what we did with literary-critic. But we need a sophisticated, cost-effective way to store and access that info. That's why I told you it should almost be a project on its own, It's the core of the app and what makes everything work seamlessly.

**B1. The Index, and how continuously Libreto works**  `SPEC › B1. The Index, and how continuously Libreto works`
> ¶ _“Question B1. Is this hybrid the right one? And may Libreto offer to download a small lo…”_
>
> Yes. If the computer can run that, it's a good idea.

**B2. The Codex page, and its name**  `SPEC › B2. The Codex page, and its name`
> ¶ _“Around it, small and linked: who she relates to, where she goes, where she appears (a s…”_
>
> Maybe even things that can be expanded: character's timeline (I know we still don't have timelines in the app), its growth explained by chapters, its thoughts or contradictions... Anything that is important for that character. Also, it would help a list of things not taken into account. For example, other characters may have a good and a bad side and this one doesn't have it. It could be shown as a section unfilled or a warning: "This character is not deep enough, while Kit is". And some tips to help improve it or links to the notebook or to the place in the book it is missing or to the AI for help.

**B2. The Codex page, and its name**  `SPEC › B2. The Codex page, and its name`
> ¶ _“The shape differs by type: a place shows who goes there and what happens there; a thing…”_
>
> Yes, for example, the story of a golden cross: it was forged in 1483 [link to chapter], then it was buried and found in s.XIX [link]...

**B2. The Codex page, and its name**  `SPEC › B2. The Codex page, and its name`
> ¶ _“An optional picture at the top of an entry, and of a scene in the Inspector, off until …”_
>
> Yes, but Codex is read-only, where is it added? In the notebook? Should the notebook ask for it or at least allow it once it is structured? But the Notebook should not be a copy of the Codex, with all its characters and places... And Codex is created from the book. If some item is deleted, the picture would be deleted too and if it is then recreated, it is lost. Hmm...

**B2. The Codex page, and its name**  `SPEC › B2. The Codex page, and its name`
> ¶ _“The portrait is rewritten only when the scenes it rests on change.”_
>
> Or when other important scenes are created. It is one of those updatable things a list of which we need to keep.

**B2. The Codex page, and its name**  `SPEC › B2. The Codex page, and its name`
> ¶ _“Question B2. Is the portrait the right page? Which name: Story, Guide, or another?”_
>
> It's OK. About the name... I still don't like it. I like Codex, but it can be a problem. Bible can be more used in some languages than in others. Any other word? Do some research for synonyms or related works. World sounds good, but too vague.

**B3. Notes that look after themselves**  `SPEC › B3. Notes that look after themselves`
> ¶ _“What a page is. A note with a title. A one-line Jot and a ten-paragraph page of researc…”_
>
> How are notes stored and read? Similar to how Research was designed before?

**B3. Notes that look after themselves**  `SPEC › B3. Notes that look after themselves`
> ¶ _“From a conversation. No "note that…" is needed. After each answer Libreto keeps what th…”_
>
> With links to the notebook?
> What if a linked conversation is deleted?

**B4. Where the AI lives**  `SPEC › B4. Where the AI lives`
> ¶ _“The bar has two buttons: Ask (Enter) and Jot (keeps what you typed as a note). So there…”_
>
> Two buttons are confusing. What does Intro do? Maybe we can keep your idea of it under the text (I don't like it too much because it can take a lot of vertical space that does not let to see the text), and put the Jot in the floating place we had Ask before. But also, each paragraph can have notes added, so it can be confusing.

**B4. Where the AI lives**  `SPEC › B4. Where the AI lives`
> ¶ _“Selecting text still offers a small "Ask" beside the selection, which fills the same bar.”_
>
> Nice. What else appears when selecting text? Italics, Bold and style?

**B4. Where the AI lives**  `SPEC › B4. Where the AI lives`
> ¶ _“The Inspector then only inspects: the notes and pending points of what is open, or an e…”_
>
> It should be also used to show things by the AI. For example, the conversations is talking about Lena and the AI says: "Remember that Lena is never too optimistic" and it can open Lena's card in Inspector with that part highlighted. I mean, AI can use the inspector to illustrate things it talks about.

**B4. Where the AI lives**  `SPEC › B4. Where the AI lives`
> ¶ _“The prompter. Your idea fits the name of the app: in a theater the prompter holds the l…”_
>
> Good! But Apuntador is the AI and apunte is a kind of note, we don't want them mixed in Spanish or in any other language.
> Translation will be another very important issue. Translation must keep the intention, not just the words. Then Ask is converted to Prompter? Hmm...

**B4. Where the AI lives**  `SPEC › B4. Where the AI lives`
> ¶ _“Alternatives. (1) A floating window with a fixed corner. (2) The right column split in …”_
>
> I don't like any of both. Splitting the right column has the same vertical problem that adding it below the text. We must just ensure enough text can be seen behind the chat and that scrolling works. Even, the chat window should be resized if needed. Or minimized. Again, what is a new conversation? The continuation of the previous one or always something new? In the moment we decide to have a big chat in the app, it looks as a third thread in the writing: The book, the Notebook and the chat. Closing it each time to a new conversation may make it slow to resume the context.

**B5. Views, and what Split is for**  `SPEC › B5. Views, and what Split is for`
> ¶ _“Split is for three moments: reading chapter 2 while fixing chapter 7 that contradicts i…”_
>
> Yes, but split taking only the central text part or it removes the Inspector from the screen at that moment?

**B6. Connecting the AI**  `SPEC › B6. Connecting the AI`
> ¶ _“New since round 1. OpenAI opened "Sign in with ChatGPT" in September 2026 to open-sourc…”_
>
> What about Gemini, Grok and others?

**B6. Connecting the AI**  `SPEC › B6. Connecting the AI`
> ¶ _“Order Way Uses a subscription Standing Effort for the writer 1 Sign in with ChatGPT Yes…”_
>
> We will need to manage all downloads to make it transparent for the user: Claude Code, local model and setup...

**B6. Connecting the AI**  `SPEC › B6. Connecting the AI`
> ¶ _“Question B6. This order, with ChatGPT first and Claude marked experimental?”_
>
> Yes.

**B7. A suggestion you start editing**  `SPEC › B7. A suggestion you start editing`
> ¶ _“Once the writer types in it, it is the writer's text. The tint stays, and the buttons b…”_
>
> When do these messages disappear? What if the user forgets to click Keep and the paragraph is found months later? How to know what exactly happened there?

**B8. Reviews come back, as things you can list**  `SPEC › B8. Reviews come back, as things you can list`
> ¶ _“Book ▸ Reviews lists them all, with Hide and Remove. Remove takes away the review's ope…”_
>
> Does it takes into account comments, reviews and changes made to the document? Are they considered different things?

**B9. How much History grows, and the one-file copy**  `SPEC › B9. How much History grows, and the one-file copy`
> ¶ _“Growth. Only text is stored and it is compressed. A novel of 100,000 words is about 600…”_
>
> Ok. Free up space should also appear sometimes if it grows more than a fixed size, for example (a setting for that size?).

**B9. How much History grows, and the one-file copy**  `SPEC › B9. How much History grows, and the one-file copy`
> ¶ _“If this computer does not have that book: "Open this book" asks where to put its folder…”_
>
> With a very big warning if it is going to be put in the same folder!

**B9. How much History grows, and the one-file copy**  `SPEC › B9. How much History grows, and the one-file copy`
> ¶ _“If it has the same book: Libreto says so and offers "See what is different" (it opens i…”_
>
> How does Libreto knows if the same book exists? Do Libreto keeps track of open projects? What if it is uninstalled and installed again? It will lose its previous references.

**B10. Who owns each style setting**  `SPEC › B10. Who owns each style setting`
> ¶ _“Thing Belongs to Shared how Style names and keys (Thought, Letter) The book A new book …”_
>
> Yes, but if the writing look is for the app and you create a new style for this book, how will it know about it?

**B10. Who owns each style setting**  `SPEC › B10. Who owns each style setting`
> ¶ _“A "Code" style exists in the templates for papers and articles, not in the novel templa…”_
>
> Ok. How can other styles be added? Maybe it's a novel about a programmer and needs that style. Or should the user create it? Or there is a list of other styles to be picked to add them to the book?

**B11. Rules added by your notes**  `SPEC › B11. Rules added by your notes`
> ¶ _“Few steps. Every frequent task takes three steps or fewer from a control that is visibl…”_
>
> If it can be 2, much better. I don't know a lot of UX, but I'm sure there are some rules. You can research for other rules and try to apply the best practices into our app.

**Part C. What follows**  `SPEC › Part C. What follows`
> ¶ _“Draft 9 screens, but only the screens that change (about fifteen), each marked "new" or…”_
>
> I prefer having all of them, because the app will change its look with our new structural changes. Just add a paragraph before each screenshot text (instead of at the end) explaining what changed, if something.

**Part C. What follows**  `SPEC › Part C. What follows`
> ¶ _“Question C. Proposed order: the technical test and the Index specification first, becau…”_
>
> Hmm... I expected screens first, but you are right. About the technical test, I don't have a ChatGPT paid account. But Index specification, with all we have talked in previous sessions should be able to be done in a very serious and professional way.

<!-- SPEC-NOTES-DOC libreto-core-rethink-d9-r2-v1 -->
<!-- SPEC-NOTES-DATA
{"s-spec-b1-the-index-and-how-continuousl~1vqclv9":"But this may take time by using tools.\nBTW, what is a conversation in this context? Each time a new question is asked a new chat opens or the previous one continues? Because a new question may have to do with the last one. What about something similar to Claude Projects? There is a manager and then threads, and the manager even controls how context grows. It's not super-intuitive, but you get used to it.","s-spec-b1-the-index-and-how-continuousl~1vqclv9~q":"The AI never rereads the book. Every conversation starts with a \"book card\" of about on…","s-spec-b1-the-index-and-how-continuousl~19vaeol":"Rules in each language? Anyway, should each model check first if it's the ideal model for that task?","s-spec-b1-the-index-and-how-continuousl~19vaeol~q":"Easy questions go to the small model, hard ones to the large one, decided by simple rul…","s-spec-b1-the-index-and-how-continuousl~1twtkid":"But if a new version regenerates a new, different index, would that change notes or to-dos, for example?","s-spec-b1-the-index-and-how-continuousl~1twtkid~q":"The Index is a cache. It can always be rebuilt from the book and the Notebook, so an up…","s-spec-b1-the-index-and-how-continuousl~brh0x7":"What if the book is new and it's being written? Will the index grow the same way it would if it was a full pass to the book? It's important they are the same or very similar, so adding text must create additions to the index but in the same way that a new, full pass would do. Otherwise, different books will end up with different types of indexes that don't work the same.","s-spec-b1-the-index-and-how-continuousl~brh0x7~q":"Without any AI, layer 0 still gives search, names, appearances and counts. Facts, summa…","s-spec-b1-the-index-and-how-continuousl~1m5kqhy":"Yes, contradictions can be found precisely because we have the Index, which must take note of every fact in ways they can be recovered, compared and found, similar to what we did with literary-critic. But we need a sophisticated, cost-effective way to store and access that info. That's why I told you it should almost be a project on its own, It's the core of the app and what makes everything work seamlessly.","s-spec-b1-the-index-and-how-continuousl~1m5kqhy~q":"Honest limits found in the research: models are still poor at finding contradictions in…","s-spec-b1-the-index-and-how-continuousl~1fvi3eq":"Yes. If the computer can run that, it's a good idea.","s-spec-b1-the-index-and-how-continuousl~1fvi3eq~q":"Question B1. Is this hybrid the right one? And may Libreto offer to download a small lo…","s-spec-b2-the-codex-page-and-its-name~1jp762t":"Maybe even things that can be expanded: character's timeline (I know we still don't have timelines in the app), its growth explained by chapters, its thoughts or contradictions... Anything that is important for that character. Also, it would help a list of things not taken into account. For example, other characters may have a good and a bad side and this one doesn't have it. It could be shown as a section unfilled or a warning: \"This character is not deep enough, while Kit is\". And some tips to help improve it or links to the notebook or to the place in the book it is missing or to the AI for help.","s-spec-b2-the-codex-page-and-its-name~1jp762t~q":"Around it, small and linked: who she relates to, where she goes, where she appears (a s…","s-spec-b2-the-codex-page-and-its-name~6jgkfj":"Yes, for example, the story of a golden cross: it was forged in 1483 [link to chapter], then it was buried and found in s.XIX [link]...","s-spec-b2-the-codex-page-and-its-name~6jgkfj~q":"The shape differs by type: a place shows who goes there and what happens there; a thing…","s-spec-b2-the-codex-page-and-its-name~tvr93z":"Yes, but Codex is read-only, where is it added? In the notebook? Should the notebook ask for it or at least allow it once it is structured? But the Notebook should not be a copy of the Codex, with all its characters and places... And Codex is created from the book. If some item is deleted, the picture would be deleted too and if it is then recreated, it is lost. Hmm...","s-spec-b2-the-codex-page-and-its-name~tvr93z~q":"An optional picture at the top of an entry, and of a scene in the Inspector, off until …","s-spec-b2-the-codex-page-and-its-name~1iopmuo":"Or when other important scenes are created. It is one of those updatable things a list of which we need to keep.","s-spec-b2-the-codex-page-and-its-name~1iopmuo~q":"The portrait is rewritten only when the scenes it rests on change.","s-spec-b2-the-codex-page-and-its-name~1kq3voy":"It's OK. About the name... I still don't like it. I like Codex, but it can be a problem. Bible can be more used in some languages than in others. Any other word? Do some research for synonyms or related works. World sounds good, but too vague.","s-spec-b2-the-codex-page-and-its-name~1kq3voy~q":"Question B2. Is the portrait the right page? Which name: Story, Guide, or another?","s-spec-b3-notes-that-look-after-themsel~ys7ice":"How are notes stored and read? Similar to how Research was designed before?","s-spec-b3-notes-that-look-after-themsel~ys7ice~q":"What a page is. A note with a title. A one-line Jot and a ten-paragraph page of researc…","s-spec-b3-notes-that-look-after-themsel~a5esar":"With links to the notebook?\nWhat if a linked conversation is deleted?","s-spec-b3-notes-that-look-after-themsel~a5esar~q":"From a conversation. No \"note that…\" is needed. After each answer Libreto keeps what th…","s-spec-b4-where-the-ai-lives~1ju1jv9":"Two buttons are confusing. What does Intro do? Maybe we can keep your idea of it under the text (I don't like it too much because it can take a lot of vertical space that does not let to see the text), and put the Jot in the floating place we had Ask before. But also, each paragraph can have notes added, so it can be confusing.","s-spec-b4-where-the-ai-lives~1ju1jv9~q":"The bar has two buttons: Ask (Enter) and Jot (keeps what you typed as a note). So there…","s-spec-b4-where-the-ai-lives~untbe0":"Nice. What else appears when selecting text? Italics, Bold and style?","s-spec-b4-where-the-ai-lives~untbe0~q":"Selecting text still offers a small \"Ask\" beside the selection, which fills the same bar.","s-spec-b4-where-the-ai-lives~13aed2w":"It should be also used to show things by the AI. For example, the conversations is talking about Lena and the AI says: \"Remember that Lena is never too optimistic\" and it can open Lena's card in Inspector with that part highlighted. I mean, AI can use the inspector to illustrate things it talks about.","s-spec-b4-where-the-ai-lives~13aed2w~q":"The Inspector then only inspects: the notes and pending points of what is open, or an e…","s-spec-b4-where-the-ai-lives~1tpg3ts":"Good! But Apuntador is the AI and apunte is a kind of note, we don't want them mixed in Spanish or in any other language.\nTranslation will be another very important issue. Translation must keep the intention, not just the words. Then Ask is converted to Prompter? Hmm...","s-spec-b4-where-the-ai-lives~1tpg3ts~q":"The prompter. Your idea fits the name of the app: in a theater the prompter holds the l…","s-spec-b4-where-the-ai-lives~xx3yju":"I don't like any of both. Splitting the right column has the same vertical problem that adding it below the text. We must just ensure enough text can be seen behind the chat and that scrolling works. Even, the chat window should be resized if needed. Or minimized. Again, what is a new conversation? The continuation of the previous one or always something new? In the moment we decide to have a big chat in the app, it looks as a third thread in the writing: The book, the Notebook and the chat. Closing it each time to a new conversation may make it slow to resume the context.","s-spec-b4-where-the-ai-lives~xx3yju~q":"Alternatives. (1) A floating window with a fixed corner. (2) The right column split in …","s-spec-b5-views-and-what-split-is-for~eqwtxk":"Yes, but split taking only the central text part or it removes the Inspector from the screen at that moment?","s-spec-b5-views-and-what-split-is-for~eqwtxk~q":"Split is for three moments: reading chapter 2 while fixing chapter 7 that contradicts i…","s-spec-b6-connecting-the-ai~1wnfgrw":"What about Gemini, Grok and others?","s-spec-b6-connecting-the-ai~1wnfgrw~q":"New since round 1. OpenAI opened \"Sign in with ChatGPT\" in September 2026 to open-sourc…","s-spec-b6-connecting-the-ai~co5jai":"We will need to manage all downloads to make it transparent for the user: Claude Code, local model and setup...","s-spec-b6-connecting-the-ai~co5jai~q":"Order Way Uses a subscription Standing Effort for the writer 1 Sign in with ChatGPT Yes…","s-spec-b6-connecting-the-ai~1r15lh0":"Yes.","s-spec-b6-connecting-the-ai~1r15lh0~q":"Question B6. This order, with ChatGPT first and Claude marked experimental?","s-spec-b7-a-suggestion-you-start-editin~1qkdibr":"When do these messages disappear? What if the user forgets to click Keep and the paragraph is found months later? How to know what exactly happened there?","s-spec-b7-a-suggestion-you-start-editin~1qkdibr~q":"Once the writer types in it, it is the writer's text. The tint stays, and the buttons b…","s-spec-b8-reviews-come-back-as-things-y~7qrtan":"Does it takes into account comments, reviews and changes made to the document? Are they considered different things?","s-spec-b8-reviews-come-back-as-things-y~7qrtan~q":"Book ▸ Reviews lists them all, with Hide and Remove. Remove takes away the review's ope…","s-spec-b9-how-much-history-grows-and-th~apibdm":"Ok. Free up space should also appear sometimes if it grows more than a fixed size, for example (a setting for that size?).","s-spec-b9-how-much-history-grows-and-th~apibdm~q":"Growth. Only text is stored and it is compressed. A novel of 100,000 words is about 600…","s-spec-b9-how-much-history-grows-and-th~1tri5mz":"With a very big warning if it is going to be put in the same folder!","s-spec-b9-how-much-history-grows-and-th~1tri5mz~q":"If this computer does not have that book: \"Open this book\" asks where to put its folder…","s-spec-b9-how-much-history-grows-and-th~1anj6af":"How does Libreto knows if the same book exists? Do Libreto keeps track of open projects? What if it is uninstalled and installed again? It will lose its previous references.","s-spec-b9-how-much-history-grows-and-th~1anj6af~q":"If it has the same book: Libreto says so and offers \"See what is different\" (it opens i…","s-spec-b10-who-owns-each-style-setting~1kzbktv":"Yes, but if the writing look is for the app and you create a new style for this book, how will it know about it?","s-spec-b10-who-owns-each-style-setting~1kzbktv~q":"Thing Belongs to Shared how Style names and keys (Thought, Letter) The book A new book …","s-spec-b10-who-owns-each-style-setting~18xoo70":"Ok. How can other styles be added? Maybe it's a novel about a programmer and needs that style. Or should the user create it? Or there is a list of other styles to be picked to add them to the book?","s-spec-b10-who-owns-each-style-setting~18xoo70~q":"A \"Code\" style exists in the templates for papers and articles, not in the novel templa…","s-spec-b11-rules-added-by-your-notes~gumx7":"If it can be 2, much better. I don't know a lot of UX, but I'm sure there are some rules. You can research for other rules and try to apply the best practices into our app.","s-spec-b11-rules-added-by-your-notes~gumx7~q":"Few steps. Every frequent task takes three steps or fewer from a control that is visibl…","s-spec-part-c-what-follows~flmgcp":"I prefer having all of them, because the app will change its look with our new structural changes. Just add a paragraph before each screenshot text (instead of at the end) explaining what changed, if something.","s-spec-part-c-what-follows~flmgcp~q":"Draft 9 screens, but only the screens that change (about fifteen), each marked \"new\" or…","s-spec-part-c-what-follows~1fhx3vi":"Hmm... I expected screens first, but you are right. About the technical test, I don't have a ChatGPT paid account. But Index specification, with all we have talked in previous sessions should be able to be done in a very serious and professional way.","s-spec-part-c-what-follows~1fhx3vi~q":"Question C. Proposed order: the technical test and the Index specification first, becau…"}
-->