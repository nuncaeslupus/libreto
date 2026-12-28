# Hard cases the Index must handle

The owner's list (2026-12-28), grouped. Each case says what the Index stores so that a
short question gets the right answer. A manuscript is usually half written, so every
case can also be an error the writer has not fixed yet.

| # | Case | What the Index stores | What the writer is told |
|---|------|-----------------------|-------------------------|
| 1 | Flashback, flash-forward, frame story | per scene: story time relative to other scenes ("before c02", "the night of the fire"), even with no date | nothing, unless the order breaks (case 16) |
| 2 | Dream, wish, fear, imagined or hypothetical scene | per scene and per claim: mode `real / dream / wish / fear / memory / told / hypothetical` | a "fact" from a dream that the story later treats as real |
| 3 | Story inside the story, letters, a character's lie | claim `said_by`; lie marked when the book shows it false | a lie never revealed, if it looks unintended |
| 4 | Name change, alias, title passing to an heir | one entity, every name with the scene where it starts | a character called by the old name after the change |
| 5 | Identity reveal ("the man in the coat" is Harry; Harry is the killer) | identity link with the reveal scene; before it, who knows | answers about Harry say "revealed in c09" |
| 6 | Same name, two people; one title, several holders | separate entities; per-scene resolution | an ambiguous mention |
| 7 | Knowledge: who knows what, when | knowers per fact, the scene where each learns it | a character acting on something they cannot know yet |
| 8 | Two versions of a scene or chapter; alternative endings | `version_of` link; both kept, neither chosen | "c07 and c07b tell the same scene twice: keep one?" |
| 9 | Missing chapter or scene (referred to, never shown) | open references ("as he had promised in Lisbon") with no scene | a gap, with the references that point at it |
| 10 | Open threads (a gun shown, never fired; a promise never kept) | threads opened and closed per scene | threads still open at the end |
| 11 | Typos in names (Marta / Mrata), inconsistent spelling | near-duplicate names merged with a flag | every spelling, where it occurs |
| 12 | Writer's notes left in the text (TODO, [revisar], XXX) | notes found by plain code | the list, by chapter |
| 13 | Repeated or near-duplicate paragraphs | found by plain code (shingles) | the pairs |
| 14 | Point of view and voice: who narrates, a switch mid-chapter; how each character talks | POV per scene; speech traits per character | a switch that looks unintended; a character who stops talking like themself |
| 15 | Facts that contradict | the meta-index sweep (README, pipeline v2) | each pair, with quotes |
| 16 | Time that cannot fit (a pregnancy of 14 months, two places at once) | the story-time order plus durations | the impossible span |
| 17 | Time travel, loops, parallel realities | scene mode `alternate` plus a `reality` label | facts that leak between realities |
| 18 | Reveals that change earlier scenes | per reveal: the scenes it reinterprets | nothing; served when asked "what did X mean?" |

## How a question uses it

- "Who is Carlos?" is one call (`who`) that returns his portrait (written once at index
  time: relations, what changes), every name with where it starts, the reveals that
  concern him and the issues that mention him. The parts
  come from different stores; joining them is code, not a model.
- "Find every error" runs the stores in order (code checks, then the sweep, then the
  structure pass) and the app sorts the results by kind and importance.
- Answers likely to be asked (each main character, the timeline, the open threads) are
  written once at index time and served as they are until the scene changes.
