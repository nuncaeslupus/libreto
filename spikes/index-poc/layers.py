"""Upper layers by code: scene metrics, chapter and book rollups, craft signals.

usage: python3 layers.py WORK  -> WORK/layers.json, WORK/profile.md
Reads WORK/book/chNN.txt and WORK/scenes/chNN.json (scene-step.md). No model call.

Per scene, from the text: words, sentences, mean and spread of sentence length, words per
paragraph, share of dialogue, questions and exclamations per 100 sentences. From the scene
step: mode, pov, tension, pace, tone, outcome, value shift, turning point, open/closed hooks.
Signals (each with the scenes it rests on, for the writer or a model to judge):
- flat: a scene (mode "scene") with no value shift and no outcome;
- monotony: 4+ scenes in a row with the same tension and pace;
- long calm: 6+ scenes in a row with tension <= 2 and no turning point;
- absent: a character present in 3+ chapters who vanishes for 8+ chapters, then returns;
- pov share and tension curve per chapter; hooks opened but never closed.
"""
import json
import re
import statistics as st
import sys
from collections import Counter, defaultdict
from pathlib import Path

import typo

PARA = re.compile(r"^\[(c\d+p\d+)\]\s*(.*)$")
LANG = {"code": "en"}  # set once per book in main(); typo.py knows each language's marks


def paras(text):
    out = []
    for line in text.splitlines():
        m = PARA.match(line.strip())
        if m:
            out.append((m.group(1), m.group(2)))
    return out


def metrics(ps):
    sents = [x for _, t in ps for x in typo.sentences(t, LANG["code"])]
    lens = [len(s.split()) for s in sents] or [0]
    words = sum(len(t.split()) for _, t in ps)
    dia = sum(len(t.split()) for _, t in ps if typo.is_dialogue(t, LANG["code"]))
    n = max(1, len(sents))
    return {"words": words, "sentences": len(sents), "sent_mean": round(st.mean(lens), 1),
            "sent_sd": round(st.pstdev(lens), 1), "para_words": round(words / max(1, len(ps)), 1),
            "dialogue": round(dia / max(1, words), 2),
            "questions": round(100 * sum(s.rstrip('»«"“”„\'').endswith("?") for s in sents) / n, 1),
            "exclamations": round(100 * sum(s.rstrip('»«"“”„\'').endswith("!") for s in sents) / n, 1)}


def runs(seq, key, min_len):
    out, cur = [], []
    for s in seq:
        if cur and key(s) is not None and key(s) == key(cur[-1]):
            cur.append(s)
        else:
            if len(cur) >= min_len:
                out.append(cur)
            cur = [s] if key(s) is not None else []
    if len(cur) >= min_len:
        out.append(cur)
    return out


def main(work):
    w = Path(work)
    LANG["code"] = typo.detect(" ".join(f.read_text(encoding="utf-8") for f in sorted((w / "book").glob("ch*.txt"))))
    scenes, chapters = [], []
    for f in sorted((w / "scenes").glob("ch*.json")):
        ch = "c" + f.stem[2:]
        ps = paras((w / "book" / f"{f.stem}.txt").read_text(encoding="utf-8"))
        ids = [p for p, _ in ps]
        chap_scenes = []
        for sc in json.loads(f.read_text(encoding="utf-8")).get("scenes", []):
            span = sc.get("paras") or [ids[0], ids[-1]]
            a, b = span[0], span[-1]
            i = ids.index(a) if a in ids else 0
            j = ids.index(b) if b in ids else len(ids) - 1
            sc = {"chapter": ch, **sc, **metrics(ps[i:j + 1])}
            scenes.append(sc)
            chap_scenes.append(sc)
        t = [s.get("tension") for s in chap_scenes if isinstance(s.get("tension"), int)]
        chapters.append({"chapter": ch, **metrics(ps), "scenes": len(chap_scenes),
                         "tension_max": max(t, default=None),
                         "tension_mean": round(st.mean(t), 1) if t else None,
                         "pov": Counter(s.get("pov") for s in chap_scenes).most_common(),
                         "turning_points": sum(bool(s.get("turning_point")) for s in chap_scenes),
                         "tone": Counter(x for s in chap_scenes for x in s.get("tone", [])).most_common(3)})
    ref = lambda s: f"{s['chapter']}:{(s.get('paras') or ['?'])[0]}"
    signals = []
    for s in scenes:
        if s.get("mode") == "scene" and not s.get("value_shift") and not s.get("outcome"):
            signals.append({"kind": "flat", "scenes": [ref(s)], "what": s.get("summary", "")})
    for r in runs(scenes, lambda s: (s.get("tension"), s.get("pace")), 4):
        signals.append({"kind": "monotony", "scenes": [ref(s) for s in r],
                        "what": f"{len(r)} scenes in a row at tension {r[0].get('tension')}, pace {r[0].get('pace')}"})
    calm = []
    for s in scenes + [{"tension": 9}]:
        if (s.get("tension") or 9) <= 2 and not s.get("turning_point"):
            calm.append(s)
            continue
        if len(calm) >= 6:
            signals.append({"kind": "long calm", "scenes": [ref(x) for x in calm],
                            "what": f"{len(calm)} calm scenes without a turning point"})
        calm = []
    def bare(n):  # drop notes like "(far off)"
        return re.sub(r"\s*\(.*?\)", "", n).strip()
    names = {bare(p) for s in scenes for p in s.get("present", [])}
    # a short name ("Ann") counts as the one longer name that starts with it ("Ann Lee")
    full = {}
    for n in names:
        longer = [m for m in names if m.startswith(n + " ")]
        full[n] = longer[0] if len(longer) == 1 else n
    seen = defaultdict(set)
    for s in scenes:
        for p in s.get("present", []):
            seen[full[bare(p)]].add(int(s["chapter"][1:]))
    for who, chs in seen.items():
        chs = sorted(chs)
        gaps = [(a, b) for a, b in zip(chs, chs[1:]) if b - a > 8]
        if len(chs) >= 3 and gaps:
            signals.append({"kind": "absent", "scenes": [], "what": f"{who}: absent from c{gaps[0][0] + 1:02d} to c{gaps[0][1] - 1:02d}"})
    book_t = [s.get("tension") for s in scenes if isinstance(s.get("tension"), int)]
    book = {**metrics([]), "scenes": len(scenes), "words": sum(c["words"] for c in chapters),
            "dialogue": round(sum(c["dialogue"] * c["words"] for c in chapters) / max(1, sum(c["words"] for c in chapters)), 2),
            "modes": Counter(s.get("mode") for s in scenes).most_common(),
            "pov": Counter(s.get("pov") for s in scenes).most_common(6),
            "tone": Counter(x for s in scenes for x in s.get("tone", [])).most_common(8),
            "outcomes": Counter(str(s.get("outcome")).split(":")[0].strip() for s in scenes if s.get("outcome")).most_common(),
            "tension_mean": round(st.mean(book_t), 1) if book_t else None,
            "turning_points": [ref(s) for s in scenes if s.get("turning_point")]}
    (w / "layers.json").write_text(json.dumps({"book": book, "chapters": chapters, "scenes": scenes,
                                               "signals": signals}, ensure_ascii=False, indent=1), encoding="utf-8")
    lines = ["# Book profile (code, from scenes)", "",
             f"{book['words']} words, {len(chapters)} chapters, {len(scenes)} scenes; dialogue {book['dialogue']:.0%}; "
             f"mean tension {book['tension_mean']}", f"modes {book['modes']}", f"pov {book['pov']}",
             f"tone {book['tone']}", f"outcomes {book['outcomes']}", "", "## Chapters", "",
             "| ch | words | scenes | tension mean/max | turns | dialogue | sent mean | pov | tone |",
             "|----|-------|--------|------------------|-------|----------|-----------|-----|------|"]
    for c in chapters:
        lines.append(f"| {c['chapter']} | {c['words']} | {c['scenes']} | {c['tension_mean']}/{c['tension_max']} | "
                     f"{c['turning_points']} | {c['dialogue']:.0%} | {c['sent_mean']} | "
                     f"{', '.join(str(p) for p, _ in c['pov'][:2])} | {', '.join(t for t, _ in c['tone'])} |")
    lines += ["", "## Signals", ""] + [f"- {s['kind']}: {s['what']} ({', '.join(s['scenes'][:6])})" for s in signals]
    (w / "profile.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("scenes", len(scenes), "signals", Counter(s["kind"] for s in signals))


if __name__ == "__main__":
    main(sys.argv[1])
