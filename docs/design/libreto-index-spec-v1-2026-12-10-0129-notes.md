# Specification notes

_Exported 2026-12-10 · 22 notes._

> Send this file back to continue the review. Notes are embedded as data at the bottom
> so importing this file restores them in the reader.

## Index Spec

**§2 Ground rules**  `SPEC §2`
> ¶ _“# Rule IX-1 The writer's data and the derived data are kept apart. The writer's data is…”_
>
> Isn't IX-4 out of the Index? If it is rebuilt from text, that part can't come from there.
> IX-8: So if the user asks a question to the AI, the AI has some context extracted from the index, conversation and so. But if then the AI needs to query the index, is it a second turn or a tool use?

**§3.2 Units and identities**  `SPEC §3.2`
> So hashes of everything changes when a paragraph changes?

**§4.1 Text records (layer 0)**  `SPEC §4.1`
> Something I don't understand. Let's suppose the next dialog line:
> --You're right --he told her.
> Is this a paragraph? How is determined who is he and who is her? What is stored about this line and how?

**§4.2 Scene card (layer 1)**  `SPEC §4.2`
> ¶ _“Point of view, place and story time, when the text makes them clear; empty otherwise.”_
>
> What about undefined places? Or if it is a dream, for example.

**§4.2 Scene card (layer 1)**  `SPEC §4.2`
> ¶ _“For each entry present, one line on its state in this scene ("Lena, wounded, hides that…”_
>
> What do you mean by "merged"?

**§4.3 Facts**  `SPEC §4.3`
> ¶ _“A state that a later fact replaces is closed, not erased (1.1, Graphiti): Lena living i…”_
>
> What about flashbacks an time jumps?

**§6.1 Two steps**  `SPEC §6.1`
> ¶ _“Inside each step, every record is a function of its inputs only: no clock, no random ch…”_
>
> What if a whole scene only tells about "him"? How reading only a scene can fill all the info?

**§6.2 Fingerprints decide what is out of date**  `SPEC §6.2`
> What about Libreto history? Can our index manage old changes, to be able to answer things like "Lena was blonde in previous versions, but she is brunette since May 5"?

**§6.5 Ordering, idle work and interruptions**  `SPEC §6.5`
> ¶ _“Idle means no typing for two minutes, or the window in the background.”_
>
> No typing or clicking.
> In the background for some time, it could be just a one second window switch.

**§7 What is refreshed when**  `SPEC §7`
> I like the queue idea. It can be managed by scripts and only updated when idle or when needed.

**§8.1 Finding candidates (layer 0)**  `SPEC §8.1`
> Maybe dates could also have a portrait. Or maybe when we add timelines.

**§8.2 Typing them (layer 1)**  `SPEC §8.2`
> Can our system detect misspelled names?

**§8.6 Gone from the book**  `SPEC §8.6`
> What if the writer renames a character by hand in all the book? Will the system notice that?

**§10 The writer's decisions**  `SPEC §10`
> ¶ _“Decision Recorded as Confirm a name, set its kind In canon/names.yaml Alias of, same as…”_
>
> Will Libreto ask things like "Are Jackson and the inspector the same person?"?

**§10 The writer's decisions**  `SPEC §10`
> To check if indexing works, we will need to spend good tokens by manually analyzing some novels and creating an index and then running our indexing process and compare both to identify gaps and new ideas.

**§11.1 The package of each question**  `SPEC §11.1`
> ¶ _“Command Returns search(words) Paragraphs and notes, with their place entry(name) Entry,…”_
>
> Could two entries have the same name?

**§12 Storage and performance**  `SPEC §12`
> ¶ _“Where. The Index is a single SQLite database with its full-text search, in the computer…”_
>
> Does it mean derived data is not backed up?

**§14 Versions and upgrades**  `SPEC §14`
> ¶ _“Out-of-date records that cost AI are remade little by little, as scenes are visited, or…”_
>
> A notice about big outdates should be given to the user.

**§17 Questions for the reviewer**  `SPEC §17`
> ¶ _“Confirming names. Confirm a name automatically after three scenes with the same kind (w…”_
>
> Auto.

**§17 Questions for the reviewer**  `SPEC §17`
> ¶ _“Stored model answers with the book. Keep them only on this computer (as now), or also i…”_
>
> Ok, but let's add an option, maybe someone does not want to share chats.

**§17 Questions for the reviewer**  `SPEC §17`
> ¶ _“Who knows what. Keep the knowers field in v1? It costs little and matters for mysteries…”_
>
> Yes.

**§17 Questions for the reviewer**  `SPEC §17`
> ¶ _“Portraits. Made at idle for every listed entry, or only when a page is opened? Recommen…”_
>
> Ok.

<!-- SPEC-NOTES-DOC libreto-index-spec-v1 -->
<!-- SPEC-NOTES-DATA
{"s-spec-2~10lg8md":"Isn't IX-4 out of the Index? If it is rebuilt from text, that part can't come from there.\nIX-8: So if the user asks a question to the AI, the AI has some context extracted from the index, conversation and so. But if then the AI needs to query the index, is it a second turn or a tool use?","s-spec-2~10lg8md~q":"# Rule IX-1 The writer's data and the derived data are kept apart. The writer's data is…","s-spec-3-2":"So hashes of everything changes when a paragraph changes?","s-spec-4-1":"Something I don't understand. Let's suppose the next dialog line:\n--You're right --he told her.\nIs this a paragraph? How is determined who is he and who is her? What is stored about this line and how?","s-spec-4-2~b0c9xr":"What about undefined places? Or if it is a dream, for example.","s-spec-4-2~b0c9xr~q":"Point of view, place and story time, when the text makes them clear; empty otherwise.","s-spec-4-2~odpmrd":"What do you mean by \"merged\"?","s-spec-4-2~odpmrd~q":"For each entry present, one line on its state in this scene (\"Lena, wounded, hides that…","s-spec-4-3~1dgciop":"What about flashbacks an time jumps?","s-spec-4-3~1dgciop~q":"A state that a later fact replaces is closed, not erased (1.1, Graphiti): Lena living i…","s-spec-6-1~7vo1kw":"What if a whole scene only tells about \"him\"? How reading only a scene can fill all the info?","s-spec-6-1~7vo1kw~q":"Inside each step, every record is a function of its inputs only: no clock, no random ch…","s-spec-6-2":"What about Libreto history? Can our index manage old changes, to be able to answer things like \"Lena was blonde in previous versions, but she is brunette since May 5\"?","s-spec-6-5~15z79sx":"No typing or clicking.\nIn the background for some time, it could be just a one second window switch.","s-spec-6-5~15z79sx~q":"Idle means no typing for two minutes, or the window in the background.","s-spec-7":"I like the queue idea. It can be managed by scripts and only updated when idle or when needed.","s-spec-8-1":"Maybe dates could also have a portrait. Or maybe when we add timelines.","s-spec-8-2":"Can our system detect misspelled names?","s-spec-8-6":"What if the writer renames a character by hand in all the book? Will the system notice that?","s-spec-10~1wztd77":"Will Libreto ask things like \"Are Jackson and the inspector the same person?\"?","s-spec-10~1wztd77~q":"Decision Recorded as Confirm a name, set its kind In canon/names.yaml Alias of, same as…","s-spec-10":"To check if indexing works, we will need to spend good tokens by manually analyzing some novels and creating an index and then running our indexing process and compare both to identify gaps and new ideas.","s-spec-11-1~1lvnlsx":"Could two entries have the same name?","s-spec-11-1~1lvnlsx~q":"Command Returns search(words) Paragraphs and notes, with their place entry(name) Entry,…","s-spec-12~1dzrxh3":"Does it mean derived data is not backed up?","s-spec-12~1dzrxh3~q":"Where. The Index is a single SQLite database with its full-text search, in the computer…","s-spec-14~1ljj1g6":"A notice about big outdates should be given to the user.","s-spec-14~1ljj1g6~q":"Out-of-date records that cost AI are remade little by little, as scenes are visited, or…","s-spec-17~yjt2ka":"Auto.","s-spec-17~yjt2ka~q":"Confirming names. Confirm a name automatically after three scenes with the same kind (w…","s-spec-17~1o8n75i":"Ok, but let's add an option, maybe someone does not want to share chats.","s-spec-17~1o8n75i~q":"Stored model answers with the book. Keep them only on this computer (as now), or also i…","s-spec-17~30281j":"Yes.","s-spec-17~30281j~q":"Who knows what. Keep the knowers field in v1? It costs little and matters for mysteries…","s-spec-17~1vsj7rm":"Ok.","s-spec-17~1vsj7rm~q":"Portraits. Made at idle for every listed entry, or only when a page is opened? Recommen…"}
-->