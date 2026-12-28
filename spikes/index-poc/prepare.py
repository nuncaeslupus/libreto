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

ROMAN = re.compile(r"^[IVXL]+\.?$")

def main(src, out, seeds_file=None):
    global SEEDS, CHAPTERS
    paras = [p.strip() for p in Path(src).read_text(encoding="utf-8").split("\n\n") if p.strip()]
    if seeds_file:
        SEEDS = [(s["id"], s["anchor"], s["add"], s["conflicts_with"])
                 for s in json.loads(Path(seeds_file).read_text(encoding="utf-8"))]
        CHAPTERS = [p for p in paras if ROMAN.match(p)]
    for sid, anchor, add, _ in SEEDS:
        hits = [i for i, p in enumerate(paras) if anchor in p.replace("\n", " ")]
        assert len(hits) == 1, (sid, hits)
        paras[hits[0]] += " " + add
    book, ch = [], None
    for p in paras:
        if re.match(r"(\*\*\* ?)?END OF (THE |THIS )?PROJECT GUTENBERG|End of (the )?Project Gutenberg", p, re.I):
            break  # the licence that follows is not the novel
        if p in CHAPTERS:
            ch = {"n": len(book) + 1, "title": p, "paras": []}; book.append(ch); continue
        if ch is None or p == "HASTIE LANYON":
            continue
        ch["paras"].append(" ".join(p.split()))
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
