"""Experiment runner for the Index contradiction pipeline (train / dev / test books).

Models are called by the session (subagents), not by this script. The script plans the
calls a config still needs, caches every stage by a hash of its inputs, and scores.

    python3 exp.py plan CONFIG BOOKS...     -> EXP/jobs.json: the calls still missing (next stage per book)
    python3 exp.py score CONFIG BOOKS...    -> per-seed table, appended to exp/log.jsonl
    python3 exp.py compare A B [BOOKS...]   -> paired comparison of two scored configs

BOOKS: book ids, or train / dev / test (from books.json). EXP defaults to <home>/exp.
Stages: extract (fact rows per chapter batch) -> group (code) -> judge (one file per call)
-> verify (candidates in batches). A config's `rep` gives an independent repeat.
"""
import hashlib
import json
import math
import os
import random
import re
import shutil
import sys
import tempfile
import unicodedata
from collections import Counter, defaultdict
from itertools import pairwise
from pathlib import Path

HERE = Path(__file__).resolve().parent
POC = HERE.parent
HOME = Path(os.environ.get("EXP_HOME", POC.parents[2]))  # holds the repo, the books (ixNN/book) and keys/
EXP = Path(os.environ.get("EXP", HOME / "exp"))
BOOKS = json.loads((HERE / "books.json").read_text())
LOG = HERE / "log.jsonl"
PARA_RE = re.compile(r"\bc\d\dp\d\d\d\b")
NEAR = 3  # paragraphs: a flag side this close to a key paragraph counts
VERIFY_BATCH = 40

sys.path.insert(0, str(POC))


def h(*parts):
    return hashlib.sha256("\x00".join(str(p) for p in parts).encode()).hexdigest()[:10]


def path(p):
    return Path(str(p).replace("<home>", str(HOME)))


def books(args):
    out = []
    for a in args:
        out += [b for b, v in BOOKS.items() if v["split"] == a] if a in ("train", "dev", "test") else [a]
    return out


def prompt_text(rel):
    return (POC / rel).read_text(encoding="utf-8")


def chapters(book):
    return sorted(path(BOOKS[book]["book"]).glob("ch*.txt"))


def batches(book, words):
    out, cur, n = [], [], 0
    for f in chapters(book):
        w = len(f.read_text(encoding="utf-8").split())
        if cur and n + w > words:
            out.append(cur)
            cur, n = [], 0
        cur.append(f)
        n += w
    return out + ([cur] if cur else [])


RULES = "Do not use any messaging tool. Never open {keys}. "


def job(model, desc, text):
    return {"model": model, "description": desc, "prompt": RULES.format(keys=HOME / "keys") + text}


# ---- stages -------------------------------------------------------------------------

def extract_stage(book, cfg):
    """One key per extraction pass; returns (keys, jobs)."""
    keys, jobs = [], []
    lang = BOOKS[book]["lang"]
    for p in cfg["extract"]:
        bs = batches(book, p.get("words_per_call", 8000))
        k = h("x", book, prompt_text(p["prompt"]), p["model"], p.get("rep", 0), [[f.name for f in b] for b in bs])
        keys.append(k)
        for i, b in enumerate(bs, 1):
            out = EXP / book / f"x-{k}-{i}.json"
            if not out.exists():
                files = ", ".join(str(f) for f in b)
                jobs.append(job(p["model"], f"extract {book} {i}",
                                f"Your instructions are in {POC / p['prompt']}. The book's language is {lang}. "
                                f"Apply them to {files} (read each whole). Write the JSON to {out} with python3 "
                                "and check it loads. Read no other files. Reply only \"ok\" and the row count."))
    return keys, jobs


def group_stage(book, cfg, xkeys):
    g = cfg.get("group", {"mode": "details"})
    k = h("g", xkeys, json.dumps(g, sort_keys=True), (POC / "details.py").read_text(), (POC / "names.py").read_text())
    out = EXP / book / f"g-{k}"
    if not out.exists():
        work = Path(tempfile.mkdtemp())
        for i, xk in enumerate(xkeys, 1):
            d = work / f"facts{i}"
            d.mkdir()
            rows = [r for f in sorted((EXP / book).glob(f"x-{xk}-*.json"))
                    for r in json.loads(f.read_text(encoding="utf-8")).get("facts", [])]
            (d / "all.json").write_text(json.dumps({"facts": rows}, ensure_ascii=False), encoding="utf-8")
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()):
            if g["mode"] in ("details", "details+names"):
                import details
                details.main(work)
            if g["mode"] in ("names", "details+names"):
                import names
                names.main(work)
        out.mkdir(parents=True)
        files = sorted(work.glob("details-multi-*.md")) + sorted(work.glob("names-*.md"))
        texts = [f.read_text(encoding="utf-8") for f in files]
        if g["mode"] == "cat":
            texts = pack(cat_blocks(book, work), g.get("file_chars", 15000))
        if g.get("split"):
            texts = pack(split_big(texts, g["split"]), g["split"])
        for i, text in enumerate(texts, 1):
            if g.get("order") == "property":
                text = order_by_property(text)
            (out / f"judge-{i}.md").write_text(text, encoding="utf-8")
        shutil.rmtree(work)
    return k


def entity_words(line):
    cells = line.split("|")
    ent = unicodedata.normalize("NFKD", cells[1].lower()) if len(cells) > 1 else ""
    return re.findall(r"\w{4,}", "".join(c for c in ent if not unicodedata.combining(c)))


def split_big(texts, limit):
    """Sections longer than limit are cut by entity: each row goes to its entity's most common word
    in the section, so rows about one person stay together. Smaller sections pass whole."""
    pieces = []
    for text in texts:
        for sec in re.split(r"\n(?=## )", text.strip()):
            if len(sec) <= limit:
                pieces.append(sec)
                continue
            title = sec.split("\n", 1)[0]
            rows = [ln for ln in sec.split("\n") if PARA_RE.match(ln)]
            cnt = Counter(w for ln in rows for w in set(entity_words(ln)))
            groups = defaultdict(list)
            for ln in rows:
                ws = entity_words(ln)
                groups[max(ws, key=lambda w: (cnt[w], w)) if ws else "_"].append(ln)
            for k, ls in sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0])):
                pieces.append(f"{title} / {k}\n" + "\n".join(ls))
    return pieces


def cat_blocks(book, work):
    """One small section per (entity word, property category): rows that say the same kind of thing
    about the same person, in book order. Categories come from prop-cat-step (EXP/props/<book>-N.json)."""
    cat = {}
    for f in sorted((EXP / "props").glob(f"{book}-[0-9]*.json")):
        if not f.name.endswith("-in.json"):
            cat.update({k.strip(): v for k, v in json.loads(f.read_text(encoding="utf-8")).items()})
    rows = [r for f in sorted(work.glob("facts*/all.json")) for r in json.loads(f.read_text(encoding="utf-8"))["facts"]
            if PARA_RE.match(r.get("para", ""))]
    blocks = defaultdict(set)
    for i, r in enumerate(rows):
        c = cat.get(r.get("property", "").strip(), "other")
        for w in set(entity_words("|" + r.get("entity", ""))):
            blocks[(w, c)].add(i)
    out, seen = [], []
    for (w, c), ix in sorted(blocks.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        paras = sorted({rows[i]["para"][:7] for i in ix})
        if len(paras) < 2 or not any(a[:3] != b[:3] or int(b[4:7]) - int(a[4:7]) >= 5 for a, b in pairwise(paras)):
            continue
        if any(ix <= s for s in seen):
            continue
        seen.append(ix)
        lines = sorted(" | ".join(str(rows[i].get(k, "")) for k in ("para", "entity", "property", "value", "when", "account"))
                        for i in ix)
        out.append(f"## {w} · {c}\n" + "\n".join(lines))
    return out


def pack(pieces, limit):
    """Pack pieces into files of at most limit characters (a bigger piece gets its own file)."""
    files, cur = [], ""
    for p in pieces:
        if cur and len(cur) + len(p) > limit:
            files.append(cur)
            cur = ""
        cur += p + "\n\n"
    if cur:
        files.append(cur)
    return files


def prop_key(line):
    """Sort key for a fact row: property word stem, then paragraph (clashes sit side by side)."""
    cells = [c.strip() for c in line.split("|")]
    prop = cells[2] if len(cells) > 2 else ""
    return (re.sub(r"[^\w]", "", prop.lower())[:5], line[:7])


def order_by_property(text):
    """Inside each ## section, put rows with the same property next to each other."""
    parts = re.split(r"\n(?=## )", text)
    out = []
    for sec in parts:
        lines = sec.split("\n")
        rows = [ln for ln in lines if PARA_RE.match(ln)]
        rest = [ln for ln in lines if not PARA_RE.match(ln)]
        head = [ln for ln in rest if ln.strip()]
        out.append("\n".join(head + sorted(rows, key=prop_key)) + "\n")
    return "\n".join(out)


def judge_stage(book, cfg, gkey):
    j = cfg["judge"]
    k = h("j", gkey, [prompt_text(p) for p in j["prompts"]], j["model"], j.get("rep", 0))
    jobs = []
    lang = BOOKS[book]["lang"]
    for f in sorted((EXP / book / f"g-{gkey}").glob("judge-*.md"), key=lambda f: int(f.stem.split("-")[1])):
        out = EXP / book / f"j-{k}-{f.stem.split('-')[1]}.json"
        if not out.exists():
            ins = " and ".join(str(POC / p) for p in j["prompts"])
            jobs.append(job(j["model"], f"judge {book} {f.stem}",
                            f"Read {ins}: they are your instructions. Apply them to {f} (part of the fact table "
                            f"of a novel in {lang}; it may be long: read it whole, in parts). Write the JSON to {out} "
                            "with python3 and check it loads. Read no other files. Reply only \"ok\" and the flag count."))
    return k, jobs


def flags_of(book, jkey):
    return [x for f in sorted((EXP / book).glob(f"j-{jkey}-*.json"))
            for x in json.loads(f.read_text(encoding="utf-8")).get("flags", [])]


def verify_stage(book, cfg, gkey, jkey):
    v = cfg["verify"]
    k = h("v", jkey, prompt_text(v["prompt"]), v["model"], v.get("rep", 0))
    seen, cands = set(), []
    for x in flags_of(book, jkey):
        pair = tuple(sorted((x["a"][:7], x["b"][:7])))
        if pair not in seen:
            seen.add(pair)
            cands.append({"id": f"C{len(cands) + 1:03d}", "a": pair[0], "b": pair[1], "what": x.get("what", "")})
    jobs = []
    for i in range(0, len(cands), VERIFY_BATCH):
        n = i // VERIFY_BATCH + 1
        cf, out = EXP / book / f"v-{k}-{n}-cand.json", EXP / book / f"v-{k}-{n}.json"
        if not cf.exists():
            cf.write_text(json.dumps(cands[i:i + VERIFY_BATCH], ensure_ascii=False, indent=1), encoding="utf-8")
        if not out.exists():
            jobs.append(job(v["model"], f"verify {book} {n}",
                            f"Your instructions are in {POC / v['prompt']}. The candidates are in {cf}; the book "
                            f"({BOOKS[book]['lang']}) is in {path(BOOKS[book]['book'])}/chNN.txt. Use grep -n on the "
                            "paragraph ids to find each paragraph and read a few around it; do not read whole chapters. "
                            f"Write the JSON to {out} with python3 and check it loads and has one verdict per "
                            "candidate. Read no other files. Reply only \"ok\" and the count of real verdicts."))
    return k, jobs, cands


def walk(book, cfg):
    """Plan one book: (jobs for the first unfinished stage, state dict)."""
    (EXP / book).mkdir(parents=True, exist_ok=True)
    xkeys, jobs = extract_stage(book, cfg)
    if jobs:
        return jobs, None
    gkey = group_stage(book, cfg, xkeys)
    jkey, jobs = judge_stage(book, cfg, gkey)
    if jobs:
        return jobs, None
    vkey, jobs, cands = verify_stage(book, cfg, gkey, jkey)
    if jobs:
        return jobs, None
    return [], {"x": xkeys, "g": gkey, "j": jkey, "v": vkey, "cands": cands}


# ---- scoring ------------------------------------------------------------------------

def near(x, p):
    return x[:3] == p[:3] and abs(int(x[4:7]) - int(p[4:7])) <= NEAR


def hits(pair, seed):
    a, b = pair
    return any((near(a, seed["para"]) and near(b, o)) or (near(b, seed["para"]) and near(a, o)) for o in seed["others"])


def score_book(book, state):
    key = json.loads(path(BOOKS[book]["key"]).read_text())
    invalid = set(BOOKS[book].get("invalid_seeds", []))
    verdicts = {}
    for f in sorted((EXP / book).glob(f"v-{state['v']}-*.json")):
        if not f.name.endswith("-cand.json"):
            d = json.loads(f.read_text(encoding="utf-8"))
            for v in d.get("verdicts", d if isinstance(d, list) else []):
                verdicts[v["id"]] = v.get("verdict")
    kept = [(c["a"], c["b"]) for c in state["cands"] if verdicts.get(c["id"]) == "real"]
    judged = [(c["a"], c["b"]) for c in state["cands"]]
    seeds = [s for s in key if not s["trap"] and s["id"] not in invalid]
    traps = [s for s in key if s["trap"]]
    found = {s["id"]: any(hits(p, s) for p in kept) for s in seeds}
    other = [p for p in kept if not any(hits(p, s) for s in key)]
    chars = sum(f.stat().st_size for f in (EXP / book / f"g-{state['g']}").glob("*.md"))
    return {"book": book, "found": found, "judge_found": sum(any(hits(p, s) for p in judged) for s in seeds),
            "traps": sum(any(hits(p, t) for p in kept) for t in traps), "other_real": len(other),
            "candidates": len(judged), "judge_chars": chars}


def cmd_plan(cfgfile, bs):
    cfg = json.loads(Path(cfgfile).read_text())
    alljobs = []
    for b in books(bs):
        jobs, _ = walk(b, cfg)
        alljobs += jobs
        print(b, f"{len(jobs)} calls to make" if jobs else "complete")
    (EXP / "jobs.json").write_text(json.dumps(alljobs, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(alljobs), "jobs ->", EXP / "jobs.json")


def cmd_score(cfgfile, bs):
    cfg = json.loads(Path(cfgfile).read_text())
    rows = []
    for b in books(bs):
        jobs, state = walk(b, cfg)
        if jobs:
            print(b, "incomplete:", len(jobs), "calls missing")
            continue
        r = score_book(b, state)
        rows.append(r)
        n = len(r["found"])
        print(f"{b:5} {BOOKS[b]['split']:5} found {sum(r['found'].values()):2}/{n} judge {r['judge_found']:2} "
              f"traps {r['traps']} other {r['other_real']:2} cands {r['candidates']:3} chars {r['judge_chars'] // 1000}k")
    tot = sum(sum(r["found"].values()) for r in rows)
    n = sum(len(r["found"]) for r in rows)
    print(f"TOTAL {tot}/{n} = {tot / max(n, 1):.1%}, traps {sum(r['traps'] for r in rows)}, "
          f"other {sum(r['other_real'] for r in rows)}")
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"config": cfg["name"], "cfg": cfg, "results": rows}, ensure_ascii=False) + "\n")


def last(name):
    out = {}
    for line in LOG.read_text(encoding="utf-8").splitlines():
        d = json.loads(line)
        if d["config"] == name:
            out.update({r["book"]: r for r in d["results"]})
    return out


def cmd_compare(a, b, bs):
    A, B = last(a), last(b)
    common = [x for x in (books(bs) if bs else A) if x in A and x in B]
    only_a = only_b = both = 0
    per_book = []
    for bk in common:
        fa, fb = A[bk]["found"], B[bk]["found"]
        oa = sum(fa[s] and not fb[s] for s in fa)
        ob = sum(fb[s] and not fa[s] for s in fa)
        only_a, only_b, both = only_a + oa, only_b + ob, both + sum(fa[s] and fb[s] for s in fa)
        per_book.append(sum(fb.values()) - sum(fa.values()))
        print(f"{bk:5} {a}: {sum(fa.values()):2}  {b}: {sum(fb.values()):2}  only {a}: {oa}  only {b}: {ob}")
    n = only_a + only_b
    p = sum(math.comb(n, k) for k in range(min(only_a, only_b) + 1)) * 2 / 2 ** n if n else 1.0
    rnd = random.Random(0)
    boots = sorted(sum(rnd.choice(per_book) for _ in per_book) for _ in range(2000)) if per_book else [0]
    print(f"both {both}, only {a} {only_a}, only {b} {only_b}; exact McNemar p = {min(p, 1.0):.3f}; "
          f"book-bootstrap 90% interval of the difference: [{boots[100]}, {boots[1900]}]")

# ---- funnel: where each seed is lost (code only, no model calls) -------------------



def side_ok(ids, seed):
    """Both sides of the seed present among these paragraph ids."""
    return any(near(i, seed["para"]) for i in ids) and any(near(i, o) for i in ids for o in seed["others"])


def cmd_funnel(cfgfile, bs):
    cfg = json.loads(Path(cfgfile).read_text())
    tot = {"seeds": 0, "extracted": 0, "grouped": 0, "judged": 0, "kept": 0, "chars": 0}
    for b in books(bs):
        xkeys, jobs = extract_stage(b, cfg)
        if jobs:
            print(b, "extraction incomplete")
            continue
        gkey = group_stage(b, cfg, xkeys)
        key = json.loads(path(BOOKS[b]["key"]).read_text())
        inv = set(BOOKS[b].get("invalid_seeds", []))
        seeds = [s for s in key if not s["trap"] and s["id"] not in inv]
        rows = {r.get("para", "")[:7] for xk in xkeys for f in (EXP / b).glob(f"x-{xk}-*.json")
                for r in json.loads(f.read_text(encoding="utf-8")).get("facts", [])}
        files = [set(PARA_RE.findall(f.read_text(encoding="utf-8"))) for f in (EXP / b / f"g-{gkey}").glob("*.md")]
        chars = sum(f.stat().st_size for f in (EXP / b / f"g-{gkey}").glob("*.md"))
        _, state = walk(b, cfg)
        line = {"seeds": len(seeds), "extracted": sum(side_ok(rows, s) for s in seeds),
                "grouped": sum(any(side_ok(ids, s) for ids in files) for s in seeds), "judged": "-", "kept": "-",
                "chars": chars}
        if state:
            r = score_book(b, state)
            line["judged"], line["kept"] = r["judge_found"], sum(r["found"].values())
        for k, v in line.items():
            if isinstance(v, int):
                tot[k] += v
        print(f"{b:5} seeds {line['seeds']:2} extracted {line['extracted']:2} grouped {line['grouped']:2} "
              f"judged {line['judged']:>2} kept {line['kept']:>2} files {len(files):3} chars {chars // 1000}k")
    print("TOTAL", " ".join(f"{k} {v}" for k, v in tot.items()))


if __name__ == "__main__":
    cmd, *rest = sys.argv[1:]
    if cmd == "compare":
        cmd_compare(rest[0], rest[1], rest[2:])
    else:
        {"plan": cmd_plan, "score": cmd_score, "funnel": cmd_funnel}[cmd](rest[0], rest[1:])
