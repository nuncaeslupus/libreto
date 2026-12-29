"""Detail table: rows from detail-step (or fact-step, in WORK/facts*/) (things, holders, places, habits, relations, who saw)
sorted so that rows about the same thing or person sit together, for one judge call.

    python3 details.py WORK  ->  WORK/details.md (all groups, for one whole-table judge call)
                                 WORK/details-multi-N.md (groups with rows from 2+ chapters or far apart in one,
                                 ~15k chars each, for the group pass)
"""
import json
import re
import sys
from collections import Counter, defaultdict
from itertools import pairwise
from pathlib import Path


def words(s):
    return [w.lower().rstrip("s") for w in re.findall(r"\w{4,}", s)]


def names(s):
    """Capitalised words: the names a row mentions (any language with Latin script)."""
    return [w.lower() for w in re.findall(r"\b[^\W\d_]\w{2,}", s) if w[0].isupper() and (not w.isupper() or len(w) > 3)]


def group_rows(rows):
    """Group rows so both sides of a clash meet, whatever name each side uses.

    A row joins the group of every name it mentions in subject, property or value (a subject with no
    name, or only titles: the group of its first word). Names that appear together in one subject
    ("<Nick> (<Title> of <Surname>)") are the same group. A name seen beside many different
    names and seldom alone as a subject is a title and links nothing (a main character is
    often alone, so it links; its group can be large).
    """
    subj = [names(d["subject"]) for d in rows]
    partners = defaultdict(set)
    for ws in subj:
        for w in ws:
            partners[w].update(x for x in ws if x != w)
    alone = Counter(ws[0] for ws in subj if len(ws) == 1)
    # a title is seen beside many names and seldom alone; a main character is often alone
    hub = {w for w, p in partners.items() if len(p) > 8 and alone[w] < len(p)}
    known = set(partners)
    parent = {}

    def find(w):
        parent.setdefault(w, w)
        while parent[w] != w:
            parent[w] = parent[parent[w]]
            w = parent[w]
        return w

    for ws in subj:
        ws = [w for w in ws if w not in hub]
        for a, b in pairwise(ws):
            parent[find(a)] = find(b)
    groups = defaultdict(list)
    for d, ws in zip(rows, subj):
        first = words(d["subject"])
        keys = {find(w) for w in ws if w not in hub} or {"~" + (first[0] if first else "?")}
        keys |= {find(w) for w in names(d["attribute"] + " " + d["value"]) if w in known and w not in hub}
        for k in keys:
            groups[k].append(d)
    return groups


GAP = 5  # paragraphs


def main(work):
    work = Path(work)
    rows = [d for f in sorted(work.glob("details/*.json")) for d in json.loads(f.read_text())["details"]]
    # fact-step rows (one or more passes in facts*/): entity, property, value, when, account
    for f in sorted(work.glob("facts*/*.json")):
        for r in json.loads(f.read_text()).get("facts", []):
            value = f"{r.get('value', '')} | {r.get('when', 'scene')} | {r.get('account', 'story')}"
            rows.append({"para": r["para"], "kind": "fact", "subject": r.get("entity", ""),
                         "attribute": r.get("property", ""), "value": value})
    groups = group_rows(rows)
    out = []
    for name in sorted(groups):
        out.append(f"\n## {name}")
        for d in sorted(groups[name], key=lambda d: d["para"]):
            kind = "" if d["kind"] == "fact" else f" | {d['kind']}"
            out.append(f"{d['para']}{kind} | {d['subject']} | {d['attribute']} | {d['value']}")
    (work / "details.md").write_text("\n".join(out).strip() + "\n")
    groups = "\n".join(out).strip().split("\n## ")
    # a group goes to the judge when its rows come from 2+ chapters, or from 2+ paragraphs
    # of one chapter far enough apart that the writer may have forgotten the first
    def judged(g):
        paras = sorted(set(re.findall(r"^c\d+p\d+", g, re.MULTILINE)))
        if len({p[:3] for p in paras}) >= 2:
            return True
        nums = [int(p[4:]) for p in paras]
        return bool(nums) and nums[-1] - nums[0] >= GAP

    multi = [g.lstrip("# ") for g in groups if judged(g)]
    chunks, size = [[]], 0
    for g in multi:
        if size > 15000:
            chunks.append([])
            size = 0
        chunks[-1].append(g)
        size += len(g)
    for old in work.glob("details-multi-*.md"):
        old.unlink()
    for i, c in enumerate(chunks, 1):
        (work / f"details-multi-{i}.md").write_text("## " + "\n\n## ".join(c) + "\n")
    print(len(multi), "multi-chapter groups in", len(chunks), "files")
    print(len(rows), "rows,", sum(1 for x in out if x.startswith("\n##")), "groups,", sum(map(len, out)), "chars")


if __name__ == "__main__":
    main(sys.argv[1])
