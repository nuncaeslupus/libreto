"""Build a small Index package for one question, by code only (no model call).

usage: python3 ask.py WORK "question" [max_chars]   -> package text on stdout
       python3 ask.py WORK --batch questions.json OUTDIR [max_chars]
       python3 ask.py WORK --map                     -> book map for a query planner
       python3 ask.py WORK --plans questions.json plans.json OUTDIR  (plan-step.md output)

Routing, in this order (each part only when the question asks for it):
1. chapters named ("chapter 17", "capítulo 17", "c17"): their scenes (scene layer) and
   the chapter's knowledge, states and threads (structure);
2. people named (cast forms from resolution.json): portrait (story.json), one line per scene
   they are present in (chapter, summary, outcome, value shift, tension), and their claims
   ranked by word overlap with the question;
3. cue words: book shape (theme, tone, rhythm, pace, tension, structure, opening, ending) ->
   profile.md and chapter notes; errors (contradiction, continuity, error) -> final.json;
   absence (absent, disappear, drop out) -> profile signals; knowledge (know, knew, learn,
   secret) -> knowledge claims of the people named.
The package is cut at max_chars (default 16000), most specific parts first.
"""
import json
import re
import sys
from pathlib import Path

CUES = {
    "shape": r"theme|tone|rhythm|pace|tension|structure|opening|ending|peak|summary|scene[s]? |chapter[s]? most|"
             r"tema|tono|ritmo|tensi[oó]n|estructura|principio|final",
    "errors": r"contradict|continuity|error|inconsisten|copy-?edit|contradicci|errata",
    "absent": r"absent|disappear|drop[s]? (out|from)|too long|vanish|desaparec",
    "know": r"\bknow|\bknew|learn|secret|told|aware|sab[ei]|secreto|entera",
    "cause": r"\bwhy\b|cause|reason|motive|because|por qu[eé]|causa|motivo",
}
STOP = set("the a an of to in and or is was what who how does did do which where when why her his their "
           "they she he it as at on for with from that this by be has have had into about".split())


def words(t):
    return {w for w in re.findall(r"\w+", t.lower()) if len(w) > 2 and w not in STOP}


def load(work):
    w = Path(work)
    ents = json.loads((w / "resolution.json").read_text(encoding="utf-8"))["entities"]
    story = json.loads((w / "story.json").read_text(encoding="utf-8"))
    scenes = {}
    for f in sorted((w / "scenes").glob("ch*.json")):
        scenes["c" + f.stem[2:]] = json.loads(f.read_text(encoding="utf-8")).get("scenes", [])
    claims = {}
    for f in sorted((w / "claims").glob("ch*.json")):
        claims["c" + f.stem[2:]] = json.loads(f.read_text(encoding="utf-8")).get("claims", [])
    return w, ents, story, scenes, claims


def find_people(q, ents):
    ql = q.lower()
    hits = []
    for e in ents:
        if e.get("kind") != "person":
            continue
        forms = {e["name"]} | {n for _, n in e.get("members", [])}
        if any(re.search(r"\b" + re.escape(f.lower()) + r"\b", ql) for f in forms if len(f) > 3):
            hits.append(e)
    return sorted(hits, key=lambda e: e["name"].lower() not in ql)


def package(work_data, q, max_chars=16000):
    w, ents, story, scenes, claims = work_data
    parts = []
    chs = sorted({f"c{int(n):02d}" for n in re.findall(r"(?:chapter|cap[ií]tulo|\bc)\s*(\d{1,3})\b", q, re.I)})
    for ch in chs:
        rows = [json.dumps({k: v for k, v in s.items() if k not in ("emotions",)}, ensure_ascii=False)
                for s in scenes.get(ch, [])]
        parts.append(f"## Scenes of {ch}\n" + "\n".join(rows))
        st = w / "structure" / f"ch{ch[1:]}.json"
        if st.exists():
            d = json.loads(st.read_text(encoding="utf-8"))
            parts.append(f"## Structure of {ch}\n" + json.dumps(
                {k: d.get(k) for k in ("when", "knowledge", "states", "threads", "secrets")}, ensure_ascii=False))
    people = find_people(q, ents)
    qw = words(q)
    cues = {k for k, rx in CUES.items() if re.search(rx, q, re.I)}
    for e in people[:4]:
        names = {e["name"].lower(), e["id"].lower()} | {n.lower() for _, n in e.get("members", [])}
        budget = max_chars // (len(people[:4]) + 1)
        portrait = [p for p in story.get("portraits", []) if str(p.get("name", p.get("entity", ""))).lower() in names]
        lines = [f"## {e['name']}"]
        if portrait:
            lines.append("portrait: " + json.dumps(portrait[0], ensure_ascii=False)[:1500])
        for ch, ss in scenes.items():
            for s in ss:
                if names & {p.lower() for p in s.get("present", [])} or str(s.get("pov", "")).lower() in names:
                    lines.append(f"- {ch} {s.get('paras', [''])[0]}: {s.get('summary', '')} | outcome {s.get('outcome', '')}"
                                 f" | {s.get('value_shift', '')} | tension {s.get('tension', '')}")
        mine = [c for ch, cs in claims.items() for c in cs if str(c.get("subject", "")).lower() in names]
        if "know" in cues:
            mine.sort(key=lambda c: c.get("kind") != "knowledge")
        else:
            mine.sort(key=lambda c: -len(qw & words(c.get("text", ""))))
        lines += [f"  {c['para']}: {c['text']}" for c in mine[:40]]
        parts.append("\n".join(lines)[:budget])
    if "errors" in cues and (w / "final.json").exists():
        parts.append("## Issues found\n" + (w / "final.json").read_text(encoding="utf-8"))
    if cues & {"shape", "absent"} or not (chs or people):
        parts.append((w / "profile.md").read_text(encoding="utf-8"))
        notes = story.get("chapter_notes")
        if notes:
            parts.append("## Chapter notes\n" + json.dumps(notes, ensure_ascii=False))
    text = f"# Index package\nQuestion: {q}\n\n" + "\n\n".join(parts)
    return text[:max_chars]


def book_map(work_data, per_chapter=320):
    """A cheap table of contents for a query planner: cast and one line per chapter."""
    w, ents, story, scenes, claims = work_data
    cast = sorted((e for e in ents if e.get("kind") == "person"), key=lambda e: -len(e.get("members", [])))
    lines = ["# Book map", "", "Cast: " + "; ".join(e["name"] for e in cast[:40]), ""]
    for ch, ss in scenes.items():
        text = " ".join(s.get("summary", "") for s in ss)
        lines.append(f"{ch}: {text[:per_chapter]}")
    return "\n".join(lines)


def planned(work_data, q, plan, max_chars=22000):
    """Package from a planner's choice: {"chapters", "people", "keywords", "layers"}."""
    w, ents, story, scenes, claims = work_data
    q2 = q + " " + " ".join(f"chapter {c.lstrip('c')}" for c in plan.get("chapters", []))
    q2 += " " + " ".join(plan.get("people", []))
    if "profile" in plan.get("layers", []):
        q2 += " structure"
    if "issues" in plan.get("layers", []):
        q2 += " contradiction"
    if "knowledge" in plan.get("layers", []):
        q2 += " know"
    base = package(work_data, q2, max_chars // 2)
    kws = [k.lower() for k in plan.get("keywords", []) if len(k) > 2]
    hits = [c for cs in claims.values() for c in cs
            if any(k in (c.get("text", "") + " " + c.get("quote", "")).lower() for k in kws)]
    hits.sort(key=lambda c: -sum(k in c.get("text", "").lower() for k in kws))
    extra = "\n\n## Claims matching " + ", ".join(kws) + "\n" + "\n".join(f"  {c['para']}: {c['text']}" for c in hits[:80])
    return (base + extra)[:max_chars - 7000] + "\n\n" + book_map(work_data, 160)[:7000]


def main(argv):
    data = load(argv[1])
    if argv[2] == "--map":
        print(book_map(data))
        return
    if argv[2] == "--plans":
        out = Path(argv[5])
        out.mkdir(parents=True, exist_ok=True)
        qs = {q["id"]: q["question"] for q in json.loads(Path(argv[3]).read_text(encoding="utf-8"))}
        for qid, plan in json.loads(Path(argv[4]).read_text(encoding="utf-8")).items():
            p = planned(data, qs[qid], plan)
            (out / f"{qid}.txt").write_text(p, encoding="utf-8")
            print(qid, len(p))
        return
    if argv[2] == "--batch":
        out = Path(argv[4])
        out.mkdir(parents=True, exist_ok=True)
        mx = int(argv[5]) if len(argv) > 5 else 16000
        for q in json.loads(Path(argv[3]).read_text(encoding="utf-8")):
            p = package(data, q["question"], mx)
            (out / f"{q['id']}.txt").write_text(p, encoding="utf-8")
            print(q["id"], len(p))
    else:
        print(package(data, argv[2], int(argv[3]) if len(argv) > 3 else 16000))


if __name__ == "__main__":
    main(sys.argv)
