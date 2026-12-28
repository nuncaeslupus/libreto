"""The Index commands of spec 11.1, over a built test index. Every call is logged with its size.

usage: python3 ix.py <workdir> reading [SECTION...] | search WORDS... | scene cNN | entry NAME | facts NAME [PROPERTY]
                               | paragraphs ID... | book
                               | who NAME | story [timeline|versions|modes|identities|threads|issues [KIND|IMPORTANCE...]|notes cNN...]
                               | batch "CMD ARGS" "CMD ARGS"...   (several questions in one call)
"""
import json, re, shlex, sys, time
from pathlib import Path

LIMIT = 4000  # characters per result, as the spec's "every result has a size limit"

def load(work):
    paras = {}
    for f in sorted((work / "book").glob("ch*.txt")):
        for m in re.finditer(r"^\[(c\d+p\d+)\] (.*)$", f.read_text(encoding="utf-8"), re.M):
            paras[m.group(1)] = m.group(2)
    cards = {json.loads(f.read_text(encoding="utf-8"))["scene"][:3]: json.loads(f.read_text(encoding="utf-8")) for f in sorted((work / "cards").glob("ch*.json"))}
    j = work / "joined.json"  # missing when only the meta-index was built
    return paras, cards, json.loads(j.read_text(encoding="utf-8")) if j.exists() else {"entities": {}}

from join import norm  # one normalization for join and lookup

def run(work, cmd, args):
    paras, cards, joined = load(work)
    if cmd == "book":
        return (work / "bookcard.md").read_text(encoding="utf-8")
    if cmd == "reading":  # interpretive notes (reading-step.md), by section
        parts = re.split(r"\n(?=#{1,3} )", (work / "reading.md").read_text(encoding="utf-8"))
        if not args:
            return "sections:\n" + "\n".join(f"{i} {p.splitlines()[0]}" for i, p in enumerate(parts))
        return "\n\n".join(parts[int(a)] for a in args if a.isdigit() and int(a) < len(parts))
    if cmd in ("who", "story"):  # answers written once by story-step.md, joined by code
        st = json.loads((work / "story.json").read_text(encoding="utf-8"))
        if (work / "final.json").exists():  # the writer's list: story issues plus flags added back
            st["issues"] = json.loads((work / "final.json").read_text(encoding="utf-8"))["issues"]
        if cmd == "story":
            part = args[0] if args else ""
            if part == "notes":
                return json.dumps([c for c in st["chapter_notes"] if not args[1:] or c["chapter"] in args[1:]], ensure_ascii=False, indent=0)
            if part == "issues" and args[1:]:  # by kind or importance, so no list is cut at the limit
                return json.dumps([i for i in st["issues"] if i.get("kind") in args[1:] or i.get("importance") in args[1:]], ensure_ascii=False, separators=(",", ":"))
            if part in st:
                return json.dumps(st[part], ensure_ascii=False, separators=(",", ":"))
            return "parts: " + " ".join(st)
        n = norm(" ".join(args))
        if not n:
            return "usage: who NAME"
        has = lambda t: f" {n} " in f" {norm(t)} "  # whole words: "ana" must not pick "susana"
        ids = [i for i in st["identities"] if any(has(m["name"]) for m in i["names"]) or has(i["entity"].replace("-", " "))]
        keys = {norm(m["name"]) for i in ids for m in i["names"]} | {n}
        def hit(x):  # whole words only: "sara" must not match "necesaria"
            t = f" {norm(json.dumps(x, ensure_ascii=False))} "
            return any(f" {k} " in t for k in keys if k)
        own = {i["entity"] for i in ids}
        out = {"portrait": [p for p in st["portraits"] if p["entity"] in own] or [p for p in st["portraits"] if hit(p)][:1], "identity": ids,
               "revealed_in": [r for r in st["reinterpretations"] if hit(r)],
               "issues": [i for i in st["issues"] if hit(i)]}
        return json.dumps(out, ensure_ascii=False, separators=(",", ":"))
    if cmd == "search":
        start = args[-1] if len(args) > 1 and re.fullmatch(r"c\d+(p\d+)?", args[-1]) else ""
        ws = [norm(a) for a in (args[:-1] if start else args)]  # "search <words> c11p015": from there on
        hits = [(p, t) for p, t in paras.items() if p > start and all(w in norm(t) for w in ws)]
        return f"{len(hits)} paragraphs\n" + "\n".join(f"[{p}] {t[:240]}" for p, t in hits[:12])
    if cmd == "scene":
        c = dict(cards[args[0][:3]]); c.pop("facts", None)
        return json.dumps(c, ensure_ascii=False)
    if cmd in ("entry", "facts"):
        n = norm(args[0]); key = next((k for k, v in joined["entities"].items() if n in v or n.split()[-1] in v), n)
        forms = set(joined["entities"].get(key, [n]))
        prop = args[1] if cmd == "facts" and len(args) > 1 else None
        out = []
        for c in cards.values():
            for f in c["facts"]:
                if norm(f["subject"]) in forms or norm(f["subject"]).split()[-1:] and norm(f["subject"]).split()[-1] in forms:
                    if prop is None or f["property"] == prop:
                        out.append(f"{f['para']} {f['property']}: {f['value']} — \"{f['quote']}\"")
        apps = [k for k, c in cards.items() if any(norm(e["name"]) in forms for e in c["entries"])]
        states = [f"{k}: {e['state']}" for k, c in cards.items() for e in c["entries"] if norm(e["name"]) in forms]
        head = f"entry {key}; forms {sorted(forms)}; appears in {apps}\n" + ("\n".join(states) + "\n" if cmd == "entry" else "")
        return head + "\n".join(out)
    if cmd == "paragraphs":
        more = f"\n[cut: only the first 6 of {len(args)} paragraphs]" if len(args) > 6 else ""
        return "\n\n".join(f"[{p}] {paras.get(p, '(no such paragraph)')}" for p in args[:6]) + more
    return "unknown command"

FAILED = []


def answer(work, cmd, args):
    try:
        res = run(work, cmd, args)
    except Exception as e:  # in a batch, one bad question must not lose the others
        FAILED.append(cmd)
        res = f"error: {type(e).__name__}: {e}"
    return res[:LIMIT] + ("\n[cut: result over the size limit]" if len(res) > LIMIT else "")


if __name__ == "__main__":
    work = Path(sys.argv[1])
    if sys.argv[2] == "batch":  # one call, one block per question, each under its own limit
        def words(q):
            try:
                lex = shlex.shlex(q, posix=True)
                lex.whitespace_split, lex.quotes, lex.commenters = True, '"', ""  # O'Brien and #blue stay
                return list(lex)
            except ValueError:  # an apostrophe in a name: O'Brien
                return q.split()
        parts = [p for p in (words(q) for q in sys.argv[3:]) if p]
        if not parts:
            sys.exit('usage: batch "CMD ARGS" "CMD ARGS"...')
        out = "\n\n".join(f"== {' '.join(p)}\n" + answer(work, p[0], p[1:]) for p in parts)
    else:
        out = answer(work, sys.argv[2], sys.argv[3:])
    print(out)
    with open(work / "ix-log.jsonl", "a", encoding="utf-8") as log:
        log.write(json.dumps({"t": time.time(), "cmd": sys.argv[2:], "chars": len(out)}) + "\n")
    sys.exit(1 if FAILED else 0)
