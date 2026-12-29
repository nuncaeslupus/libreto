# Property categories (one call per list)

You get a JSON list of property names written by an earlier step that read a book. They are in
several languages and every one is worded differently. Give each one ONE category from this list,
so that facts about the same kind of thing can be compared later:

name, age, body (appearance, hair, eyes, height, voice), clothing, health (illness, injury, physical
state), death (alive or dead, how, when), mood (feeling, emotion at a moment), character (lasting
trait, temperament, opinion of someone's nature), habit (routine, what someone usually does),
skill (abilities, knowledge, languages, education), job (occupation, rank, title, role), money
(wealth, income, debt, price, cost), possession (objects, animals, property someone has or gives),
family (parent, child, sibling, spouse, other kin), bond (friend, enemy, love, acquaintance),
marriage (married, engaged, widowed, wedding), place (where someone lives or is, address, origin,
birthplace, nationality), travel (going, arriving, leaving, journeys), event (something done or
that happened), time (date, duration, how long ago, season, hour), number (counts and amounts not
covered above), knowledge (who knows, learns or ignores a fact), plan (intention, promise, wish),
speech (what someone said, wrote or claimed), thing (description of an object, building or place
itself), other.

Pick by meaning, not by the words: "número de casamentos" and "marriages arranged" are both
`number`; "cabelos" and "hair colour" are both `body`.

Output: a JSON object {"<property exactly as given>": "<category>"} with every property of the
list. Write it with python3 to the path you are given and check it loads and has one entry per
property.
