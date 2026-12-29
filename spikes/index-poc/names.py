"""Name sections: for every name, all the rows that mention it, for a judge call per file.

details.py groups rows by linked names, so a main character's group is very large and a
clash about a minor person or place inside it is easy to pass over. Here each name gets
its own short section (a row appears once per name it mentions), which keeps the two sides
of such a clash close together. Names with more than MAX_ROWS rows (main characters) are
left to the details.py pass.

    python3 names.py WORK  ->  WORK/names-N.md (~15k chars each)
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

from details import GAP, names

MAX_ROWS = 150
FILE_CHARS = 15000


def far_apart(rows):
    """Rows from 2+ chapters, or from one chapter at least GAP paragraphs apart."""
    ids = [re.match(r"c(\d+)p(\d+)", r["para"]) for r in rows]
    ids = [(m[1], int(m[2])) for m in ids if m]
    if len({c for c, _ in ids}) >= 2:
        return True
    nums = [n for _, n in ids]
    return bool(nums) and max(nums) - min(nums) >= GAP


def main(work):
    work = Path(work)
    rows = []
    for f in sorted(work.glob("facts*/*.json")):  # same inputs as details.py: one file per pass or per batch
        for r in json.loads(f.read_text(encoding="utf-8")).get("facts", []):
            rows.append({
                "para": r["para"],
                "subject": r.get("entity", r.get("subject", "")),
                "attribute": r.get("property", r.get("attribute", "")),
                "value": str(r.get("value", "")),
                "when": r.get("when", ""),
                "account": r.get("account", ""),
            })
    by = defaultdict(list)
    for r in rows:
        for n in set(names(f"{r['subject']} {r['attribute']} {r['value']}")):
            by[n].append(r)
    secs = []
    for n, rs in sorted(by.items()):
        if 2 <= len(rs) <= MAX_ROWS and far_apart(rs):
            lines = [" | ".join(r[k] for k in ("para", "subject", "attribute", "value", "when", "account"))
                     for r in sorted(rs, key=lambda r: r["para"])]
            secs.append(f"## {n}\n" + "\n".join(lines))
    files, cur = [], ""
    for s in secs:
        if cur and len(cur) + len(s) > FILE_CHARS:
            files.append(cur)
            cur = ""
        cur += s + "\n\n"
    if cur:
        files.append(cur)
    for old in work.glob("names-*.md"):
        old.unlink()
    for i, c in enumerate(files, 1):
        (work / f"names-{i}.md").write_text(c, encoding="utf-8")
    big = sum(len(rs) > MAX_ROWS for rs in by.values())
    print(f"{len(secs)} sections, {len(files)} files, {sum(map(len, files))} chars; {big} names left to details.py")


if __name__ == "__main__":
    main(sys.argv[1])
