"""Question-time tools over the Index: a model calls these in a short loop.

usage: python3 look.py WORK QID map | chapter cNN | person NAME | grep WORD [WORD…] | why WORD… | status WORD… |
                       profile | issues | knowledge NAME |
                       voice [DEVICE|NAME]  (quoted style samples)
                       book [SECTION]  (top layer: premise, themes, arcs, subplots, structure, pace, tone, motifs, craft notes)
Each call prints at most 6000 chars and logs (QID, call, chars) to WORK/look-log.jsonl,
so the cost of a question is the sum of what it read.
"""
import json
import sys
from pathlib import Path

import ask

LIMIT = 6000


def main(argv):
    work, qid, cmd, args = argv[1], argv[2], argv[3], argv[4:]
    data = ask.load(work)
    w, ents, story, scenes, claims = data
    if cmd == "map":
        out = ask.book_map(data, 200)
    elif cmd == "chapter":
        out = ask.package(data, f"chapter {args[0].lstrip('c')}", LIMIT)
    elif cmd == "person":
        out = ask.package(data, " ".join(args), LIMIT)
    elif cmd == "knowledge":
        out = ask.package(data, " ".join(args) + " know", LIMIT)
    elif cmd == "grep":
        kws = [a.lower() for a in args]
        hits = [c for cs in claims.values() for c in cs
                if any(k in (c.get("text", "") + " " + c.get("quote", "")).lower() for k in kws)]
        out = "\n".join(f"{c['para']}: {c['text']} «{c.get('quote', '')}»" for c in hits)
    elif cmd in ("why", "status"):
        kws = [a.lower() for a in args]
        out = []
        for f in sorted((w / "discourse").glob("ch*.json")):
            d = json.loads(f.read_text(encoding="utf-8"))
            if cmd == "why":
                for r in d.get("relations", []):
                    t = f"{r.get('a', '')} | {r.get('b', '')}"
                    if all(k in t.lower() for k in kws):
                        out.append(f"{','.join(r.get('paras', []))} {r.get('type')}: {r.get('a')} -> {r.get('b')} [{r.get('signal', '')}]")
            else:
                for r in d.get("status", []):
                    t = f"{r.get('event', '')} {r.get('holder', '')}"
                    if all(k in t.lower() for k in kws):
                        out.append(f"{r.get('para')} {r.get('status')} ({r.get('holder')}): {r.get('event')}")
        out = "\n".join(out)
    elif cmd == "book":
        text = (w / "book.md").read_text(encoding="utf-8")
        parts = text.split("\n## ")
        if args:
            want = " ".join(args).lower()
            out = "\n## ".join(p for p in parts if want in p.split("\n", 1)[0].lower()) or "sections: " + ", ".join(p.split("\n", 1)[0] for p in parts)
        else:
            out = "sections: " + ", ".join(p.split("\n", 1)[0] for p in parts)
    elif cmd == "voice":  # quoted style samples (voice-step); args filter by device or voice
        want = " ".join(args).lower()
        out = []
        for f in sorted((w / "voice").glob("*.json")):
            for ch in json.loads(f.read_text(encoding="utf-8")).get("chapters", []):
                for x in ch.get("samples", []):
                    line = f"{x.get('para')} {x.get('device')} ({x.get('voice')}): «{x.get('quote')}»"
                    if want in line.lower():
                        out.append(line)
        out = "\n".join(out) or "no voice samples match; devices: free indirect, interior monologue, narrator comment, irony, register shift, idiom, summary jump, image"
    elif cmd == "profile":
        out = (w / "profile.md").read_text(encoding="utf-8")
    elif cmd == "issues":
        out = (w / "final.json").read_text(encoding="utf-8")
    else:
        out = __doc__
    out = out[:LIMIT]
    with open(w / "look-log.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"q": qid, "call": " ".join([cmd] + args), "chars": len(out)}, ensure_ascii=False) + "\n")
    print(out)


if __name__ == "__main__":
    main(sys.argv)
