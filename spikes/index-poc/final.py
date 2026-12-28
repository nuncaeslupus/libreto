"""The writer's list: the story step's issues, plus every sweep or knowledge flag the story
step neither reported nor dismissed with quotes (a model call can drop flags silently).

usage: python3 final.py <workdir>   -> <workdir>/final.json
"""
import json, sys
from pathlib import Path

work = Path(sys.argv[1])
story = json.loads((work / "story.json").read_text(encoding="utf-8"))
issues = list(story.get("issues", []))
done = [set(i.get("paras", [])) for i in issues] + [set(d.get("paras", [])) for d in story.get("dismissed", [])]
files = sorted((work / "sweep").glob("*.json")) + sorted((work / "knowledge").glob("*.json"))
added = 0
for f in files:
    for x in json.loads(f.read_text(encoding="utf-8")):
        ps = set(x.get("paras", []))
        if ps and not any(len(ps & d) >= min(2, len(ps)) for d in done):  # shares the pair, not one paragraph
            issues.append({"kind": "knowledge" if f.parent.name == "knowledge" else "contradiction",
                           "importance": "medium", "paras": sorted(ps), "what": x.get("what", ""),
                           "why": "flag not reviewed by the story step"})
            done.append(ps); added += 1
(work / "final.json").write_text(json.dumps({"issues": issues}, ensure_ascii=False, indent=1), encoding="utf-8")
print("issues", len(issues), "added back", added)
