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
import itertools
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
        out += [b for b, v in BOOKS.items() if v["split"] == a] if a in ("train", "dev", "test", "spent") else [a]
    return out


def prompt_text(rel):
    return (POC / rel).read_text(encoding="utf-8")


def chapters(book):
    found = sorted(path(BOOKS[book]["book"]).glob("ch*.txt"))
    if not found:
        raise SystemExit(f"{book}: no chapter files in {path(BOOKS[book]['book'])}")
    return found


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

FIELDS = ("para", "entity", "property", "value", "when", "account")


def tsv_to_json(src, out):
    """Rows written as TAB-separated lines (about half the output tokens of JSON) -> the JSON every stage reads.
    An empty para or entity repeats the previous row's; an empty when is `scene`, an empty account `story`;
    missing trailing fields count as empty."""
    rows, prev = [], {}
    for line in src.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.split("\t")]
        if not 4 <= len(cells) <= len(FIELDS):
            continue
        r = dict(zip(FIELDS, cells + [""] * (len(FIELDS) - len(cells))))
        for f in ("para", "entity"):
            r[f] = r[f] or prev.get(f, "")
        r["when"] = r["when"] or "scene"
        r["account"] = r["account"] or "story"
        if r["para"] and r["entity"] and r["value"]:
            rows.append(r)
            prev = r
    out.write_text(json.dumps({"facts": rows}, ensure_ascii=False), encoding="utf-8")


def extract_stage(book, cfg):
    """One key per extraction pass; returns (keys, jobs)."""
    keys, jobs = [], []
    lang = BOOKS[book]["lang"]
    for p in cfg["extract"]:
        bs = batches(book, p.get("words_per_call", 8000))
        k = h("x", book, prompt_text(p["prompt"]), p["model"], p.get("rep", 0), [[f.name for f in b] for b in bs])
        keys.append(k)
        tsv = p.get("format") == "tsv"
        for i, b in enumerate(bs, 1):
            out = EXP / book / f"x-{k}-{i}.json"
            if tsv and not out.exists() and out.with_suffix(".tsv").exists():
                tsv_to_json(out.with_suffix(".tsv"), out)
            if not out.exists():
                files = ", ".join(str(f) for f in b)
                write = (f"Write the lines to {out.with_suffix('.tsv')}." if tsv else
                         f"Write the JSON to {out} with python3 and check it loads.")
                jobs.append(job(p["model"], f"extract {book} {i}",
                                f"Your instructions are in {POC / p['prompt']}. The book's language is {lang}. "
                                f"Apply them to {files} (read each whole). {write} "
                                "Read no other files. Reply only \"ok\" and the row count."))
        if p.get("fill") and not jobs:
            keys_f, jobs_f = fill_stage(book, p, k, lang)
            keys += keys_f
            jobs += jobs_f
    return keys, jobs


def fill_stage(book, p, k, lang):
    """Coverage fill: paragraphs of >= fill_min words that got no row are sent again, alone, in one more pass."""
    have = {r["para"][:7] for f in (EXP / book).glob(f"x-{k}-*.json")
            for r in json.loads(f.read_text(encoding="utf-8")).get("facts", []) if PARA_RE.match(r.get("para", ""))}
    pm = para_map(book)
    gap = [q for q, t in pm.items() if q not in have and len(t.split()) >= p.get("fill_min", 25)]
    model = p.get("fill_model", p["model"])
    fw = p.get("fill_words", 6000)
    kf = h("xf", k, gap, *([] if model == p["model"] else [model]), *([] if fw == 6000 else [fw]))
    parts, cur, n = [], [], 0
    for q in sorted(gap):
        w = len(pm[q].split())
        if cur and n + w > p.get("fill_words", 6000):
            parts.append(cur)
            cur, n = [], 0
        cur.append(q)
        n += w
    parts += [cur] if cur else []
    jobs = []
    for i, part in enumerate(parts, 1):
        src, out = EXP / book / f"fill-{kf}-{i}.txt", EXP / book / f"x-{kf}-{i}.json"
        src.write_text("\n\n".join(f"[{q}] {pm[q]}" for q in part), encoding="utf-8")
        if not out.exists():
            jobs.append(job(model, f"fill {book} {i}",
                            f"Your instructions are in {POC / p['prompt']}. The book's language is {lang}. Apply them to "
                            f"{src} (separate paragraphs of the book, each with its id; read it whole; every paragraph "
                            f"should give rows). Write the JSON to {out} with python3 and check it loads. Read no other "
                            "files. Reply only \"ok\" and the row count."))
    return [kf], jobs


def group_stage(book, cfg, xkeys):
    g = cfg.get("group", {"mode": "details"})
    pdir = EXP / g.get("cat_dir", "props")
    props = [f.read_text(encoding="utf-8") for f in sorted(pdir.glob(f"{book}-[0-9]*.json"))] \
        if g["mode"] in ("cat", "slots") or g.get("order") == "cat" else []
    if g["mode"] == "slots":
        props.append((EXP / g.get("er_dir", "er") / f"{book}.json").read_text(encoding="utf-8"))
    k = h("g", xkeys, json.dumps(g, sort_keys=True), (POC / "details.py").read_text(), (POC / "names.py").read_text(), *props)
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
        tmp = out.with_name(out.name + ".tmp")
        shutil.rmtree(tmp, ignore_errors=True)
        tmp.mkdir(parents=True)
        files = sorted(work.glob("details-multi-*.md")) + sorted(work.glob("names-*.md"))
        texts = [f.read_text(encoding="utf-8") for f in files]
        if g["mode"] == "cat":
            texts = pack(cat_blocks(book, work, pdir), g.get("file_chars", 15000))
        if g["mode"] == "slots":
            texts = pack(slot_blocks(book, work, pdir, EXP / g.get("er_dir", "er")), g.get("file_chars", 20000))
        if g.get("split"):
            texts = pack(split_big(texts, g["split"]), g["split"])
        if g.get("pair_chunks"):
            texts = pair_chunks(texts, g["pair_chunks"], g.get("pair_min", 60000))
        for i, text in enumerate(texts, 1):
            if g.get("order") == "property":
                text = order_by_property(text)
            if g.get("order") == "cat":
                text = order_by_cat(text, cat_map(pdir, book))
            (tmp / f"judge-{i}.md").write_text(text, encoding="utf-8")
        tmp.rename(out)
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


def pair_chunks(texts, k, min_chars):
    """A file over min_chars is cut into k runs of rows (book order, section headers kept) and judged as every pair
    of runs: any two rows of the file meet in at least one call, each call reads 2/k of the file."""
    out = []
    for text in texts:
        if len(text) <= min_chars:
            out.append(text)
            continue
        rows, head = [], ""
        for line in text.split("\n"):
            if line.startswith("## "):
                head = line
            elif PARA_RE.match(line):
                rows.append((head, line))
        n = -(-len(rows) // k)
        runs = [rows[i:i + n] for i in range(0, len(rows), n)]
        for i, j in itertools.combinations(range(len(runs)), 2):
            sec = {}
            for hd, line in runs[i] + runs[j]:
                sec.setdefault(hd, []).append(line)
            out.append("\n\n".join(hd + "\n" + "\n".join(sorted(ls)) for hd, ls in sec.items()) + "\n")
    return out


def cat_blocks(book, work, pdir):
    """One small section per (entity word, property category): rows that say the same kind of thing
    about the same person, in book order. Categories come from prop-cat-step (<pdir>/<book>-N.json)."""
    cat = cat_map(pdir, book)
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
        first, last_ = paras[0], paras[-1]
        if len(paras) < 2 or (first[:3] == last_[:3] and int(last_[4:7]) - int(first[4:7]) < 5):
            continue
        if any(ix <= s for s in seen):
            continue
        seen.append(ix)
        lines = sorted(" | ".join(str(rows[i].get(k, "")) for k in ("para", "entity", "property", "value", "when", "account"))
                        for i in ix)
        out.append(f"## {w} · {c}\n" + "\n".join(lines))
    return out


def slot_blocks(book, work, pdir, erdir):
    """One section per slot (person id from entity-resolve-step, property category from prop-cat-step):
    every row that says the same kind of thing about the same person, in book order. Slots whose rows all
    sit in one chapter are left out (a clash inside one scene is rare and costly to look for)."""
    cat, ids = cat_map(pdir, book), json.loads((erdir / f"{book}.json").read_text(encoding="utf-8"))
    rows = sorted({tuple(str(r.get(k, "")).strip() for k in FIELDS)
                   for f in sorted(work.glob("facts*/all.json")) for r in json.loads(f.read_text(encoding="utf-8"))["facts"]
                   if PARA_RE.match(r.get("para", ""))})
    slots = defaultdict(list)
    for r in rows:
        slots[(ids.get(r[1], r[1]), cat.get(r[2], "other"))].append(" | ".join(r))
    return [f"## {who} · {c}\n" + "\n".join(ls) for (who, c), ls in sorted(slots.items())
            if len({ln[:3] for ln in ls}) >= 2]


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


def cat_map(pdir, book):
    cat = {}
    for f in sorted(pdir.glob(f"{book}-[0-9]*.json")):
        if not f.name.endswith("-in.json"):
            cat.update({k.strip(): v for k, v in json.loads(f.read_text(encoding="utf-8")).items()})
    if not cat:
        raise SystemExit(f"{book}: no category maps in {pdir}; run prop-cat-step first")
    return cat


def order_by_cat(text, cat):
    """Inside each ## section, rows sorted by property category, then entity, then paragraph: rows that say
    the same kind of thing about the same person sit side by side, whatever words the property used."""
    def key(line):
        cells = [c.strip() for c in line.split("|")]
        prop = cells[2] if len(cells) > 2 else ""
        return (cat.get(prop, "other"), " ".join(entity_words(line)), line[:7])
    out = []
    for sec in re.split(r"\n(?=## )", text):
        lines = sec.split("\n")
        rows = [ln for ln in lines if PARA_RE.match(ln)]
        head = [ln for ln in lines if not PARA_RE.match(ln) and ln.strip()]
        out.append("\n".join(head + sorted(rows, key=key)) + "\n")
    return "\n".join(out)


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
    passes = j.get("passes", 1)
    k = h("j", gkey, [prompt_text(p) for p in j["prompts"]], j["model"], j.get("rep", 0), *([passes] if passes > 1 else []))
    jobs = []
    lang = BOOKS[book]["lang"]
    files = sorted((EXP / book / f"g-{gkey}").glob("judge-*.md"), key=lambda f: int(f.stem.split("-")[1]))
    for r, f in ((r, f) for r in range(passes) for f in files):
        out = EXP / book / f"j-{k}-{f.stem.split('-')[1]}{f'r{r}' if r else ''}.json"
        if not out.exists():
            ins = " and ".join(str(POC / p) for p in j["prompts"])
            jobs.append(job(j["model"], f"judge {book} {f.stem}" + (f" pass {r + 1}" if r else ""),
                            f"Read {ins}: they are your instructions. Apply them to {f} (part of the fact table "
                            f"of a novel in {lang}; it may be long: read it whole, in parts). Write the JSON to {out} "
                            "with python3 and check it loads. Read no other files. Reply only \"ok\" and the flag count."))
    return k, jobs


def load_obj(f):
    """A JSON object from f, or None when missing, broken or not an object (the job is then planned again)."""
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return d if isinstance(d, dict) else None


def group_rows(book, gkey):
    """Every distinct fact row of the judge files, as 6-cell tuples, sorted (book order)."""
    rows = set()
    for f in (EXP / book / f"g-{gkey}").glob("judge-*.md"):
        for line in f.read_text(encoding="utf-8").splitlines():
            cells = [c.strip() for c in line.split("|")]
            if PARA_RE.match(line) and len(cells) >= 6:
                rows.add(tuple(cells[:6]))
    return sorted(rows)


def events_stage(book, cfg, gkey):
    """Happenings told twice: a cheap model writes one English gist per happening row (same words whatever
    the language or teller), then one call reads every gist of the book and flags versions that clash."""
    e = cfg.get("events")
    if not e:
        return None, [], []
    n = e.get("rows_per_call", 500)
    k = h("e", gkey, prompt_text(e["gist_prompt"]), e["gist_model"], n, prompt_text(e["judge_prompt"]), e["judge_model"])
    rows = group_rows(book, gkey)
    jobs, gists = [], {}
    for c, i in enumerate(range(0, len(rows), n), 1):
        fin, out = EXP / book / f"e-{k}-{c}-in.json", EXP / book / f"e-{k}-{c}.json"
        if not fin.exists():
            fin.write_text(json.dumps([[j, *rows[j]] for j in range(i, min(i + n, len(rows)))], ensure_ascii=False),
                           encoding="utf-8")
        d = load_obj(out)
        if d is not None and all(str(a).isdigit() and isinstance(b, str) for a, b in d.items()):
            gists.update({int(a): b for a, b in d.items()})
        else:
            jobs.append(job(e["gist_model"], f"gist {book} {c}",
                            f"Read {POC / e['gist_prompt']}: it is your instruction. Apply it to the JSON list in {fin} "
                            f"(fact rows of a novel in {BOOKS[book]['lang']}). Output path: {out}. Read no other files. "
                            "Reply in one line."))
    if jobs:
        return k, jobs, []
    ev, out = EXP / book / f"e-{k}-events.txt", EXP / book / f"e-{k}-flags.json"
    if not ev.exists():
        ev.write_text("".join(f"{rows[i][0][:7]} | {g} | {rows[i][4] or 'scene'} | {rows[i][5] or 'story'}\n"
                              for i, g in sorted(gists.items()) if 0 <= i < len(rows)), encoding="utf-8")
    d = load_obj(out)
    if d is not None and isinstance(d.get("flags"), list):
        return k, [], [x for x in d["flags"] if isinstance(x, dict) and "a" in x and "b" in x]
    return k, [job(e["judge_model"], f"event judge {book}",
                       f"Read {POC / e['judge_prompt']}: it is your instruction. Apply it to the lines in {ev} (read the "
                       f"whole file, in parts if needed). Output path: {out}. Write it with python3 and check it loads. "
                       "Read no other files. Reply only \"ok\" and the flag count.")], []


def flags_of(book, jkey):
    return [x for f in sorted((EXP / book).glob(f"j-{jkey}-*.json"))
            for x in json.loads(f.read_text(encoding="utf-8")).get("flags", [])]


def complete(out, batch):
    """A verifier file counts only when it parses and has a verdict for every candidate of its batch."""
    try:
        d = json.loads(out.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    got = {v.get("id") for v in d.get("verdicts", d if isinstance(d, list) else [])}
    return all(c["id"] in got for c in batch)


def verify_stage(book, cfg, gkey, jkey, ekey=None, eflags=()):
    v = cfg["verify"]
    k = h("v", jkey, prompt_text(v["prompt"]), v["model"], v.get("rep", 0), *([ekey, "what-merge"] if ekey else []))
    seen, cands = {}, []
    for x in flags_of(book, jkey) + list(eflags):
        pair = tuple(sorted((x["a"][:7], x["b"][:7])))
        if pair in seen:
            c = seen[pair]
            if ekey and x.get("what") and x["what"] not in c["what"]:
                c["what"] += f" | also: {x['what']}"
        else:
            seen[pair] = {"id": f"C{len(cands) + 1:03d}", "a": pair[0], "b": pair[1], "what": x.get("what", "")}
            cands.append(seen[pair])
    jobs = []
    for i in range(0, len(cands), VERIFY_BATCH):
        n = i // VERIFY_BATCH + 1
        cf, out = EXP / book / f"v-{k}-{n}-cand.json", EXP / book / f"v-{k}-{n}.json"
        if not cf.exists():
            cf.write_text(json.dumps(cands[i:i + VERIFY_BATCH], ensure_ascii=False, indent=1), encoding="utf-8")
        if not complete(out, cands[i:i + VERIFY_BATCH]):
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
    ekey, ejobs, eflags = events_stage(book, cfg, gkey)
    if jobs or ejobs:
        return jobs + ejobs, None
    vkey, jobs, cands = verify_stage(book, cfg, gkey, jkey, ekey, eflags)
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
    chars = sum(len(f.read_text(encoding="utf-8")) for f in (EXP / book / f"g-{state['g']}").glob("*.md"))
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
    a, b = Path(a).stem, Path(b).stem
    A, B = last(a), last(b)
    common = [x for x in (books(bs) if bs else A) if x in A and x in B]
    only_a = only_b = both = 0
    per_book = []
    for bk in common:
        shared = A[bk]["found"].keys() & B[bk]["found"].keys()
        fa = {s: A[bk]["found"][s] for s in shared}
        fb = {s: B[bk]["found"][s] for s in shared}
        oa = sum(fa[s] and not fb[s] for s in fa)
        ob = sum(fb[s] and not fa[s] for s in fa)
        only_a, only_b, both = only_a + oa, only_b + ob, both + sum(fa[s] and fb[s] for s in fa)
        per_book.append(sum(fb.values()) - sum(fa.values()))
        print(f"{bk:5} {a}: {sum(fa.values()):2}  {b}: {sum(fb.values()):2}  only {a}: {oa}  only {b}: {ob}")
    n = only_a + only_b
    p = sum(math.comb(n, k) for k in range(min(only_a, only_b) + 1)) * 2 / 2 ** n if n else 1.0
    rnd = random.Random(0)
    boots = sorted(sum(rnd.choice(per_book) for _ in per_book) for _ in range(2000)) if per_book else [0] * 2000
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
        chars = sum(len(f.read_text(encoding="utf-8")) for f in (EXP / b / f"g-{gkey}").glob("*.md"))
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


# ---- oracle: can the judge see each seed when shown only its rows? (extraction ceiling) ----


def para_map(book):
    out = {}
    for f in chapters(book):
        for m in re.finditer(r"^\[(c\d\dp\d\d\d)\] (.*)$", f.read_text(encoding="utf-8"), re.MULTILINE):
            out[m[1]] = m[2]
    return out


def cmd_oracle(cfgfile, bs):
    """Judge only the rows at +-1 paragraph of each seed's sides, mixed with as many decoy groups
    (random paragraph pairs). Seeds found = what the rows can show at best; decoy flags = noise.
    First run writes jobs; run again after the jobs to score."""
    cfg = json.loads(Path(cfgfile).read_text())
    jobs, tot, n = [], 0, 0
    for b in books(bs):
        xkeys, xjobs = extract_stage(b, cfg)
        if xjobs:
            print(b, "extraction incomplete")
            continue
        rows = [r for xk in xkeys for f in sorted((EXP / b).glob(f"x-{xk}-*.json"))
                for r in json.loads(f.read_text(encoding="utf-8")).get("facts", []) if PARA_RE.match(r.get("para", ""))]
        key = [s for s in json.loads(path(BOOKS[b]["key"]).read_text())
               if not s["trap"] and s["id"] not in BOOKS[b].get("invalid_seeds", [])]
        text_mode = cfg.get("oracle") == "text"
        jp = cfg["judge"]["prompts"]
        per = cfg.get("oracle_per_file", 0)
        jm = [] if (cfg["judge"]["model"], cfg["judge"].get("rep", 0)) == ("sonnet", 0) else [cfg["judge"]["model"], cfg["judge"].get("rep", 0)]
        out = EXP / b / f"o-{h('o', 'text2' if text_mode else xkeys, per or '', *[prompt_text(p) for p in jp], *jm)}"
        done = sorted(out.glob("j-*.json"))
        nfiles = len(list(out.glob("judge-*.md")))
        if nfiles and len(done) == nfiles:
            fl = [(x["a"][:7], x["b"][:7]) for r in done for x in json.loads(r.read_text(encoding="utf-8")).get("flags", [])]
            f = sum(any(hits(p, s) for p in fl) for s in key)
            off = sum(not any(hits(p, s) for s in key) for p in fl)
            print(f"{b:5} oracle {f}/{len(key)}  decoy flags {off}  files {nfiles}")
            tot, n = tot + f, n + len(key)
            continue
        rnd = random.Random(7)
        near1 = lambda x, p: x[:3] == p[:3] and abs(int(x[4:7]) - int(p[4:7])) <= 1
        if not text_mode:
            groups = [[r for r in rows if any(near1(r["para"], a) for a in [s["para"], *s["others"]])] for s in key]
            paras = sorted({r["para"][:7] for r in rows})
            for _ in key:
                a, c = rnd.sample(paras, 2)
                groups.append([r for r in rows if near1(r["para"], a) or near1(r["para"], c)])
            rnd.shuffle(groups)
        cols = ("para", "entity", "property", "value", "when", "account")
        out.mkdir(parents=True, exist_ok=True)
        if text_mode:
            pm = para_map(b)
            # text groups come from the paragraph ids themselves, so paragraphs without rows are shown too
            pick = [[s["para"], *s["others"]] for s in key]
            for _ in key:
                pick.append(rnd.sample(sorted(pm), 2))
            rnd.shuffle(pick)
            win = lambda a: [f"{a[:4]}{n:03d}" for n in range(int(a[4:7]) - 1, int(a[4:7]) + 2)]
            body = [f"## group {i}\n" + "\n".join(f"[{p}] {pm[p]}" for p in sorted({w for a in g for w in win(a)}) if p in pm)
                    for i, g in enumerate(pick, 1)]
        else:
            body = [f"## group {i}\n" + "\n".join(" | ".join(str(r.get(k, "")) for k in cols) for r in sorted(g, key=lambda r: r["para"]))
                    for i, g in enumerate(groups, 1)]
        per = per or len(body)
        ins = " and ".join(str(POC / p) for p in cfg["judge"]["prompts"])
        for k in range(0, len(body), per):
            i = k // per + 1
            src, res = out / f"judge-{i}.md", out / f"j-{i}.json"
            src.write_text("\n\n".join(body[k:k + per]), encoding="utf-8")
            if not res.exists():
                jobs.append(job(cfg["judge"]["model"], f"oracle {b} {i}",
                                f"Read {ins}: they are your instructions. Apply them to {src} ({'passages' if text_mode else 'fact rows'} "
                                f"of a novel in {BOOKS[b]['lang']}; read it whole). Write the JSON to {res} with python3 and "
                                "check it loads. Read no other files. Reply only \"ok\" and the flag count."))
    if jobs:
        (EXP / "jobs.json").write_text(json.dumps(jobs, ensure_ascii=False, indent=1), encoding="utf-8")
        print(len(jobs), "jobs ->", EXP / "jobs.json")
    if n:
        print(f"TOTAL oracle {tot}/{n}")


# ---- features: code-measured book traits (no model calls), to relate to per-book scores --------


LANG_CODES = {"Spanish": "es", "Portuguese": "pt", "Italian": "it", "French": "fr", "German": "de",
              "Dutch": "nl", "English": "en", "Catalan": "ca"}


def book_features(book):
    sys.path.insert(0, str(POC))
    import typo
    pm = para_map(book)
    text = "\n".join(pm.values())
    # the declared language wins (in the product the writer states it); detection is the fallback
    lang = LANG_CODES.get(BOOKS[book].get("lang", ""), typo.detect(text))
    words = [len(t.split()) for t in pm.values()]
    sents = [s for t in pm.values() for s in typo.sentences(t, lang)]
    caps = Counter(m for t in pm.values() for m in re.findall(r"(?<=[^.!?¿¡«\"“—–-] )[A-ZÀ-Ý][\w'’-]+", t))
    total = sum(words) or 1
    return {"lang": lang, "guess": typo.detect(text), "kwords": round(total / 1000), "chapters": len(chapters(book)), "paras": len(pm),
            "w/para": round(total / max(1, len(pm))), "w/sent": round(total / max(1, len(sents)), 1),
            "dialogue%": round(100 * sum(typo.is_dialogue(t, lang) for t in pm.values()) / max(1, len(pm))),
            "names": "-" if typo.LANGS.get(lang, {}).get("caps_nouns") else sum(c >= 5 for c in caps.values()),
            "digits/kw": round(1000 * len(re.findall(r"\d+", text)) / total, 1)}


def cmd_features(cfgfile, bs):
    scored = last(Path(cfgfile).stem) if cfgfile != "-" else {}
    rows = []
    for b in books(bs or ["train", "dev", "test"]):
        f = {"book": b, "split": BOOKS[b]["split"], **book_features(b)}
        r = scored.get(b)
        f["found"] = f"{sum(r['found'].values())}/{len(r['found'])}" if r else ""
        rows.append(f)
    cols = list(rows[0])
    print(" ".join(f"{c:>9}" for c in cols))
    for f in rows:
        print(" ".join(f"{f[c]!s:>9}" for c in cols))


if __name__ == "__main__":
    cmd, *rest = sys.argv[1:]
    if cmd == "compare":
        cmd_compare(rest[0], rest[1], rest[2:])
    else:
        {"plan": cmd_plan, "score": cmd_score, "funnel": cmd_funnel, "oracle": cmd_oracle, "features": cmd_features}[cmd](rest[0], rest[1:])
