"""Make the test book: plant known contradictions, split into chapters, number paragraphs.

usage: python3 prepare.py <text.txt> <outdir> [seeds.json]
  With seeds.json (a list of {"id", "anchor", "add", "conflicts_with"}), the book is the
  given text with those sentences planted, chapters split on lines that are a bare roman
  numeral; without it, the Jekyll and Hyde run below.
"""
import json, re, sys
from pathlib import Path

CHAPTERS = ["STORY OF THE DOOR", "SEARCH FOR MR. HYDE", "DR. JEKYLL WAS QUITE AT EASE",
            "THE CAREW MURDER CASE", "INCIDENT OF THE LETTER", "INCIDENT OF DR. LANYON",
            "INCIDENT AT THE WINDOW", "THE LAST NIGHT", "DR. LANYON'S NARRATIVE",
            "HENRY JEKYLL'S FULL STATEMENT OF THE CASE"]

# (id, anchor in an existing paragraph, sentence appended to it, what it contradicts)
SEEDS = [
    ("S1", 'elderly servant opened the door.',
     "Poole had come into the doctor's service only three years before.",
     "ch8: Poole has been twenty years in the house"),
    ("S2", "the sixth he betook himself to Dr. Lanyon's.",
     "Lanyon had lately moved his house and his crowding patients to Portman Square.",
     "ch2 and ch9: Lanyon's house is in Cavendish Square"),
    ("S3", "eyed the dingy, windowless structure",
     "He thought again of Hyde as he had seen him at the door, a tall, broad-shouldered man who had stooped to look at him.",
     "ch2, ch4, ch8: Hyde is small, dwarfish"),
    ("S4", "He was small and very plainly dressed",
     "His eyes were of a pale, washed-out grey.",
     "S4b, ch4: black eyes"),
    ("S4b", "brandishing the cane",
     "The maid would always remember his black eyes, shining in the moonlight.",
     "S4, ch2: grey eyes"),
    ("S5", "the death of Sir Danvers was resented",
     "The knife with which Sir Danvers had been stabbed was never found.",
     "ch4: Carew was clubbed and trampled with a heavy cane, the broken stick was found"),
]

# a chapter line in any of the usual forms: "XII", "XII.", "CHAPTER XII", "Capítulo 12. Title"
ROMAN = re.compile(r"^(?:(?:chapter|cap[ií]tulo|capitolo|chapitre|kapitel|livro|libro)\s+)?"
                   r"(?:[IVXLC]+|\d{1,3})\.?(?:\s*[.:—-]\s*.{0,80})?$", re.I)

def number(title):
    m = re.search(r"\b([IVXLC]+|\d{1,3})\b", title)
    if not m:
        return None
    t = m.group(1).upper()
    if t.isdigit():
        return int(t)
    vals, n = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}, 0
    for a, b in zip(t, t[1:] + " "):
        n += -vals[a] if b != " " and vals[a] < vals[b] else vals[a]
    return n


def main(src, out, seeds_file=None):
    global SEEDS, CHAPTERS
    raw = Path(src).read_bytes()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = raw.decode("latin-1")  # older plain-text editions
    text = text.replace("\r\n", "\n")
    end = re.search(r"^(\*\*\* ?)?END OF (THE |THIS )?PROJECT GUTENBERG|^End of (the )?Project Gutenberg", text, re.I | re.M)
    if end:
        text = text[:end.start()]  # the licence that follows is not the novel
    paras = [p.strip() for p in text.split("\n\n") if p.strip()]
    if seeds_file:
        SEEDS = [(s["id"], s["anchor"], s["add"], s["conflicts_with"])
                 for s in json.loads(Path(seeds_file).read_text(encoding="utf-8"))]
        # a heading followed by another heading is a table of contents line, not a chapter
        CHAPTERS = [p for i, p in enumerate(paras)
                    if ROMAN.match(p) and not (i + 1 < len(paras) and ROMAN.match(paras[i + 1]))]
    for sid, anchor, add, _ in SEEDS:
        hits = [i for i, p in enumerate(paras) if anchor in p.replace("\n", " ")]
        assert len(hits) == 1, (sid, hits)
        paras[hits[0]] += " " + add
    book, ch = [], None
    for p in paras:
        if p in CHAPTERS:
            ch = {"n": len(book) + 1, "title": p, "paras": []}; book.append(ch); continue
        if ch is None or p == "HASTIE LANYON":
            continue
        ch["paras"].append(" ".join(p.split()))
    book = [c for c in book if len(c["paras"]) >= 3]  # a title page or a contents line is not a chapter
    if not book and seeds_file:  # no chapter headings (letters, diaries): cut the text into parts of ~3,000 words
        start = next((i + 1 for i, p in enumerate(paras) if re.search(r"START OF (THE |THIS )?PROJECT GUTENBERG", p, re.IGNORECASE)), 0)
        for p in paras[start:]:
            if not book or sum(len(q.split()) for q in book[-1]["paras"]) >= 3000:
                book.append({"n": len(book) + 1, "title": f"Part {len(book) + 1}", "paras": []})
            book[-1]["paras"].append(" ".join(p.split()))
    runs = []  # numbering that starts again is a table of contents (or a second book): keep the longest text
    for c in book:
        v = number(c["title"])
        if not runs or v is None or v <= runs[-1][-1][0]:
            runs.append([])
        runs[-1].append((v or 0, c))
    avg = [sum(len(c["paras"]) for _, c in r) / len(r) for r in runs]
    book = [c for r, a in zip(runs, avg) if a >= max(avg, default=0) / 4 for _, c in r]  # parts kept, contents dropped
    for i, c in enumerate(book, 1):
        c["n"] = i
    if not seeds_file:
        assert len(book) == 10, len(book)
    out = Path(out); (out / "book").mkdir(parents=True, exist_ok=True)
    for old in (out / "book").glob("ch*.txt"):
        old.unlink()  # a shorter book must not keep chapters of an earlier run
    seeds_at = {}
    for c in book:
        lines = []
        for j, p in enumerate(c["paras"], 1):
            pid = f"c{c['n']:02d}p{j:03d}"
            lines.append(f"[{pid}] {p}")
            for sid, _, add, _ in SEEDS:
                if add in p: seeds_at[sid] = pid
        (out / "book" / f"ch{c['n']:02d}.txt").write_text(f"# {c['title']}\n\n" + "\n\n".join(lines) + "\n", encoding="utf-8")
    truth = [{"id": s, "added": a, "conflicts_with": w, "para": seeds_at[s]} for s, _, a, w in SEEDS]
    (out / "seeds.json").write_text(json.dumps(truth, indent=1), encoding="utf-8")
    print("chapters", len(book), "paras", sum(len(c["paras"]) for c in book), "seeds", seeds_at)

main(*sys.argv[1:])
