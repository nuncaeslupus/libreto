"""Score flagged contradictions against the planted ones.

usage: python3 score_contra.py <workdir> <flags.json>...   (each a list with "paras")
A flag finds a planted contradiction when it cites the planted paragraph. Traps (ids T..)
flagged count as false alarms; flags citing no planted paragraph are listed for checking.
"""
import json, sys
from pathlib import Path

work = Path(sys.argv[1])
seeds = {s["para"]: s["id"] for s in json.loads((work / "seeds.json").read_text(encoding="utf-8"))}
flags = [f for p in sys.argv[2:] for f in json.loads(Path(p).read_text(encoding="utf-8"))]
found, other = set(), []
for f in flags:
    hit = {seeds[p] for p in f.get("paras", []) if p in seeds}
    found |= hit
    if not hit:
        other.append(f)
S = sorted(i for i in found if i.startswith("S")); T = sorted(i for i in found if i.startswith("T"))
total = sum(1 for i in seeds.values() if i.startswith("S"))
print(json.dumps({"flags": len(flags), "planted_found": f"{len(S)}/{total}", "missed": sorted(set(i for i in seeds.values() if i.startswith('S')) - set(S)),
                  "traps_flagged": T, "unplanted_flags": len(other)}, ensure_ascii=False))
for f in other:
    print(" -", f.get("paras"), (f.get("what") or "")[:110], file=sys.stderr)
