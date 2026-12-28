"""The writer's list: the story step's issues, plus every sweep or knowledge flag the story
step neither reported nor dismissed with quotes (a model call can drop flags silently).

Flag ids: "<file stem>#<index>", e.g. "b3#0" is the first flag of sweep/b3.json, "k1#2" the
third of knowledge/k1.json. The story step cites them in `flags` on issues and dismissals.
A dismissal without a quote in `why` (double, guillemet or paired single quotes; a bare
apostrophe is not a quote) does not count. A story output without ids falls back
to paragraphs: a flag counts as covered when one issue or dismissal cites all of its paragraphs.

usage: python3 final.py <workdir>   -> <workdir>/final.json
"""
import json, re, sys
from pathlib import Path

QUOTE = re.compile(r"[«»“”\"„]|(?<!\w)['‘][^'‘’]{3,}['’](?!\w)")

work = Path(sys.argv[1])
story = json.loads((work / "story.json").read_text(encoding="utf-8"))
issues = list(story.get("issues", []))
kept = [d for d in story.get("dismissed", []) if QUOTE.search(d.get("why") or "")]
ignored = len(story.get("dismissed", [])) - len(kept)
cited = {f for x in issues + kept for f in x.get("flags", [])}
sets = [frozenset(x.get("paras", [])) for x in issues + kept if not x.get("flags")]
added = 0
for sub in ("sweep", "knowledge"):
    for f in sorted((work / sub).glob("*.json")):
        for i, x in enumerate(json.loads(f.read_text(encoding="utf-8"))):
            fid = f"{f.stem}#{i}"
            if fid in cited or any(frozenset(x.get("paras", [])) <= s for s in sets):
                continue
            issues.append({"kind": "knowledge" if sub == "knowledge" else "contradiction",
                           "importance": "medium", "paras": x.get("paras", []), "flags": [fid],
                           "what": x.get("what", ""), "why": "flag not reviewed by the story step"})
            added += 1
(work / "final.json").write_text(json.dumps({"issues": issues}, ensure_ascii=False, indent=1), encoding="utf-8")
print("issues", len(issues), "added back", added, "dismissals without quotes ignored", ignored)
