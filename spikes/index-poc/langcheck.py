"""Flag model output written in another language than the book (code only).

usage: python3 langcheck.py WORK [DIR ...]   (default DIR: discourse scenes structure)
The book's own vocabulary (words used 3+ times) stands for its language. A text field of
6+ words with under a quarter of its words in that vocabulary is flagged; a step whose share of flagged fields is
over 5 % should be re-run. Scripts written without spaces (Chinese, Japanese, Thai) are
not covered: their fields rarely reach 6 words. A step whose share is (all flagged fields go to WORK/langcheck.json) with the language rule, since search at question time uses the
book's own words.
"""
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

WORD = re.compile(r"[^\W\d_]+", re.UNICODE)


def words(s):
    return [t.lower() for t in WORD.findall(unicodedata.normalize("NFC", s))]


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
    top = {t for t, k in Counter(words(text)).items() if k >= 3}
    if not top:
        sys.exit("no book text in WORK/book/ch*.txt: nothing to compare with")
    report = {}
    for d in dirs or ["discourse", "scenes", "structure"]:
        files = sorted((w / d).glob("*.json"))
        if not files:
            print(f"{d}: not checked (no files)")
            continue
        n = bad = 0
        flagged = []
        for f in files:
            for s in strings(json.loads(f.read_text(encoding="utf-8"))):
                ws = words(s)
                if len(ws) < 6:
                    continue
                n += 1
                if sum(t in top for t in ws) < len(ws) / 4:
                    bad += 1
                    flagged.append(f"{f.stem}: {s}")
        if not n:
            print(f"{d}: no fields checked (none with 6+ words)")
            continue
        share = bad / n
        print(f"{d}: {bad}/{n} fields in another language ({share:.0%})" + (" RE-RUN" if share > 0.05 else ""))
        for s in flagged[:3]:
            print("  ", s[:80])
        report[d] = flagged
    (w / "langcheck.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
