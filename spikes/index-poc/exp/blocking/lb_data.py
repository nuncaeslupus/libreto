# Paths: <home> = the experiment home (/home/claude in the runs). Run from this folder.
"""Shared loader: lean-events judge sections per book, seeds, and which seeds lean-events found."""
import json, re, sys, collections
sys.path.insert(0, "<home>/libreto/spikes/index-poc/exp")
import exp
BOOKS6 = ["ix27", "ix28", "ix3", "ix13", "ix15", "ix17"]
CFG = json.load(open("<home>/libreto/spikes/index-poc/exp/configs/lean-events.json"))
def found():
    f = {}
    for l in open("<home>/libreto/spikes/index-poc/exp/log.jsonl"):
        r = json.loads(l)
        if r["config"] == "lean-events":
            for b in r["results"]: f[b["book"]] = b["found"]
    return f
def sections(book):
    jobs, st = exp.walk(book, CFG)
    assert st, book
    secs = []  # (file, name, [rows])
    for f in sorted((exp.EXP / book / f"g-{st['g']}").glob("judge-*.md")):
        cur = None
        for line in f.read_text(encoding="utf-8").splitlines():
            if line.startswith("## "):
                cur = [f.name, line[3:], []]; secs.append(cur)
            elif exp.PARA_RE.match(line) and cur:
                cells = [c.strip() for c in line.split("|")]
                if len(cells) >= 6: cur[2].append(tuple(cells[:6]))
    return secs
def seeds(book):
    k = json.loads(exp.path(exp.BOOKS[book]["key"]).read_text())
    bad = set(exp.BOOKS[book].get("invalid_seeds", []))
    return [s for s in k if not s["trap"] and s["id"] not in bad]
