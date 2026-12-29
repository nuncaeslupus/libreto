"""Flag model output written in another language than the book (code only).

usage: python3 langcheck.py WORK [DIR ...]   (default DIR: discourse scenes structure)
The book's own vocabulary (words used 3+ times) stands for its language. A text field of
6+ words with under a quarter of its words in that vocabulary is flagged; a step whose share of flagged fields is
over 5 % should be re-run with the language rule, since search at question time uses the
book's own words.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

WORD = re.compile(r"[^\W\d_]+", re.UNICODE)


def strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for v in x.values():
            yield from strings(v)
    elif isinstance(x, list):
        for v in x:
            yield from strings(v)


def main(work, dirs):
    w = Path(work)
    text = " ".join(f.read_text(encoding="utf-8") for f in sorted((w / "book").glob("ch*.txt")))
    top = {t for t, k in Counter(t.lower() for t in WORD.findall(text)).items() if k >= 3}
    for d in dirs or ["discourse", "scenes", "structure"]:
        files = sorted((w / d).glob("*.json"))
        if not files:
            continue
        n = bad = 0
        sample = []
        for f in files:
            for s in strings(json.loads(f.read_text(encoding="utf-8"))):
                words = [t.lower() for t in WORD.findall(s)]
                if len(words) < 6:
                    continue
                n += 1
                if sum(t in top for t in words) < len(words) / 4:
                    bad += 1
                    if len(sample) < 3:
                        sample.append(f"{f.stem}: {s[:80]}")
        share = bad / n if n else 0
        print(f"{d}: {bad}/{n} fields in another language ({share:.0%})" + (" RE-RUN" if share > 0.05 else ""))
        for s in sample:
            print("  ", s)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
