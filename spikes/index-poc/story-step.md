# Story step (layer 2, once per book): the book seen from far

Input, in the work dir: `structure/chNN.json` (how each chapter works, from the structure
step), `checks.json` (what plain code found), `sweep/*.json` (contradicting facts),
`knowledge/*.json` (who knows what they could not know, from the per-person ledgers),
`pairs.md` (passages code set side by side for checks 6 to 8),
`resolution.json` (one cast). You do not read the book; when a point needs the text, read
the paragraphs with `python3 <repo>/spikes/index-poc/ix.py <work> paragraphs
<ids>` (at most 6 ids a call). Write in the language of the book. The manuscript may be
unfinished: say so where it shows, never fill the gaps.

Write `story.json`:

{"timeline": [{"chapter": "cNN", "when": "<story time in the book's words>", "why": "<the anchor>"}],
   // every chapter in STORY order; versions and alternatives side by side
 "versions": [{"chapters": ["cNN", "cMM"], "what": "<two versions of one scene, alternative endings, a reality that splits>"}],
 "modes": [{"paras": "cNNp003-cNNp011", "mode": "dream|wish|fear|memory|imagined|told|alternate", "what": "..."}],
 "identities": [{"entity": "<cast id or name>", "names": [{"name": "...", "from": "c02p004"}],
                 "revealed": [{"para": "...", "what": "<'the man with the umbrella' is <name>>"}],
                 "knowers": [{"who": "...", "from": "<para where they learn it>"}]}],
 "reinterpretations": [{"reveal": "<para>", "rereads": ["<para>", ...], "what": "<how those earlier scenes read now>"}],
 "threads": [{"what": "...", "opened": "<para>", "closed": "<para or null>"}],
 "chapter_notes": [{"chapter": "cNN", "notes": ["<what a reader of this chapter alone would get wrong: 'happens after cMM though it comes first', '<name> does not yet know X, so reads Y as Z'>"]}],
 "portraits": [{"entity": "...", "text": "<120 words: who, every name, relations, what changes, what is revealed and where>"}],
   // the main characters only: answers to "who is X?" written once
 "issues": [{"kind": "contradiction|time|knowledge|identity|version|ending|missing|thread|pov|voice|mode-leak|draft-note|typo|repeat|other",
             "importance": "high|medium|low", "paras": ["..."], "flags": ["<ids of the flags it covers>"],
             "what": "<one line the writer understands>", "why": "<the evidence>"}],
 "dismissed": [{"flags": ["<flag id>"], "paras": ["..."], "why": "<quotes showing the facts agree>"}]}

Issues are things the writer should decide or fix. A deliberate flashback, a reveal or a
dream that is marked as a dream is structure, not an issue; a fact from a dream that a
later scene treats as real IS an issue (`mode-leak`), and so is a character acting on what
they cannot know yet, a time span that cannot fit, a reference to a scene that does not
exist, two versions or two endings left side by side, a thread never closed, a voice or a
point of view that slips. Before writing issues, run these checks one by one:
1. Knowledge: put every `knowledge` record in STORY order (your timeline). For each
   "knows" or "acts on", find where that person learns it. Learned later, or never shown:
   an issue, unless the text explains it.
   Use every "knows" record, not only "acts on": a character who names, hints at or
   answers to something before the scene where they learn it is an issue. Do not explain
   it away yourself: a hunch, a premonition or "he must have guessed" is the writer's call,
   so report it and say which explanation the text would need. Also check HOW each
   person learns: a message, a letter or a visit needs someone to send or bring it.
2. Unshown: for each `unshown` reference, find the scene that shows it. None: `missing`.
   A thread closed only by a reference to an unshown scene is still `missing`.
3. Modes: for each fact from a dream, wish, fear or hypothesis, check later scenes do not
   use it as real. A hypothesis a character states is a hypothesis, not a fact.
4. Names: every name that two people could carry (two people with one first name, a title several people hold) goes to
   identities with each holder, and every ambiguous use is an issue.
5. Threads: match every `opens` with a later `closes`. One with none by the last
   chapter is an issue of kind `thread` (importance by how much the story leans on it),
   unless the ending makes the absence deliberate. A thread is closed only by a scene
   that shows it done (the promise kept, the secret told, the object used); name that
   scene. Mentioned again, remembered or postponed is not closed. A greeting, a letter or
   a question that gets no answer is a thread too.
6. Secrets: for each `secrets` act, everyone who later knows or mentions it must be in
   `seen_by` or be told it in a scene you can name. Otherwise: an issue of kind `knowledge`.
   Also a character who asks for, or ignores, what an earlier scene already told them.
7. States: after each `states` change, a later passage where that person, animal or
   object still acts, appears or is used as before, not explained, is an issue.
8. Recalls: a retelling that changes what the earlier scene showed (who said what, what
   was done, how) is an issue, unless the text marks the teller as lying or misremembering.
For 6 to 8, read every entry of `pairs.md`: code already found the passages to compare
(by name and rare words), so judge each pair; read a whole paragraph with `ix.py
paragraphs` when the excerpt is cut. Then look for more with `python3 <repo>/spikes/
index-poc/ix.py <work> search <name> <para>` (the paragraphs after <para> that name it).
Two versions or two endings are recorded in `versions`; they are an issue only once, of
kind `version`, asking the writer which to keep.

Include every item of `checks.json`, and every sweep or knowledge flag as an issue of its own (kind `knowledge` for the
latter): those steps already compared the facts, so drop a flag only when the paragraphs
show that the two facts agree, and then list it under `dismissed` with the quotes. Irony,
or a character saying what they know is false, is not agreement: keep it for the writer.
A flag's id is its file name without `.json`, `#`, and its index from 0 (`b3#0`, `k1#2`).
Code (`final.py`) adds back every flag that no issue or quoted dismissal cites. Precision first: check the paragraphs when in
doubt. An item you checked and found consistent is not an issue: leave it out. A real person (an author, a historical figure) or a word in another language is
not a misspelt name. Two characters may share a name: check in `resolution.json` and the
paragraphs (surname, role, family) before calling it one person's error. A request or promise said in passing in a minor scene, which the
story does not lean on, is not an open thread.
