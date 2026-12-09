# Specification notes

_Exported 2026-12-09 · 23 notes._

> Send this file back to continue the review. Notes are embedded as data at the bottom
> so importing this file restores them in the reader.

## Core Rethink D9 R3

**B1. The Index**  `SPEC › B1. The Index`
> ¶ _“The picture of an entry belongs to the confirmed name, not to the derived page. If ever…”_
>
> I'm thinking... What about secondary characters? There can be many of them? Can they be looked for but maybe not shown in Codex navigator?

**B1. The Index**  `SPEC › B1. The Index`
> ¶ _“Growing with the book gives the same Index as a full pass. Both run the same step on on…”_
>
> Ok, I said it because deleting or modifying something could make some small changes to the index than maybe a full pass would do differently, as if incremental changes could make the index "dirtier", with lots of smaller things than a clean pass.

**B1. The Index**  `SPEC › B1. The Index`
> ¶ _“Thing Refreshed when Search, mentions, counts A second after typing stops A scene's fac…”_
>
> How can a script know if a new character Alberta is a person, a place, an object...? Or a word without capitals?
> So we need to do a lot of checks continuously about facts, notes, chapters, scenes, counts, wishes... Will it be cheap to maintain?

**B1. The Index**  `SPEC › B1. The Index`
> ¶ _“Contradictions. Agreed: they are found because every fact is stored in a form that can …”_
>
> I don't want to reuse that and I want to make it clear. If there are good ideas there, use them, but we are designing a new, more sophisticated module. We need to decide the shape of this index and how it works. It is already added.

**B1. The Index**  `SPEC › B1. The Index`
> ¶ _“Which model. The rules do not read the words of the question, so they do not depend on …”_
>
> Ok. Libreto must be prepared for any question at any moment with all the needed context to be passed. Let's make it efficient, but also complete. If we need to change the prepared context only because the user moved the cursor to the next paragraph, let's do it (well, let's first evaluate if that makes sense when designing the system).

**B2. The entry page**  `SPEC › B2. The entry page`
> ¶ _“"Worth a look" at the foot of a portrait: what the Prompter notices is missing or thin …”_
>
> Ok, I like the idea that pending can have short titles that the user can dismiss. But how to make sure Libreto won't insist on them?
> For example, "Lena needs a closer relationship with Kit" that then is explained inside: "Lena goes from zero knowledge of Kit to be his best friend...". If the user sees the title and doesn't want to add that because it is OK as it is, a quick dismiss can make it disappear. But if Libreto insists in the future after reading some chapters again, that may bother the writer.

**B3. The Prompter's bar, Jot, and the selection**  `SPEC › B3. The Prompter's bar, Jot, and the selection`
> ¶ _“Jot is separate, and it is the same act as a margin note. One button, "Note", in the to…”_
>
> But do we keep the button to add a note to a paragraph? I think that's OK. Jot should be for more generic notes, just ideas that may not have any relationship with current paragraph or scene or even selected text. I know it may be confusing, having just a button that does something very similar to the paragraph ones.

**B3. The Prompter's bar, Jot, and the selection**  `SPEC › B3. The Prompter's bar, Jot, and the selection`
> ¶ _“Selecting text shows a small bar with five things: Italic, Bold, Style, Note, Ask.”_
>
> Does this bar covers above or below line text? Let's try to make it clean.

**B3. The Prompter's bar, Jot, and the selection**  `SPEC › B3. The Prompter's bar, Jot, and the selection`
> ¶ _“The Prompter can show things in the Inspector. When its answer rests on an entry or a n…”_
>
> Back in the Inspector can go back to where it was (in case it was open). Anyway, only one inspector item should be shown by conversation turn or it will open a lot of things. Links in the answer can have "Show in inspector" or "Show in text" or similar. Links and buttons must be part of the general flow in conversations, just like literary-critic did.

**B3. The Prompter's bar, Jot, and the selection**  `SPEC › B3. The Prompter's bar, Jot, and the selection`
> ¶ _“Split divides the center only. The Inspector stays if the window is wide enough; otherw…”_
>
> Hmm... Then the center only or the center + the Inspector?

**B3. The Prompter's bar, Jot, and the selection**  `SPEC › B3. The Prompter's bar, Jot, and the selection`
> ¶ _“Words in other languages. The button stays a verb ("Ask", Preguntar); the Prompter is w…”_
>
> Yes, and buttons have a hover on them. The Jot button (if we keep it) should show "Nota rápida" in Spanish.

**B6. A suggestion left half done**  `SPEC › B6. A suggestion left half done`
> ¶ _“Any paragraph can show its own history from the right-click menu: "Suggested by the Pro…”_
>
> Good the right-click menu having that. How does it relate to versions, history...? The story of a paragraph is a good thing.

**B7. Comments, suggested changes, and changes**  `SPEC › B7. Comments, suggested changes, and changes`
> ¶ _“Thing What it is Where it lives A comment Words from someone about a passage A note, in…”_
>
> I meant if, for example, Marta gives you a corrected copy that not only contains comments or notes but she also edited some text (maybe orthography or whatever). Are they shown differently to notes?

**B8. Styles, corrected**  `SPEC › B8. Styles, corrected`
> Yes, but it is still confusing. What belongs to how the book is shown, what you say "the app", and what to styles created or edited by the user? How to keep styles for new books or how to reuse styles from other books? I think we are entering that dark world of saving templates of styles, reusing them... I don't like it, you never know where they are stored or if they will disappear when uninstalling. It needs a rethink.

**B9. The one-file copy and space**  `SPEC › B9. The one-file copy and space`
> ¶ _“Identity. Each book carries its own identity inside its files, so it does not depend on…”_
>
> What happens with new Libreto versions? Are index and other things updated?

**B9. The one-file copy and space**  `SPEC › B9. The one-file copy and space`
> ¶ _“Free up space is also offered when history passes a size set in Book settings (default …”_
>
> Isn't a 500 MB book too much?

**C1. The name that replaces "Codex"**  `SPEC › C1. The name that replaces "Codex"`
> Canon.

**C2. What a conversation is**  `SPEC › C2. What a conversation is`
> ¶ _“Libreto keeps it light without the writer doing anything: older parts are folded into a…”_
>
> How to manage it with, for example, Claude's own compaction?

**C2. What a conversation is**  `SPEC › C2. What a conversation is`
> ¶ _“A long job ("review chapter 3") does not occupy the conversation: it runs apart, shows …”_
>
> Hmm... Interesting, but I don't get it.

**C2. What a conversation is**  `SPEC › C2. What a conversation is`
> ¶ _“Question C2. One continuous conversation per book: agreed?”_
>
> Yes, I think so.

**C3. The Note button**  `SPEC › C3. The Note button`
> ¶ _“Question C3. Is B3 right: Enter asks; one "Note" button in the toolbar and in the selec…”_
>
> What is the selection bar? I expected a floating button, but I explained pros and cons before.

**C4. The technical test**  `SPEC › C4. The technical test`
> ¶ _“Question C4. Start the test that way?”_
>
> Yep.

**C5. The Index specification**  `SPEC › C5. The Index specification`
> ¶ _“Question C5. Shall it start now, in its own thread? And will you add literary-critic to…”_
>
> Yes.

<!-- SPEC-NOTES-DOC libreto-core-rethink-d9-r3-v1 -->
<!-- SPEC-NOTES-DATA
{"s-spec-b1-the-index~1rnl7r5":"I'm thinking... What about secondary characters? There can be many of them? Can they be looked for but maybe not shown in Codex navigator?","s-spec-b1-the-index~1rnl7r5~q":"The picture of an entry belongs to the confirmed name, not to the derived page. If ever…","s-spec-b1-the-index~1l14nz":"Ok, I said it because deleting or modifying something could make some small changes to the index than maybe a full pass would do differently, as if incremental changes could make the index \"dirtier\", with lots of smaller things than a clean pass.","s-spec-b1-the-index~1l14nz~q":"Growing with the book gives the same Index as a full pass. Both run the same step on on…","s-spec-b1-the-index~12uprbc":"How can a script know if a new character Alberta is a person, a place, an object...? Or a word without capitals?\nSo we need to do a lot of checks continuously about facts, notes, chapters, scenes, counts, wishes... Will it be cheap to maintain?","s-spec-b1-the-index~12uprbc~q":"Thing Refreshed when Search, mentions, counts A second after typing stops A scene's fac…","s-spec-b1-the-index~1beopw0":"I don't want to reuse that and I want to make it clear. If there are good ideas there, use them, but we are designing a new, more sophisticated module. We need to decide the shape of this index and how it works. It is already added.","s-spec-b1-the-index~1beopw0~q":"Contradictions. Agreed: they are found because every fact is stored in a form that can …","s-spec-b1-the-index~12iachy":"Ok. Libreto must be prepared for any question at any moment with all the needed context to be passed. Let's make it efficient, but also complete. If we need to change the prepared context only because the user moved the cursor to the next paragraph, let's do it (well, let's first evaluate if that makes sense when designing the system).","s-spec-b1-the-index~12iachy~q":"Which model. The rules do not read the words of the question, so they do not depend on …","s-spec-b2-the-entry-page~wv011g":"Ok, I like the idea that pending can have short titles that the user can dismiss. But how to make sure Libreto won't insist on them?\nFor example, \"Lena needs a closer relationship with Kit\" that then is explained inside: \"Lena goes from zero knowledge of Kit to be his best friend...\". If the user sees the title and doesn't want to add that because it is OK as it is, a quick dismiss can make it disappear. But if Libreto insists in the future after reading some chapters again, that may bother the writer.","s-spec-b2-the-entry-page~wv011g~q":"\"Worth a look\" at the foot of a portrait: what the Prompter notices is missing or thin …","s-spec-b3-the-prompter-s-bar-jot-and-th~1ifjr3g":"But do we keep the button to add a note to a paragraph? I think that's OK. Jot should be for more generic notes, just ideas that may not have any relationship with current paragraph or scene or even selected text. I know it may be confusing, having just a button that does something very similar to the paragraph ones.","s-spec-b3-the-prompter-s-bar-jot-and-th~1ifjr3g~q":"Jot is separate, and it is the same act as a margin note. One button, \"Note\", in the to…","s-spec-b3-the-prompter-s-bar-jot-and-th~l61jg3":"Does this bar covers above or below line text? Let's try to make it clean.","s-spec-b3-the-prompter-s-bar-jot-and-th~l61jg3~q":"Selecting text shows a small bar with five things: Italic, Bold, Style, Note, Ask.","s-spec-b3-the-prompter-s-bar-jot-and-th~xe6xxw":"Back in the Inspector can go back to where it was (in case it was open). Anyway, only one inspector item should be shown by conversation turn or it will open a lot of things. Links in the answer can have \"Show in inspector\" or \"Show in text\" or similar. Links and buttons must be part of the general flow in conversations, just like literary-critic did.","s-spec-b3-the-prompter-s-bar-jot-and-th~xe6xxw~q":"The Prompter can show things in the Inspector. When its answer rests on an entry or a n…","s-spec-b3-the-prompter-s-bar-jot-and-th~yonlhg":"Hmm... Then the center only or the center + the Inspector?","s-spec-b3-the-prompter-s-bar-jot-and-th~yonlhg~q":"Split divides the center only. The Inspector stays if the window is wide enough; otherw…","s-spec-b3-the-prompter-s-bar-jot-and-th~1e0dtjv":"Yes, and buttons have a hover on them. The Jot button (if we keep it) should show \"Nota rápida\" in Spanish.","s-spec-b3-the-prompter-s-bar-jot-and-th~1e0dtjv~q":"Words in other languages. The button stays a verb (\"Ask\", Preguntar); the Prompter is w…","s-spec-b6-a-suggestion-left-half-done~xy8rt4":"Good the right-click menu having that. How does it relate to versions, history...? The story of a paragraph is a good thing.","s-spec-b6-a-suggestion-left-half-done~xy8rt4~q":"Any paragraph can show its own history from the right-click menu: \"Suggested by the Pro…","s-spec-b7-comments-suggested-changes-an~rv4i":"I meant if, for example, Marta gives you a corrected copy that not only contains comments or notes but she also edited some text (maybe orthography or whatever). Are they shown differently to notes?","s-spec-b7-comments-suggested-changes-an~rv4i~q":"Thing What it is Where it lives A comment Words from someone about a passage A note, in…","s-spec-b8-styles-corrected":"Yes, but it is still confusing. What belongs to how the book is shown, what you say \"the app\", and what to styles created or edited by the user? How to keep styles for new books or how to reuse styles from other books? I think we are entering that dark world of saving templates of styles, reusing them... I don't like it, you never know where they are stored or if they will disappear when uninstalling. It needs a rethink.","s-spec-b9-the-one-file-copy-and-space~su3g77":"What happens with new Libreto versions? Are index and other things updated?","s-spec-b9-the-one-file-copy-and-space~su3g77~q":"Identity. Each book carries its own identity inside its files, so it does not depend on…","s-spec-b9-the-one-file-copy-and-space~1g0dz90":"Isn't a 500 MB book too much?","s-spec-b9-the-one-file-copy-and-space~1g0dz90~q":"Free up space is also offered when history passes a size set in Book settings (default …","s-spec-c1-the-name-that-replaces-codex":"Canon.","s-spec-c2-what-a-conversation-is~1vkdlnj":"How to manage it with, for example, Claude's own compaction?","s-spec-c2-what-a-conversation-is~1vkdlnj~q":"Libreto keeps it light without the writer doing anything: older parts are folded into a…","s-spec-c2-what-a-conversation-is~owdz2h":"Hmm... Interesting, but I don't get it.","s-spec-c2-what-a-conversation-is~owdz2h~q":"A long job (\"review chapter 3\") does not occupy the conversation: it runs apart, shows …","s-spec-c2-what-a-conversation-is~1ou26lj":"Yes, I think so.","s-spec-c2-what-a-conversation-is~1ou26lj~q":"Question C2. One continuous conversation per book: agreed?","s-spec-c3-the-note-button~1w9rqzv":"What is the selection bar? I expected a floating button, but I explained pros and cons before.","s-spec-c3-the-note-button~1w9rqzv~q":"Question C3. Is B3 right: Enter asks; one \"Note\" button in the toolbar and in the selec…","s-spec-c4-the-technical-test~qyz1te":"Yep.","s-spec-c4-the-technical-test~qyz1te~q":"Question C4. Start the test that way?","s-spec-c5-the-index-specification~s780te":"Yes.","s-spec-c5-the-index-specification~s780te~q":"Question C5. Shall it start now, in its own thread? And will you add literary-critic to…"}
-->