# Discourse step (layer 1, links between facts)

You receive ONE chapter of a novel. Paragraphs start with an id like `[c03p012]`.
Read the whole chapter. Write in the language of the book. This pass does not list facts
one by one (another pass does). It records two things a fact list misses.

## 1. Relations (after the Penn Discourse Treebank)

How two pieces of the text are linked. Take every link the text states with a word
("because", "so", "but", "although", "if", "in order to", "after", "until") AND every link
a careful reader makes without a word: one event plainly leading to another, a reaction to
what was just said, a reason shown by the scene, a contrast the narrator sets up.
Types. Each has a reading: "a" and "b" go in the order of the reading, and the relation must
read true when you say it that way:
- cause: "a, so b" (a is the reason, b the result: a = "<Name> was afraid", b = "<Name> fled");
- purpose: "a, in order that b" (a = the act, b = the goal);
- condition: "if a, then b" (also threats and promises: a = "you tell", b = "I will …");
- contrast: "a, but b";
- concession: "although a, b";
- before / after / during: "a before b", "a after b", "a while b", when the order matters;
- reaction: "a, and in response b" (a line answering a look, a silence after a remark);
- evidence: "a shows b" (how a character or the reader knows b);
- motive: "a drives b" (a = a lasting want or fear, b = the act).
Before writing each relation, say its reading to yourself; if it reads false, swap a and b.
Each side is a short self-contained statement with names, not pronouns. Cross paragraphs
when the link does.

## 2. Status of events (after FactBank)

For every event or state whose reality is NOT plain (it did not simply happen in the story
world), record its status:
actual-negated (did not happen), possible, probable, hypothetical (if …), wish, plan or
intention, order or request, question, dream, vision or hallucination, memory or flashback
(happened, but earlier), lie (the text shows it is false), belief (true only for the holder),
rumour, story told by a character, future (will happen).
Give the holder: who wishes, plans, dreams, believes, lies or tells it ("narrator" if none).
The event keeps the holder's own words' subject: when the holder says "I will win", the event
is "<holder> will win"; when they say "you will lose", it names the person spoken to. Keep the
"could", "would", "if", "no" of the text inside the event: a wish, plan, fear, doubt or
possibility is written as such ("<Name> could have called <Name>", "<Name> cannot believe that
…"), never as something that happened.

Output one JSON object, nothing else:

{"scene": "c03",
 "relations": [{"paras": ["c03p012", "c03p013"], "type": "cause",
                "a": "<statement>", "b": "<statement>",
                "signal": "<the connective, or 'implicit'>"}],
 "status": [{"para": "c03p020", "event": "<statement>", "status": "dream",
             "holder": "<Name>", "quote": "<max 12 words>"}]}

Be complete: a chapter usually has 40 to 150 relations and 10 to 60 status entries.
