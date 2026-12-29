"""Detail table: rows from detail-step (or fact-step, in WORK/facts*/) (things, holders, places, habits, relations, who saw)
sorted so that rows about the same thing or person sit together, for one judge call.

    python3 details.py WORK  ->  WORK/details.md (all groups, for one whole-table judge call)
                                 WORK/details-multi-N.md (groups with rows from 2+ chapters,
                                 ~15k chars each, for the group pass)
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path


def words(s):
    return [w.lower().rstrip("s") for w in re.findall(r"\w{4,}", s)]


def main(work):
    work = Path(work)
    rows = [d for f in sorted(work.glob("details/*.json")) for d in json.loads(f.read_text())["details"]]
    # fact-step rows (one or more passes in facts*/): entity, property, value, when, account
    for f in sorted(work.glob("facts*/*.json")):
        for r in json.loads(f.read_text()).get("facts", []):
            value = f"{r.get('value', '')} | {r.get('when', 'scene')} | {r.get('account', 'story')}"
            rows.append({"para": r["para"], "kind": "fact", "subject": r.get("entity", ""),
                         "attribute": r.get("property", ""), "value": value})
    people = Counter(w for d in rows if d["kind"] in ("habit", "place", "relation", "saw") for w in words(d["subject"])[:1])

    def key(d):
        ws = words(d["subject"]) or ["?"]
        if d["kind"] in ("thing", "holder"):
            things = [w for w in ws if people[w] < 3] or ws
            return ("thing", things[0], d["para"])
        return ("person", ws[0], d["kind"], d["para"])

    rows.sort(key=key)
    out, last = [], None
    for d in rows:
        k = key(d)[:2]
        if k != last:
            out.append(f"\n## {k[1]}")
            last = k
        kind = "" if d["kind"] == "fact" else f" | {d['kind']}"
        out.append(f"{d['para']}{kind} | {d['subject']} | {d['attribute']} | {d['value']}")
    (work / "details.md").write_text("\n".join(out).strip() + "\n")
    groups = "\n".join(out).strip().split("\n## ")
    multi = [g.lstrip("# ") for g in groups if len({r[:3] for r in re.findall(r"^c\d+p\d+", g, re.MULTILINE)}) >= 2]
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
