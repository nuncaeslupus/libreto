# Frame step (layer 1b): events and speech as frames

Input: one or more `claims/chNN.json` files (each has `claims`: para, subject, text, quote,
kind, said_by). You do not read the book.

For every claim that tells something that happens (an action, an arrival, a meeting, a
gift, a letter, a death) or that someone says, write one frame. Skip claims that only
describe a state (looks, age, job): another step handles those.

- Event: `{"i", "t": "event", "who", "act", "what", "to", "where", "when", "how"}`.
  `who` does it; `act` is the verb in a few words; `what` is the thing done or given; `to`
  is the person it is done to or with; `where`, `when`, `how` as the claim states them.
  If someone only tells or remembers the event, add `"told_by": "<name>"`.
- Speech: `{"i", "t": "speech", "who", "to", "type", "words"}`. `type` is one English word:
  statement, question, rhetorical, insult, oath, lie, promise, order, joke, secret, other.
  `words`: the gist in a few words, in the book's language.

`i` is the claim's index in its file, from 0. Names exactly as the claim writes them (code
resolves them); leave a field out when the claim does not say it. Values in the book's
language.

Write one JSON object per input file to `frames/chNN.json`: `{"frames": [...]}`. Check
each file loads with python3 json.
