# Story step (layer 2, once per book): the book seen from far

Input, in the work dir: `structure/chNN.json` (how each chapter works, from the structure
step), `checks.json` (what plain code found), `sweep/*.json` (contradicting facts),
`resolution.json` (one cast). You do not read the book; when a point needs the text, read
the paragraphs with `python3 /home/claude/libreto/spikes/index-poc/ix.py <work> paragraphs
<ids>` (at most 6 ids a call). Write in the language of the book. The manuscript may be
unfinished: say so where it shows, never fill the gaps.

Write `story.json`:

{"timeline": [{"chapter": "c05", "when": "<story time in the book's words>", "why": "<the anchor>"}],
   // every chapter in STORY order; versions and alternatives side by side
 "versions": [{"chapters": ["c08", "c09"], "what": "<two versions of one scene, alternative endings, a reality that splits>"}],
 "modes": [{"paras": "c04p003-c04p011", "mode": "dream|wish|fear|memory|imagined|told|alternate", "what": "..."}],
 "identities": [{"entity": "<cast id or name>", "names": [{"name": "...", "from": "c02p004"}],
                 "revealed": [{"para": "...", "what": "<'the man with the umbrella' is <name>>"}],
                 "knowers": [{"who": "...", "from": "<para where they learn it>"}]}],
 "reinterpretations": [{"reveal": "<para>", "rereads": ["<para>", ...], "what": "<how those earlier scenes read now>"}],
 "threads": [{"what": "...", "opened": "<para>", "closed": "<para or null>"}],
 "chapter_notes": [{"chapter": "c01", "notes": ["<what a reader of this chapter alone would get wrong: 'happens after c05 though it comes first', '<name> does not yet know X, so reads Y as Z'>"]}],
 "portraits": [{"entity": "...", "text": "<120 words: who, every name, relations, what changes, what is revealed and where>"}],
   // the main characters only: answers to "who is X?" written once
 "issues": [{"kind": "contradiction|time|knowledge|identity|version|ending|missing|thread|pov|voice|mode-leak|draft-note|typo|repeat|other",
             "importance": "high|medium|low", "paras": ["..."],
             "what": "<one line the writer understands>", "why": "<the evidence>"}]}

Issues are things the writer should decide or fix. A deliberate flashback, a reveal or a
dream that is marked as a dream is structure, not an issue; a fact from a dream that a
later scene treats as real IS an issue (`mode-leak`), and so is a character acting on what
they cannot know yet, a time span that cannot fit, a reference to a scene that does not
exist, two versions or two endings left side by side, a thread never closed, a voice or a
point of view that slips. Before writing issues, run these checks one by one:
1. Knowledge: put every `knowledge` record in STORY order (your timeline). For each
   "knows" or "acts on", find where that person learns it. Learned later, or never shown:
   an issue, unless the text explains it.
2. Unshown: for each `unshown` reference, find the scene that shows it. None: `missing`.
   A thread closed only by a reference to an unshown scene is still `missing`.
3. Modes: for each fact from a dream, wish, fear or hypothesis, check later scenes do not
   use it as real. A hypothesis a character states is a hypothesis, not a fact.
4. Names: every name that two people could carry (two people with one first name, a title such as "the boss") goes to
   identities with each holder, and every ambiguous use is an issue.
Two versions or two endings are recorded in `versions`; they are an issue only once, of
kind `version`, asking the writer which to keep.

Include every item of `checks.json` and every sweep flag you
confirm. Precision first: check the paragraphs when in doubt.
