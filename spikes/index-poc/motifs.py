"""Motifs by code: chapter keywords, recurring images, echoes between opening and ending.

usage: python3 motifs.py WORK  -> WORK/motifs.json, WORK/motifs.md   (no model call)

Known corpus methods, any language (words, no lemmas):
- keywords per chapter: TF-IDF over chapters (what a chapter is about, for search and maps);
- motifs: words with high residual IDF (Church & Gale: they occur in fewer chapters than
  their count predicts, i.e. in bursts), typical of recurring images, objects and themes;
  function words spread evenly and score near 0, in any language;
- echoes: words in the first and the last chapters that are rare in between (the ending
  answering the opening);
- per chapter, words the book never used before (new matter) and last uses (dropped matter).
Stopwords are the book's own most frequent words, so no list per language is needed.
"""
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

WORD = re.compile(r"[^\W\d_]{4,}", re.UNICODE)


def main(work, top_stop=150):
    w = Path(work)
    chs = sorted((w / "book").glob("ch*.txt"))
    counts = [Counter(t.lower() for t in WORD.findall(re.sub(r"\[c\d+p\d+\]", "", f.read_text(encoding="utf-8"))))
              for f in chs]
    total = sum(counts, Counter())
    stop = {t for t, _ in total.most_common(top_stop)}
    names = {t.lower() for f in chs for t in re.findall(r"(?<=[a-z,;] )([A-ZÄÖÜÁÉÍÓÚÑ][^\W\d_]{3,})", f.read_text(encoding="utf-8"))}
    n = len(chs)
    df = Counter(t for c in counts for t in c)
    ids = ["c" + f.stem[2:] for f in chs]
    keywords = {}
    for cid, c in zip(ids, counts):
        size = sum(c.values()) or 1
        score = {t: (k / size) * math.log(n / df[t]) for t, k in c.items() if t not in stop and k >= 2}
        keywords[cid] = [t for t, _ in sorted(score.items(), key=lambda x: -x[1])[:10]]
    def ridf(t):
        return math.log2(n / df[t]) + math.log2(1 - math.exp(-total[t] / n))

    motifs = []
    for t, k in total.items():
        if t in stop or t in names or k < 6 or df[t] < 3:
            continue
        motifs.append((t, k, df[t], round(ridf(t), 2), [i for i, c in zip(ids, counts) if t in c]))
    motifs.sort(key=lambda m: -m[3])
    edge = max(1, n // 10)
    echoes = []
    for t in total:
        if t in stop or len(t) < 5:
            continue
        a = sum(counts[i][t] for i in range(edge))
        z = sum(counts[i][t] for i in range(n - edge, n))
        mid = sum(counts[i][t] for i in range(edge, n - edge))
        if a and z and mid <= max(1, (n - 2 * edge) // 10) and (df[t] < 3 or ridf(t) > 0.5):
            echoes.append((t, a, mid, z))
    echoes.sort(key=lambda e: -(e[1] + e[3]))
    seen, first, last = set(), {}, {}
    for cid, c in zip(ids, counts):
        for t in c:
            if t not in seen and t not in stop:
                first.setdefault(cid, []).append(t)
            seen.add(t)
            last[t] = cid
    out = {"keywords": keywords, "motifs": motifs[:60], "echoes": echoes[:40]}
    (w / "motifs.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    md = ["# Motifs (code)", "", "## Echoes: opening and ending, rare in between", "",
          ", ".join(f"{t} ({a}/{m}/{z})" for t, a, m, z in echoes[:40]), "",
          "## Recurring images (count, chapters, residual IDF)", ""]
    md += [f"- {t}: {k}× in {p} chapters (ridf {b}): {' '.join(c)}" for t, k, p, b, c in motifs[:40]]
    md += ["", "## Chapter keywords", ""] + [f"- {c}: {', '.join(k)}" for c, k in keywords.items()]
    (w / "motifs.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("motifs", len(motifs), "echoes", len(echoes))


if __name__ == "__main__":
    main(sys.argv[1])
