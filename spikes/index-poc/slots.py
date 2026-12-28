"""Code comparison on slots: group subject · attribute · value by (entity, attribute).

usage: python3 slots.py WORK [entity|family|attr] [max_chars]
Reads WORK/claims/chNN.json, WORK/slots/chNN.json, WORK/resolution.json.
Writes WORK/slot-candidates.md (groups whose values differ across chapters) and
WORK/slot-batches.json (lists of group indexes, each batch under max_chars).
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

STOP = {"de", "het", "een", "the", "a", "an", "la", "el", "le", "der", "die", "das", "van", "of"}


FAMILY = {}
for fam, keys in {
    "names": "name first_name surname nickname title",
    "body": "age birth death alive sex hair eyes face height build scar voice health clothes",
    "social": "job rank wealth employer servant nationality origin",
    "kin": "spouse spouse_name parent child sibling relative friend enemy lover engaged_to",
    "own": "owner owned_by owner_of material colour size shape made_by given_by given_to price",
    "time": "date duration count distance time_of_day season weather",
    "place": "home lives_in location_at went_to came_from arrived_by",
    "mind": "habit likes dislikes fears wants believes opinion_of mood promise plan",
    "know": "knows does_not_know told_by told_to saw was_present was_absent secret",
}.items():
    for k in keys.split():
        FAMILY[k] = fam


def norm(v):
    return " ".join(w for w in re.findall(r"\w+", v.lower()) if w not in STOP)




def main(work, mode="entity", max_chars=30000):
    w = Path(work)
    res = json.loads((w / "resolution.json").read_text(encoding="utf-8"))["entities"]
    member = {(ch, name.lower()): e["id"] for e in res for ch, name in e["members"]}
    by_name = defaultdict(set)
    for e in res:
        for _, name in e["members"]:
            by_name[name.lower()].add(e["id"])
    groups = defaultdict(list)
    for f in sorted((w / "slots").glob("ch*.json")):
        claims = json.loads((w / "claims" / f.name).read_text(encoding="utf-8"))["claims"]
        ch = "c" + f.stem[2:]
        for s in json.loads(f.read_text(encoding="utf-8"))["slots"]:
            i = s.get("i")
            if not isinstance(i, int) or not 0 <= i < len(claims):
                continue
            c = claims[i]
            subj = s.get("s", "").strip()
            key = member.get((ch, subj.lower()))
            if not key:
                ids = by_name.get(subj.lower(), set())
                key = next(iter(ids)) if len(ids) == 1 else "~" + subj.lower()
            a0 = a = s.get("a", "")
            a = "all" if mode == "entity" else FAMILY.get(a, a) if mode == "family" else a
            groups[(key, a)].append((c["para"], (a0 + ": " if a != a0 else "") + s.get("v", ""), c["text"]))
    out, sizes = [], []
    for (ent, attr), rows in sorted(groups.items()):
        vals = {norm(v) for _, v, _ in rows}
        chs = {p.split("p")[0] for p, _, _ in rows}
        if len(vals) < 2 or len(chs) < 2:
            continue
        rows = sorted(set(rows))
        text = f"## {ent} · {attr}\n" + "".join(f"- {p}: {v} — {t}\n" for p, v, t in rows)
        out.append(text)
        sizes.append(len(text))
    batches, cur, n = [], [], 0
    for i, size in enumerate(sizes):
        if size > max_chars:  # the judge must see a whole group to compare every pair
            print(f"warning: group {i} has {size} chars > {max_chars}; batched alone", file=sys.stderr)
        if cur and n + size > max_chars:
            batches.append(cur)
            cur, n = [], 0
        cur.append(i)
        n += size
    if cur:
        batches.append(cur)
    (w / "slot-candidates.md").write_text("\n".join(out), encoding="utf-8")
    (w / "slot-batches.json").write_text(json.dumps(batches), encoding="utf-8")
    print("groups", len(groups), "candidates", len(out), "chars", sum(sizes), "batches", len(batches))


if __name__ == "__main__":
    main(sys.argv[1], *(sys.argv[2:3]), *(int(a) for a in sys.argv[3:]))
