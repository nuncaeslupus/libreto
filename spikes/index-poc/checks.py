"""Layer 0 checks a model is not needed for: writer's notes, repeated paragraphs, name spellings.

usage: python3 checks.py WORK  -> WORK/checks.json, a list of {"kind", "paras", "what"}
"""
import json, re, sys
from collections import Counter
from pathlib import Path

# capitals only: Spanish "todo" is a word; a note in brackets or parentheses that starts like one
NOTE = re.compile(r"\b(TODO|XXX|FIXME|OJO|PENDIENTE|REVISAR)\b|\[[^\]]{0,120}\]|\((?:[Nn]ota|NOTA|[Oo]jo|[Rr]evisar|[Dd]ecidir)\b[^)]*\)")
KEYWORD = re.compile(r"\b(?:TODO|XXX|FIXME|OJO|PENDIENTE|REVISAR|nota|revisar|decidir)\b", re.I)
WORD = re.compile(r"[^\W\d_]+")
STOP = {"El", "La", "Los", "Las", "Un", "Una", "Y", "Pero", "No", "Sí", "Que", "En", "De", "Por",
        "Con", "Se", "Lo", "Le", "Me", "Te", "Mi", "Su", "Al", "Del", "Es", "Era", "Fue", "Ya",
        "The", "A", "An", "And", "But", "He", "She", "It", "I", "You", "We", "They", "His", "Her"}

def paragraphs(work):
    out = {}
    for f in sorted((work / "book").glob("ch*.txt")):
        for m in re.finditer(r"^\[(c\d+p\d+)\] (.*)$", f.read_text(encoding="utf-8"), re.M):
            out[m.group(1)] = m.group(2)
    return out

def shingles(text, k=5):
    w = WORD.findall(text.lower())
    return {" ".join(w[i:i + k]) for i in range(max(1, len(w) - k + 1))}

def near(a, b):
    """True when b is a one-letter slip of a: one edit or two swapped letters."""
    if abs(len(a) - len(b)) > 1 or a == b:
        return False
    if len(a) == len(b):
        diff = [i for i in range(len(a)) if a[i] != b[i]]
        return len(diff) == 1 or (len(diff) == 2 and a[diff[0]] == b[diff[1]] and a[diff[1]] == b[diff[0]])
    s, l = sorted((a, b), key=len)
    return any(l[:i] + l[i + 1:] == s for i in range(len(l)))

def check(work):
    paras, found = paragraphs(work), []
    hits = [(pid, m.group(0)) for pid, t in paras.items() for m in NOTE.finditer(t)
            if not (m.group(1) == "XXX" and t.strip() == "XXX")]  # a bare "XXX" paragraph is chapter 30
    seen = Counter(h for _, h in hits)
    for pid, h in hits:
        if re.fullmatch(r"\[(c\d+p\d+|\d+)\]", h) or (h.startswith("[") and seen[h] >= 3 and not KEYWORD.search(h)):
            continue  # paragraph ids, footnote marks, and markup (not notes) repeated through the book
        found.append({"kind": "writer-note", "paras": [pid], "what": h})
    sh = {p: shingles(t) for p, t in paras.items() if len(t) > 120}
    ids = list(sh)
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            j = len(sh[a] & sh[b]) / len(sh[a] | sh[b])
            if j > 0.5:
                found.append({"kind": "repeated-paragraph", "paras": [a, b], "what": f"{round(j * 100)}% the same words"})
    names = Counter()
    where = {}
    for pid, t in paras.items():
        for w in re.findall(r"(?<![.!?¿¡—]\s)(?<!^)\b[A-ZÁÉÍÓÚÑÄÖÜÀÈÌÒÙÇ][^\W\d_A-Z]{2,}\b", t):
            if w not in STOP:
                names[w] += 1; where.setdefault(w, []).append(pid)
    lower = Counter(w for t in paras.values() for w in WORD.findall(t) if w.islower())
    cast = set()  # names of people and places: in languages that capitalise nouns (German) a
    res = work / "resolution.json"  # capital is no sign of a name; a word in several names is a title
    if res.exists():
        used = Counter(w for e in json.loads(res.read_text(encoding="utf-8"))["entities"]
                       if e.get("kind") in ("person", "place") for w in set(re.findall(r"\w+", e["name"])))
        cast = {w for w, k in used.items() if k == 1 and w[:1].isupper()}
    for rare, n in names.items():
        if n > 2 or lower[rare.lower()]:  # "Para" at a sentence start is a word, not a name
            continue
        for common, m in names.items():
            if m >= 2 * n and m >= 2 and not lower[common.lower()] and (not cast or common in cast) and near(common, rare) \
                    and rare not in (common + "s", common + "es") and common not in (rare + "s", rare + "es"):  # plurals
                found.append({"kind": "name-spelling", "paras": where[rare],
                              "what": f"«{rare}» ({n}x) looks like «{common}» ({m}x)"})
    (work / "checks.json").write_text(json.dumps(found, ensure_ascii=False, indent=1), encoding="utf-8")
    print(Counter(f["kind"] for f in found))

if __name__ == "__main__":
    check(Path(sys.argv[1]))
