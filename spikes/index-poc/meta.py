"""Meta-index (plain code): cast input for the resolution step, then one dossier per entity.

usage: python3 meta.py <workdir> cast        -> cast-input.json
       python3 meta.py <workdir> dossiers    -> dossiers/*.md, sweep-batches.json (needs resolution.json)
       python3 meta.py <workdir> ledgers     -> ledgers/*.md, ledger-batches.json: per person, in book order,
                                            where they are, what they learn, know, see and say
       python3 meta.py <workdir> pairs       -> pairs.md: passages to set side by side (needs structure/)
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


def mentioned(text, byname, common):
    """Entities named in a claim's text: 'X killed Y' must reach Y's dossier too."""
    low = text.lower()
    words = set(re.findall(r"\w{4,}", low))
    hits = {eid for key, eid in byname.items()
            if (key in words and key not in common) or (" " in key and len(key) > 6 and key in low)}
    return hits


def echoes(lines, names, rare, most=3):
    """Rare words shared by claims of different entities in different chapters, with the rows.
    The sweep reads one dossier at a time; an object described under its owner in one chapter
    and under the room in another only meets here."""
    by, rows = defaultdict(set), {}
    for eid, rs in lines.items():
        if eid == "tiempo-y-cifras":
            continue
        for r in rs:
            if r.endswith(")") and "(sobre: " in r:
                continue  # a copy under a mentioned entity, already compared there
            para = r.split(" | ")[0]
            rows[para, eid] = r
            for st in stems(r.split(" | ")[1]) & rare:
                by[st].add((para, eid))
    out, seen = [], set()
    for st, hits in sorted(by.items()):
        paras = frozenset(p for p, _ in hits)
        if 2 <= len(paras) <= most and len({p[:3] for p in paras}) > 1 and len({e for _, e in hits}) > 1 \
                and paras not in seen:
            seen.add(paras)
            out.append(f"### {st}…\n" + "\n".join(f"{rows[h]} [{names.get(h[1], h[1])}]" for h in sorted(hits)))
    return "\n\n".join(out)


def relational(name):
    """'la madre de X' describes someone by X; 'María de la Cruz' is a name."""
    return bool(REL.search(name)) and name[:1].islower()


GROUPS = {"look": "looks", "trait": "traits-habits", "habit": "traits-habits", "place": "places",
          "object": "things", "relation": "relations", "knowledge": "knowledge", "time": "time-counts",
          "count": "time-counts", "event": "events", "cause": "events"}  # any other kind: states-opinions


def split(eid, rows, kinds):
    """A dossier over BATCH skims in one call (dense claims make 150k-char dossiers): split it by
    kind of fact, so looks meet looks and habits meet habits, then by book order within a kind."""
    if sum(len(r) + 1 for r in rows) <= BATCH:
        return [(eid, rows)]
    groups = defaultdict(list)
    for r in rows:
        groups[GROUPS.get(kinds.get(r, ""), "states-opinions")].append(r)
    out = []
    for g, rs in sorted(groups.items()):
        chunk, n, i = [], 0, 0
        for r in rs:
            if chunk and n + len(r) > BATCH:
                out.append((f"{eid}--{g}{i or ''}", chunk)); chunk, n, i = [], 0, i + 1
            chunk.append(r); n += len(r) + 1
        out.append((f"{eid}--{g}{i or ''}", chunk))
    return out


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
    kinds = {}  # row -> claim kind, to split an entity too big for one sweep call
    unresolved = 0
    freq = defaultdict(int)  # a name word found in many claims ("casa", "señor") links nothing
    for ch in chapters(work):
        for c in ch["claims"]:
            for w in set(re.findall(r"\w{4,}", c["text"].lower())):
                freq[w] += 1
    total = sum(len(ch["claims"]) for ch in chapters(work)) or 1
    mention_common = {w for w, n in freq.items() if n > total / 100}
    for ch in chapters(work):
        for c in ch["claims"]:
            eid = who.get((ch["scene"], c["subject"]))
            if eid is None:
                unresolved += 1
                eid = "otros"
            said = "" if c.get("said_by") in (None, "", "narrator", "narrador") else f" [dice: {c['said_by']}]"
            row = f"{c['para']} | {c['text']} | «{c.get('quote', '')}»{said}"
            lines[eid].append(row); kinds[row] = c.get("kind", "")
            others = {owner(c["subject"], ch["scene"], bych, byname)}  # "the wife of X": X must see it too
            others |= mentioned(c["text"] + " " + c.get("quote", ""), byname, mention_common)  # "X killed Y": Y too
            for other in sorted(o for o in others if o and o != eid):
                lines[other].append(f"{row} (sobre: {c['subject']})"); kinds[lines[other][-1]] = c.get("kind", "")
            if c.get("kind") in ("time", "count"):
                lines["tiempo-y-cifras"].append(f"{row} ({c['subject']})"); kinds[lines["tiempo-y-cifras"][-1]] = c["kind"]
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
        same_all = topics(rows, common, stems(names.get(eid, eid)), most=6)  # whole entity: a pair split
        for part, prow in split(eid, rows, kinds):                          # across parts stays visible
            ids = {r.split(" | ")[0] for r in prow}
            same = [t for t in same_all if ids & set(t.split(": ", 1)[1].split(", "))]
            head = ("## Same topic in different chapters (compare these first)\n" + "\n".join(same) + "\n\n## All claims\n") if same else ""
            title = names.get(eid, eid) + (f" ({part.split('--')[1]})" if "--" in part else "")
            text = f"# {title}\n\n" + head + "\n".join(prow) + "\n"
            (d / f"{part}.md").write_text(text, encoding="utf-8"); sizes[part] = len(text)
    rare = {st for st, n in count.items() if n <= 3}
    allnames = set().union(*(stems(n) for n in names.values())) if names else set()
    echo = echoes(lines, names, rare - allnames)  # one thing told in two places under two entities
    if echo:
        parts, cur = [], ""
        for i, block in enumerate(echo.split("\n### ")):  # one detail per group; keep each group whole
            block = block if i == 0 else "### " + block
            if cur and len(cur) + len(block) > BATCH:
                parts.append(cur); cur = ""
            cur += block + ("" if block.endswith("\n") else "\n")
        parts.append(cur)
        for i, part in enumerate(parts):
            name = f"mismo-detalle{i or ''}"
            text = "# Mismo detalle bajo entidades distintas (compare these first)\n\n" + part
            (d / f"{name}.md").write_text(text, encoding="utf-8"); sizes[name] = len(text)
    batches, cur, n = [], [], 0
    for eid in sorted(sizes, key=sizes.get, reverse=True):
        if cur and n + sizes[eid] > BATCH:
            batches.append(cur); cur, n = [], 0
        cur.append(eid); n += sizes[eid]
    if cur: batches.append(cur)
    if (work / "index-state.json").exists():
        print("index-state.json found: keeping sweep-batches.json; run update.py <work> batches")
    else:
        (work / "sweep-batches.json").write_text(json.dumps(batches, indent=0), encoding="utf-8")
    print("dossiers", len(lines), "unresolved claims", unresolved, "batches", len(batches), "chars", sum(sizes.values()))

def pairs(work, most=4):
    """Code finds the passages the story step must compare: what follows a change of state,
    where a secret shows up again, what scene a retelling retells. No word lists: rarity only."""
    paras = {}
    for f in sorted((work / "book").glob("ch*.txt")):
        for line in f.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\[(c\d+p\d+)\]\s*(.*)", line)
            if m: paras[m.group(1)] = m.group(2)
    low = {p: t.lower() for p, t in paras.items()}
    pst = {p: stems(t) for p, t in paras.items()}
    df = defaultdict(int)
    for ss in pst.values():
        for st in ss: df[st] += 1
    rare = {st for st, n in df.items() if n <= max(3, len(paras) // 100)}  # in at most 1% of paragraphs
    def name_word(who):  # the rarest word of a name finds it ("Aunt Eugenia" -> "eugenia")
        ws = [w for w in re.findall(r"[^\W\d_]{4,}", who.lower())]
        hits = {w: sum(w in t for t in low.values()) for w in ws}
        ws = [w for w in ws if hits[w]]
        return min(ws, key=hits.get) if ws else None
    def short(p, keys):  # the words around the first match, not the paragraph's start
        t = paras[p]
        if len(t) <= 240: return t
        i = min((low[p].find(k) for k in keys if low[p].find(k) >= 0), default=0)
        a = max(0, i - 100)
        return ("…" if a else "") + t[a:a + 240] + "…"
    def near(ref, keys, later, need=2):
        cand = [(len(keys & pst[p]), p) for p in paras if (p > ref if later else p < ref)]
        return [p for n, p in sorted(cand, key=lambda x: (-x[0], x[1])) if n >= need][:most]
    out = {"state": [], "secret": [], "recall": [], "knows": []}
    for f in sorted((work / "structure").glob("ch*.json")):
        s = json.loads(f.read_text(encoding="utf-8"))
        for k in ("states", "secrets", "recalls", "knowledge"):  # "c06p005-c06p007" -> its first paragraph
            for x in s.get(k, []):
                if isinstance(x, dict) and isinstance(x.get("para"), str): x["para"] = re.split(r"[-–, ]", x["para"])[0]
        for x in s.get("states", []):
            w = name_word(x.get("who", ""))
            if not w or x.get("para") not in paras: continue
            later = [p for p in paras if p > x["para"] and w in low[p]][:most]
            if later:
                out["state"].append(f"{x['para']} {x['who']}: {x['change']}\n" + "\n".join(f"  {p} {short(p, [w])}" for p in later))
        for x in s.get("secrets", []):
            if x.get("para") not in paras: continue
            keys = (stems(x["what"]) | pst[x["para"]]) & rare  # the paragraph's own words: any language
            later = near(x["para"], keys, True)
            if later:
                out["secret"].append(f"{x['para']} {x['what']} (seen by: {', '.join(x.get('seen_by', [])) or 'nobody'})\n" + "\n".join(f"  {p} {short(p, keys)}" for p in later))
        for x in s.get("recalls", []):
            if x.get("para") not in paras: continue
            keys = (stems(x.get("of", "") + " " + x.get("says", "")) | pst[x["para"]]) & rare
            earlier = near(x["para"], keys, False)
            if earlier:
                out["recall"].append(f"{x['para']} {x['who']} retells {x['of']}: {x['says']}\n" + "\n".join(f"  {p} {short(p, keys)}" for p in earlier))
    # a fact someone knows or acts on: where did the book put it before? (did they see it, or were told?)
    for f in sorted((work / "structure").glob("ch*.json")):
        for x in json.loads(f.read_text(encoding="utf-8")).get("knowledge", []):
            if x.get("act") not in ("knows", "acts on") or x.get("para") not in paras: continue
            keys = (stems(x.get("what", "")) | pst[x["para"]]) & rare
            earlier = near(x["para"], keys, False)
            if earlier:
                out["knows"].append(f"{x['para']} {x['who']} {x['act']}: {x['what']}\n" + "\n".join(f"  {p} {short(p, keys)}" for p in earlier))
    head = {"knows": "Someone knows a fact: the earlier passages about it (was that person there, or told?)", "state": "After a change (does a later passage ignore it?)", "secret": "A secret shows up again (does someone know it who was not there and was not told?)",
            "recall": "A retelling and the scene it retells (do they agree?)"}
    text = "".join(f"## {head[k]}\n\n" + "\n\n".join(v) + "\n\n" for k, v in out.items() if v)
    (work / "pairs.md").write_text(text, encoding="utf-8")
    print("pairs", {k: len(v) for k, v in out.items()}, "chars", len(text))

def ledgers(work, size=BATCH):
    """Who knows what, per person (code): the knowledge step reads these instead of the book."""
    res = json.loads((work / "resolution.json").read_text(encoding="utf-8"))
    who = {}
    for e in res["entities"]:
        if e.get("kind") == "person":
            for ch, n in e["members"]:
                who[(ch, n.lower())] = e["id"]
    names = {e["id"]: e["name"] for e in res["entities"]}
    rows = defaultdict(list)
    def pid(ch, name):
        return who.get((ch, (name or "").lower())) or next((v for (c, n), v in who.items() if c == ch and name and name.lower() in n), None)
    for ch in chapters(work):
        sc = ch["scene"]
        for e in ch.get("cast", []):
            i = pid(sc, e["name"])
            if i: rows[i].append(f"{sc} | present")
        for c in ch["claims"]:
            i = pid(sc, c.get("said_by"))
            if i and c.get("said_by") not in ("narrator", "narrador"):
                rows[i].append(f"{c['para']} | says: {c['text']} «{c.get('quote', '')}»")
        f = work / "structure" / f"ch{sc[1:]}.json"
        s = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
        for k in s.get("knowledge", []):
            i = pid(sc, k.get("who"))
            if i: rows[i].append(f"{k.get('para')} | {k.get('act')}: {k.get('what')}")
        for k in s.get("secrets", []):
            for n in k.get("seen_by", []):
                i = pid(sc, n)
                if i: rows[i].append(f"{k.get('para')} | sees (secret): {k.get('what')}")
    d = work / "ledgers"; d.mkdir(exist_ok=True)
    for old in d.glob("*.md"): old.unlink()
    sizes = {}
    for i, rs in rows.items():
        if sum(r.endswith("present") for r in rs) < 2 and len(rs) < 6: continue  # walk-on parts
        text = f"# {names[i]}\n\n" + "\n".join(rs) + "\n"
        (d / f"{i}.md").write_text(text, encoding="utf-8"); sizes[i] = len(text)
    batches, cur, n = [], [], 0
    for i in sorted(sizes, key=sizes.get, reverse=True):
        if cur and n + sizes[i] > size: batches.append(cur); cur, n = [], 0
        cur.append(i); n += sizes[i]
    if cur: batches.append(cur)
    (work / "ledger-batches.json").write_text(json.dumps(batches, indent=0), encoding="utf-8")
    print("ledgers", len(sizes), "batches", len(batches), "chars", sum(sizes.values()))

if __name__ == "__main__":
    {"cast": cast, "dossiers": dossiers, "pairs": pairs, "ledgers": ledgers}[sys.argv[2]](Path(sys.argv[1]))
