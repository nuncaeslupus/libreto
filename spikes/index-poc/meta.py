"""Meta-index (plain code): cast input for the resolution step, then one dossier per entity.

usage: python3 meta.py <workdir> cast        -> cast-input.json
       python3 meta.py <workdir> dossiers    -> dossiers/*.md, sweep-batches.json (needs resolution.json)
"""
import json, re, sys
from collections import defaultdict
from pathlib import Path

BATCH = 30000  # characters of dossier per sweep call: larger batches made the sweep skim
STEM = 5       # a word's first letters stand for its topic (anteojos/anteojitos)

def stems(text):
    return {w[:STEM] for w in re.findall(r"[^\W\d_]{5,}", text.lower())}

def topics(rows, common, skip=frozenset(), most=6):
    """Groups of claims from different chapters that share a rare word: compare these first."""
    by = defaultdict(set)
    for r in rows:
        for st in stems(r.split(" | ")[1] + " " + r.split(" | ")[2]) - common - skip:
            by[st].add(r.split(" | ")[0])
    out = []
    for st, ps in sorted(by.items()):
        if 2 <= len(ps) <= most and len({x[:3] for x in ps}) > 1:
            out.append(f"{st}…: {', '.join(sorted(ps))}")
    return out

def chapters(work):
    return [json.loads(f.read_text(encoding="utf-8")) for f in sorted((work / "claims").glob("ch*.json"))]

def cast(work):
    out = []
    for ch in chapters(work):
        by = defaultdict(list)
        for c in ch["claims"]:
            by[c["subject"]].append(c["text"])
        for e in ch["cast"]:
            out.append({"ch": ch["scene"], "name": e["name"], "kind": e["kind"], "forms": e.get("forms", []),
                        "claims": len(by[e["name"]]), "sample": by[e["name"]][:3]})
    (work / "cast-input.json").write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
    print("cast entries", len(out))

REL = re.compile(r"\b(?:de|del|of)\s+(.+)$", re.I)


def owner(subject, scene, bych, byname):
    """The entity a relational subject hangs from: 'la madre de Jacobo' -> Jacobo's id.
    A name used in the same chapter wins; the book-wide lookup only holds unambiguous names."""
    m = REL.search(subject)
    if not m:
        return None
    full = m.group(1).strip().lower()
    tail = re.sub(r"^(?:la|el|los|las|the)\s+", "", full)
    keys = (full, tail)
    for eid in [bych.get((scene, k)) for k in keys] + [byname.get(k) for k in keys]:
        if eid:
            return eid  # every form in this chapter before any book-wide match
    return None


def relational(name):
    """'la madre de X' describes someone by X; 'María de la Cruz' is a name."""
    return bool(REL.search(name)) and name[:1].islower()


def dossiers(work):
    res = json.loads((work / "resolution.json").read_text(encoding="utf-8"))
    who, bych = {}, {}
    names, words = defaultdict(set), defaultdict(set)  # book-wide, kept only when one entity has it
    for e in res["entities"]:
        for ch, name in e["members"]:
            who[(ch, name)] = e["id"]
            bych[(ch, name.lower())] = e["id"]
            names[name.lower()].add(e["id"])
            if not relational(name):  # "the father of X" names the father, not X
                for w in re.findall(r"\w{3,}", name.lower()):
                    words[w].add(e["id"])
    byname = {k: next(iter(v)) for k, v in names.items() if len(v) == 1}
    for w, ids in words.items():
        if len(ids) == 1:
            byname.setdefault(w, next(iter(ids)))
    lines = defaultdict(list)
    unresolved = 0
    for ch in chapters(work):
        for c in ch["claims"]:
            eid = who.get((ch["scene"], c["subject"]))
            if eid is None:
                unresolved += 1
                eid = "otros"
            said = "" if c.get("said_by") in (None, "", "narrator", "narrador") else f" [dice: {c['said_by']}]"
            row = f"{c['para']} | {c['text']} | «{c.get('quote', '')}»{said}"
            lines[eid].append(row)
            other = owner(c["subject"], ch["scene"], bych, byname)  # "the wife of X": X must see it too
            if other and other != eid:
                lines[other].append(f"{row} (sobre: {c['subject']})")
            if c.get("kind") in ("time", "count"):
                lines["tiempo-y-cifras"].append(f"{row} ({c['subject']})")
    d = work / "dossiers"; d.mkdir(exist_ok=True)
    for old in d.glob("*.md"):
        old.unlink()  # an entity gone from resolution.json must not keep its dossier
    names = {e["id"]: e["name"] for e in res["entities"]}
    count = defaultdict(int)  # words in more than 1% of all claims carry no topic
    allrows = [r for k, rs in lines.items() if k != "tiempo-y-cifras" for r in rs]
    for r in allrows:
        for st in stems(r.split(" | ")[1]): count[st] += 1
    common = {st for st, n in count.items() if n > len(allrows) / 100}
    sizes = {}
    for eid, rows in lines.items():
        skip = stems(names.get(eid, eid))
        same = topics(rows, common, skip, most=6)
        head = ("## Same topic in different chapters (compare these first)\n" + "\n".join(same) + "\n\n## All claims\n") if same else ""
        text = f"# {names.get(eid, eid)}\n\n" + head + "\n".join(rows) + "\n"
        (d / f"{eid}.md").write_text(text, encoding="utf-8"); sizes[eid] = len(text)
    batches, cur, n = [], [], 0
    for eid in sorted(sizes, key=sizes.get, reverse=True):
        if cur and n + sizes[eid] > BATCH:
            batches.append(cur); cur, n = [], 0
        cur.append(eid); n += sizes[eid]
    if cur: batches.append(cur)
    (work / "sweep-batches.json").write_text(json.dumps(batches, indent=0), encoding="utf-8")
    print("dossiers", len(lines), "unresolved claims", unresolved, "batches", len(batches), "chars", sum(sizes.values()))

if __name__ == "__main__":
    {"cast": cast, "dossiers": dossiers}[sys.argv[2]](Path(sys.argv[1]))
