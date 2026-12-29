# Scene step (upper layer: scenes, after craft and narratology)

You receive ONE chapter of a novel. Paragraphs start with an id like `[c03p012]`.
Read the whole chapter. Write in the language of the book, except the fixed English words
in the schema. Judge only from this chapter.

Split the chapter into scenes: a new scene starts when place, time or the set of people
present changes, or when the text breaks (blank line, ornament). Summary passages and
reflection between scenes are scenes too, with mode "summary" or "sequel".

For each scene record:
- paras: first and last paragraph id;
- mode: scene (shown moment by moment), summary (time told quickly), sequel (a character
  reacts, thinks, decides after a scene, after Swain), description, letter, dream, flashback;
- pov: whose eyes and mind the text follows (Genette's focalization: a name, "narrator",
  or "external" when no mind is entered);
- time: when, relative to the previous scene ("same evening", "two years later"), and
  duration of story time covered;
- place, present (names);
- summary: two sentences, with names;
- goal, conflict, outcome: what the POV character wants here, what opposes it, and how it
  ends (after Swain: "yes", "no", "yes, but", "no, and"); leave empty when not a scene;
- value_shift: the value at stake and its turn, after McKee ("trust: high → broken");
- tension: 1 to 5 (1 calm, 5 crisis); pace: slow, even or fast, judged by how much story
  time passes per page and how much happens;
- tone: up to three words (tender, ironic, grim, comic, tense, nostalgic …);
- emotions: the main feelings shown, each with who feels it;
- turning_point: true when the story changes direction here;
- open: questions the scene raises for the reader (suspense hooks), short;
- closed: earlier questions this scene answers, short.

Output one JSON object, nothing else:

{"chapter": "c03",
 "scenes": [{"paras": ["c03p001", "c03p014"], "mode": "scene", "pov": "<Name>",
             "time": "", "place": "", "present": [], "summary": "",
             "goal": "", "conflict": "", "outcome": "", "value_shift": "",
             "tension": 3, "pace": "even", "tone": [], "emotions": [{"who": "", "feeling": ""}],
             "turning_point": false, "open": [], "closed": []}]}
