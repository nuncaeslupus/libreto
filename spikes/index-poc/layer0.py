"""Layer 0 (plain code, no AI): name candidates, mentions, counts; scored against a gold list.

usage: python3 layer0.py <workdir> <gold.json>
"""
import json, re, sys
from collections import Counter
from pathlib import Path

HONOR = {"mr", "mrs", "dr", "sir", "miss", "master", "lady", "lord"}
STOP = set("""the a an and but or if it its he she his her i we you they my our your this that
these those there then when what who how o oh yes no well come now so not o' god good one
in on at of for to by with from as all some such sir""".split())
CAP = re.compile(r"\b(?:(?:Mr|Mrs|Dr|Sir|Miss|Master)\.?\s)?[A-Z][a-z]+(?:\s(?:[A-Z][a-z]+))*")

def norm(s):
    w = [x for x in re.findall(r"\w+", s.lower()) if x not in HONOR and x not in {"the", "of"}]
    return " ".join(w)

def paragraphs(work):
    for f in sorted((Path(work) / "book").glob("ch*.txt")):
        for m in re.finditer(r"^\[(c\d+p\d+)\] (.*)$", f.read_text(encoding="utf-8"), re.M):
            yield m.group(1), m.group(2)

def candidates(work):
    cnt, first_only = Counter(), Counter()
    for pid, text in paragraphs(work):
        for s in re.split(r'(?<=[.!?"])\s+|--', text):
            for i, m in enumerate(CAP.finditer(s)):
                form = m.group(0)
                if norm(form) in STOP or not norm(form):
                    continue
                cnt[form] += 1
                if m.start() <= 1:
                    first_only[form] += 1
    # keep forms seen at least twice, and not only at sentence starts (unless titled)
    keep = {f: n for f, n in cnt.items() if n >= 2 and (first_only[f] < n or re.match(r"(Mr|Mrs|Dr|Sir)\.? ", f))}
    return keep

def main(work, gold):
    cand = candidates(work)
    gold = json.loads(Path(gold).read_text(encoding="utf-8"))["entities"]
    gforms = {e["name"]: {norm(a) for a in e["aliases"] + [e["name"]] if a[0].isupper()} for e in gold}
    cnorm = {norm(c) for c in cand}
    found = [n for n, fs in gforms.items() if fs & cnorm]
    hit_forms = {c for c in cnorm if any(c in fs for fs in gforms.values())}
    res = {"candidates": len(cnorm), "gold": len(gold), "gold_found": len(found),
           "recall": round(len(found) / len(gold), 3),
           "candidate_precision": round(len(hit_forms) / len(cnorm), 3),
           "missed": sorted(set(gforms) - set(found)),
           "not_in_gold": sorted(cnorm - hit_forms)}
    (Path(work) / "layer0.json").write_text(json.dumps({"candidates": cand, "score": res}, indent=1), encoding="utf-8")
    print(json.dumps(res))

main(*sys.argv[1:])
