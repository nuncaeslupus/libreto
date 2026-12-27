"""Join step (plain code): merge entries across chapters, group facts, list contradiction candidates.

usage: python3 join.py <workdir>
"""
import json, re, sys
from collections import defaultdict
from itertools import combinations
from pathlib import Path

HONOR = {"mr", "mrs", "dr", "sir", "miss", "master", "the", "of", "g", "j"}
COMPARED = {"age", "appearance", "height", "eye_color", "hair", "occupation", "lives_at",
            "family", "alive", "cause_of_death", "weapon", "years_of_service", "handwriting", "will_heir"}
def norm(s):
    return " ".join(w for w in re.findall(r"\w+", s.lower()) if w not in HONOR)

def main(work):
    work = Path(work)
    cards = [json.loads(f.read_text(encoding="utf-8")) for f in sorted((work / "cards").glob("ch*.json"))]
    parent = {}
    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x: x = parent[x]
        return x
    def union(a, b): parent[find(a)] = find(b)
    names = defaultdict(int)
    primary = {norm(e["name"]) for c in cards for e in c["entries"]}
    people = {norm(e["name"]) for c in cards for e in c["entries"] if e.get("kind") == "person"}
    for c in cards:
        for e in c["entries"]:
            forms = [norm(e["name"])] + [norm(a) for a in e.get("aliases", []) if a[:1].isupper()]
            forms = [f for f in forms if len(f) > 2]
            names[norms := forms[0]] += 1
            for f in forms[1:]:
                if f not in primary:  # another entry's own name is not an alias (run 2)
                    union(f, forms[0])
            # 'henry jekyll' ~ 'jekyll': join a multiword name with its last word
            # no merging on a shared last word: in Spanish families share surnames (run 2)
    # a shorter name that begins exactly one longer name is that person ("maría josefa")
    for p in people:
        longer = [q for q in people if q.startswith(p + " ")]
        if len(longer) == 1:
            union(p, longer[0])
    def ent(subject):
        n = norm(subject)
        if n in parent or n.split()[-1:] and n.split()[-1] in parent:
            return find(n if n in parent else n.split()[-1])
        return n
    groups = defaultdict(list)
    for c in cards:
        for f in c["facts"]:
            groups[(ent(f["subject"]), f["property"])].append(f)
    cand = []
    for (e, prop), fs in groups.items():
        if prop not in COMPARED:  # free text is not compared until a large model maps it (spec 4.3)
            continue
        for a, b in combinations(fs, 2):
            if a["para"][:3] == b["para"][:3] and a["para"] == b["para"]:
                continue
            if norm(a["value"]) != norm(b["value"]):
                cand.append({"entity": e, "property": prop,
                             "a": {k: a.get(k) for k in ("value", "quote", "para", "kind")},
                             "b": {k: b.get(k) for k in ("value", "quote", "para", "kind")}})
    ents = defaultdict(set)
    for x in list(parent): ents[find(x)].add(x)
    out = {"entities": {k: sorted(v) for k, v in ents.items()}, "candidates": cand}
    (work / "joined.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("entities", len(ents), "fact groups", len(groups), "candidates", len(cand))
    for k, v in sorted(ents.items(), key=lambda kv: -len(kv[1]))[:6]: print(" ", k, sorted(v)[:8])

if __name__ == "__main__":
    main(*sys.argv[1:])
