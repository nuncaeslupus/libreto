"""Chain update (plain code): after the writer edits the book, redo only what depends on the change.

Layers, each built from the one below; every product records the hash of what it was built from:
  0 book/chNN.txt (paragraphs)          -> 1 claims/chNN.json + structure/chNN.json (one small-model call each)
  1 claims (cast names)                 -> 2a resolution.json (large model; new names attach by code when unambiguous)
  1 claims + 2a                         -> 2b dossiers/*.md (code) -> 2c sweep/bN.json (large model, per batch)
  1 structure + 0                       -> pairs.md, checks.json (code)
  2c + 1 structure + pairs + checks     -> 3 story.json (large model, once)

usage: python3 update.py <work> plan     -> which calls are stale (writes nothing but update-plan.json)
       python3 update.py <work> delta    -> <work>/delta: only new claims and the old ones on their topics,
                                            for the sweep; old flags on changed chapters are dropped
       python3 update.py <work> merge    -> delta flags join sweep/ as dN.json
       python3 update.py <work> attach   -> new cast names that match one entity's name elsewhere join it
       python3 update.py <work> batches  -> keep unchanged batches, pack changed or new dossiers apart
       python3 update.py <work> commit   -> record the hashes after the stale calls were redone
"""
import hashlib, json, re, shutil, sys
from collections import defaultdict
from pathlib import Path

def h(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16] if path.exists() else None

def load(p, default):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default

def current(work):
    return {"book": {f.stem: h(f) for f in sorted((work / "book").glob("ch*.txt"))},
            "claims": {f.stem: h(f) for f in sorted((work / "claims").glob("ch*.json"))},
            "dossiers": {f.stem: h(f) for f in sorted((work / "dossiers").glob("*.md"))}}

def cast_names(work, stem):
    c = load(work / "claims" / f"{stem}.json", {})
    return {(c.get("scene"), e["name"]) for e in c.get("cast", [])}

def plan(work):
    st, now = load(work / "index-state.json", {}), current(work)
    old = st.get("book", {})
    chapters = [s for s, x in now["book"].items() if old.get(s) != x]
    deleted = [s for s in old if s not in now["book"]]  # their claims and flags must go
    for s in deleted:
        for sub in ("claims", "structure"): (work / sub / f"{s}.json").unlink(missing_ok=True)
    res = load(work / "resolution.json", {"entities": []})
    members = {tuple(m) for e in res["entities"] for m in e["members"]}
    new_names = sorted({n for s in now["claims"] if st.get("claims", {}).get(s) != now["claims"][s]
                        for n in cast_names(work, s)} - members)
    built = st.get("swept", {})  # batch index -> dossier hashes it was swept with
    batches = load(work / "sweep-batches.json", [])
    sweep = [i for i, b in enumerate(batches)
             if built.get(str(i)) != {d: now["dossiers"].get(d) for d in b}]
    out = {"chapter_calls": chapters, "deleted": deleted, "names_to_resolve": [list(x) for x in new_names],
           "sweep_batches": sweep, "story": bool(chapters or deleted or sweep or new_names)}
    (work / "update-plan.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: (len(v) if isinstance(v, list) else v) for k, v in out.items()}))

def attach(work):
    """A new (chapter, name) joins an entity when exactly one entity already holds that name."""
    res = json.loads((work / "resolution.json").read_text(encoding="utf-8"))
    by = {}
    for e in res["entities"]:
        for _, n in e["members"]:
            by.setdefault(n.lower(), set()).add(e["id"])
    left = []
    for ch, name in load(work / "update-plan.json", {}).get("names_to_resolve", []):
        ids = by.get(name.lower(), set())
        if len(ids) == 1:
            next(e for e in res["entities"] if e["id"] in ids)["members"].append([ch, name])
        else:
            left.append([ch, name])
    (work / "resolution.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print("attached by code", len(load(work / "update-plan.json", {}).get("names_to_resolve", [])) - len(left),
          "left for the resolve step", len(left))
    if left: print(json.dumps(left, ensure_ascii=False))

def batches(work, size=30000):
    """Unchanged batches keep their index (and their sweep); changed and new dossiers go to new batches."""
    st, now = load(work / "index-state.json", {}), current(work)
    old = load(work / "sweep-batches.json", [])
    swept = st.get("swept", {})
    keep, loose = [], []
    for i, b in enumerate(old):
        if swept.get(str(i)) == {d: now["dossiers"].get(d) for d in b}:
            keep.append(b)
        else:
            loose += [d for d in b if d in now["dossiers"]]
            swept.pop(str(i), None)
    placed = {d for b in old for d in b}
    loose += [d for d in now["dossiers"] if d not in placed]
    sizes = {d: (work / "dossiers" / f"{d}.md").stat().st_size for d in loose}
    out = [b if b in keep else [] for b in old]  # stale slots are refilled in place
    free = [i for i, b in enumerate(out) if not b]
    cur, n = [], 0
    for d in sorted(loose, key=sizes.get, reverse=True):
        if cur and n + sizes[d] > size:
            (out.__setitem__(free.pop(0), cur) if free else out.append(cur)); cur, n = [], 0
        cur.append(d); n += sizes[d]
    if cur: (out.__setitem__(free.pop(0), cur) if free else out.append(cur))
    while out and not out[-1]: out.pop()  # keep inner empty slots: indices name sweep files
    for i in range(len(out), len(old)):
        (work / "sweep" / f"b{i}.json").unlink(missing_ok=True)
    (work / "sweep-batches.json").write_text(json.dumps(out, indent=0), encoding="utf-8")
    st["swept"] = swept
    (work / "index-state.json").write_text(json.dumps(st, indent=1), encoding="utf-8")
    print("batches", len(out), "kept", len(keep), "to sweep", len(out) - len(keep))

ROW = re.compile(r"^(c\d+)p\d+ \| ")

def chap(p):  # "c103p004" -> "c103" (a fixed slice breaks from chapter 100 on)
    m = re.match(r"c\d+", p)
    return m.group(0) if m else p

def delta(work, size=30000):
    """The sweep compares claims; after an edit only pairs with a new claim are new. Code keeps,
    for each changed entity, its new claims and the old ones that share a rare word with them."""
    sys.path.insert(0, str(Path(__file__).parent))
    def stems(text):  # short words count here ("vino", "boat"): the delta is small anyway
        return {w[:5] for w in re.findall(r"[^\W\d_]{4,}", text.lower())}
    plan_ = load(work / "update-plan.json", {})
    work = work.resolve()  # symlinks below need absolute targets
    changed = {"c" + s[2:] for s in plan_.get("chapter_calls", []) + plan_.get("deleted", [])}
    d = work / "delta"
    if d.exists(): shutil.rmtree(d)
    (d / "dossiers").mkdir(parents=True); (d / "sweep").mkdir()
    for name in ("book", "claims", "structure", "resolution.json"):
        if (work / name).exists(): (d / name).symlink_to(work / name)
    rows = {f.stem: [l for l in f.read_text(encoding="utf-8").splitlines() if ROW.match(l)]
            for f in (work / "dossiers").glob("*.md")}
    count = defaultdict(int)
    allrows = [r for rs in rows.values() for r in rs]
    for r in allrows:
        for st in stems(r.split(" | ")[1]): count[st] += 1
    common = {st for st, n in count.items() if n > len(allrows) / 100}
    sizes = {}
    for eid, rs in rows.items():
        new = [r for r in rs if ROW.match(r).group(1) in changed]
        if not new: continue
        title = (work / "dossiers" / f"{eid}.md").read_text(encoding="utf-8").splitlines()[0]
        if eid.startswith("mismo-detalle"):  # whole groups (also numbered parts) that hold a new claim
            text = (work / "dossiers" / f"{eid}.md").read_text(encoding="utf-8").split("\n### ")
            keep = [g for g in text[1:] if any(ROW.match(l) and ROW.match(l).group(1) in changed for l in g.splitlines())]
            body = "".join("\n### " + g for g in keep)
        else:
            skip = stems(title) | common
            keys = set().union(*(stems(r.split(" | ")[1]) for r in new)) - skip
            old = [r for r in dict.fromkeys(rs) if r not in new and stems(r.split(" | ")[1]) & keys]
            groups = defaultdict(set)  # the sweep checks these "same topic" groups first
            for r in new + old:
                for st in stems(r.split(" | ")[1]) & keys:
                    groups[st].add(r.split(" | ")[0])
            same = [f"{st}…: {', '.join(sorted(ps))}" for st, ps in sorted(groups.items())
                    if len(ps) > 1 and any(chap(p) in changed for p in ps) and len({chap(p) for p in ps}) > 1]
            body = (("\n## Same topic in different chapters (compare these first)\n" + "\n".join(same) + "\n") if same else "") \
                + "\n## All claims (new or changed: chapters " + ", ".join(sorted(changed)) + ")\n" + "\n".join(dict.fromkeys(new + old))
        if body.strip():
            (d / "dossiers" / f"{eid}.md").write_text(title + "\n" + body + "\n", encoding="utf-8")
            sizes[eid] = len(body)
    batches, cur, n = [], [], 0
    for eid in sorted(sizes, key=sizes.get, reverse=True):
        if cur and n + sizes[eid] > size: batches.append(cur); cur, n = [], 0
        cur.append(eid); n += sizes[eid]
    if cur: batches.append(cur)
    (d / "sweep-batches.json").write_text(json.dumps(batches, indent=0), encoding="utf-8")
    dropped = 0
    for f in (work / "sweep").glob("*.json"):  # a flag on a changed chapter is redone by the delta
        flags = json.loads(f.read_text(encoding="utf-8"))
        kept = [x for x in flags if not any(chap(p) in changed for p in x.get("paras", []))]
        dropped += len(flags) - len(kept)
        f.write_text(json.dumps(kept, ensure_ascii=False, indent=1), encoding="utf-8")
    print("delta dossiers", len(sizes), "batches", len(batches), "chars", sum(sizes.values()), "old flags dropped", dropped)

def merge(work):
    seen = {frozenset(x.get("paras", [])) for f in (work / "sweep").glob("*.json")
            for x in json.loads(f.read_text(encoding="utf-8"))}
    n, k = 0, len(list((work / "sweep").glob("d*.json")))  # new names: earlier deltas stay
    for f in sorted((work / "delta" / "sweep").glob("b*.json")):
        flags = [x for x in json.loads(f.read_text(encoding="utf-8")) if frozenset(x.get("paras", [])) not in seen]
        while (work / "sweep" / f"d{k}.json").exists(): k += 1
        (work / "sweep" / f"d{k}.json").write_text(json.dumps(flags, ensure_ascii=False, indent=1), encoding="utf-8")
        n += len(flags)
    print("merged", n, "new flags (flags already kept are not repeated)")

def commit(work):
    now = current(work)
    batches = load(work / "sweep-batches.json", [])
    st = {"book": now["book"], "claims": now["claims"],
          "swept": {str(i): {d: now["dossiers"].get(d) for d in b} for i, b in enumerate(batches)
                    if (work / "sweep" / f"b{i}.json").exists()}}
    (work / "index-state.json").write_text(json.dumps(st, indent=1), encoding="utf-8")
    print("recorded", len(st["book"]), "chapters,", len(st["swept"]), "swept batches")

if __name__ == "__main__":
    {"plan": plan, "delta": delta, "merge": merge, "attach": attach, "batches": batches, "commit": commit}[sys.argv[2]](Path(sys.argv[1]))
