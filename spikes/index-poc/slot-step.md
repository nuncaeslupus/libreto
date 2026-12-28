# Slot step (layer 1b): turn claims into subject · attribute · value

Input: one or more `claims/chNN.json` files (each has `claims`: para, subject, text, quote,
kind). You do not read the book.

For every claim, write the slots it states: what it says about whom, as
`subject · attribute · value`. A claim can give 0, 1 or several slots. The goal: two claims
that could contradict each other must get the SAME subject and attribute, so code can put
them side by side.

- `s`: the claim's subject exactly as written in the claim (code resolves names). If the
  fact is about a thing (a portrait, a house, a pet), the thing is the subject: "the
  portrait of X is a pencil drawing" → s = "portrait of X", not X.
- `a`: an English snake_case key. Use these when they fit; else make one in the same style
  and reuse it for the whole input:
  `name, first_name, surname, nickname, title, age, birth, death, alive, sex, nationality,
  hair, eyes, face, height, build, scar, voice, clothes, health, job, rank, wealth, home,
  origin, lives_in, location_at, spouse, spouse_name, parent, child, sibling, relative,
  friend, enemy, lover, engaged_to, employer, servant, owner, owned_by, material, colour,
  size, shape, made_by, given_by, given_to, price, count, date, duration, distance,
  time_of_day, season, weather, habit, likes, dislikes, fears, wants, believes, opinion_of,
  knows, does_not_know, told_by, told_to, saw, was_present, was_absent, said, did,
  went_to, came_from, arrived_by, state, mood, promise, secret, cause, reason, plan`.
  Kinship and ownership go both ways: "Y's dog Z" → (Z, owned_by, Y) and (Y, owner_of, Z).
  For `knows`, `told_by`, `saw`, the value names the fact or event in a few words.
- `v`: the value in a few words, in the book's language, as the claim states it. Numbers as
  digits. Keep negation in the value ("not X", "never").

Write one JSON object per input file to `slots/chNN.json`:
`{"slots": [{"i": <claim index in that file, from 0>, "s": "...", "a": "...", "v": "..."}]}`
Check each file loads with python3 json.
