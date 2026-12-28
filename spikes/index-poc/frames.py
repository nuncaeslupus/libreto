"""Code comparison on event and speech frames.

usage: python3 frames.py WORK [max_chars]
Groups frames that involve the same two entities (doer and the person or thing it is done
to) in different chapters, so a judge can see one event told twice, or two accounts of
who did something. Writes WORK/frame-candidates.md and WORK/frame-batches.json.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

from slots import norm


def main(work, max_chars=30000):
    w = Path(work)
    res = json.loads((w / "resolution.json").read_text(encoding="utf-8"))["entities"]
    member = {(ch, n.lower()): e["id"] for e in res for ch, n in e["members"]}
    by_name = defaultdict(set)
    for e in res:
        for _, n in e["members"]:
            by_name[n.lower()].add(e["id"])

    def ent(ch, name):
        name = (name or "").strip().lower()
        if not name:
            return None
        ids = by_name.get(name, set())
        return member.get((ch, name)) or (next(iter(ids)) if len(ids) == 1 else "~" + norm(name))

    groups = defaultdict(list)
    for f in sorted((w / "frames").glob("ch*.json")):
        claims = json.loads((w / "claims" / f.name).read_text(encoding="utf-8"))["claims"]
        ch = "c" + f.stem[2:]
        for fr in json.loads(f.read_text(encoding="utf-8")).get("frames", []):
            i = fr.get("i")
            if not isinstance(i, int) or not 0 <= i < len(claims):
                continue
            who, to = ent(ch, fr.get("who")), ent(ch, fr.get("to") or fr.get("what"))
            if not who or not to or who == to:
                continue
            fields = {k: v for k, v in fr.items() if k not in ("i", "who", "to") and v}
            line = (claims[i]["para"], f"{fr.get('who')} → {fr.get('to') or fr.get('what')}",
                    "; ".join(f"{k}={v}" for k, v in fields.items()))
            groups[tuple(sorted((who, to)))].append(line)
    out, sizes = [], []
    for key, rows in sorted(groups.items()):
        rows = sorted(set(rows))
        if len({p[:3] for p, _, _ in rows}) < 2:
            continue
        text = f"## {key[0]} + {key[1]}\n" + "".join(f"- {p}: {a} | {b}\n" for p, a, b in rows)
        out.append(text)
        sizes.append(len(text))
    batches, cur, n = [], [], 0
    for i, size in enumerate(sizes):
        if cur and n + size > max_chars:
            batches.append(cur)
            cur, n = [], 0
        cur.append(i)
        n += size
    if cur:
        batches.append(cur)
    (w / "frame-candidates.md").write_text("\n".join(out), encoding="utf-8")
    (w / "frame-batches.json").write_text(json.dumps(batches), encoding="utf-8")
    print("pairs", len(groups), "candidates", len(out), "chars", sum(sizes), "batches", len(batches))


if __name__ == "__main__":
    main(sys.argv[1], *(int(a) for a in sys.argv[2:]))
