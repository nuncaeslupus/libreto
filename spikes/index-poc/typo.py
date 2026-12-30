"""Typography per language: where speech is, where sentences end.

usage: python3 typo.py BOOKDIR   -> language guessed, dialogue share, sentences per paragraph

Each language marks speech and sentences in its own way (and each edition adds its own):
- a dash opens a spoken line in Spanish, Portuguese, Italian, French and Russian editions;
  plain-text editions write it "--"; three or more dashes are a separator, not speech;
- guillemets « » open speech in French and Italian, » « (reversed) in German and Dutch
  editions, „ “ in German, “ ” and " in English; Spanish uses « » mostly for quotes
  inside narration, so there they do not make a paragraph dialogue by themselves;
- ’ is an apostrophe (l’, ’t, dell’), never a quote;
- ¿ ¡ open Spanish questions and exclamations: they never end a sentence;
- abbreviations with a dot (Sr., Mme., Dr., z.B.) do not end a sentence;
- German capitalises every noun (`caps_nouns`), so a capital letter does not mark a name there.
Code only, standard library; other modules import `detect`, `is_dialogue`, `sentences`.
"""
import re
import sys
from pathlib import Path

DASH = r"(?:[—―–](?![—―–-])|--(?!-)|-\s)"  # a run of three dashes is a separator
LANGS = {
    "es": {"stop": "que el la los las del se por con una para como pero sus",
           "open": "", "pairs": [],
           "abbr": "Sr Sra Srta D Dña Dr Ud Uds Vd Vds Sto Sta etc pág"},
    "pt": {"stop": "que não uma com os para por mais como mas foi ao das dos",
           "open": "«", "pairs": [("«", "»")],
           "abbr": "Sr Sra D Dr Exa etc"},
    "it": {"stop": "che non una per con del della gli si più come ma sono",
           "open": "«", "pairs": [("«", "»")],
           "abbr": "Sig Sigg Dott Prof ecc"},
    "fr": {"stop": "que les des une est pas pour qui dans avec sur elle mais",
           "open": "«", "pairs": [("«", "»")],
           "abbr": "M MM Mme Mmes Mlle Mlles Dr St Ste etc"},
    "ca": {"stop": "amb ab dels els hi seu sa seva aquell aquella però perquè molt xich també",
           "open": "«", "pairs": [("«", "»")],
           "abbr": "Sr Sra Srta D Dr etc pàg"},
    "de": {"stop": "und die der nicht das sie ich ist mit sich des auf dem",
           "open": "»„", "pairs": [("»", "«"), ("„", "“")], "caps_nouns": True,
           "abbr": "Hr Fr Dr St bzw usw z.B d.h u.a"},
    "nl": {"stop": "het een van niet dat zijn met hij voor zij maar aan ook",
           "open": "»„“", "pairs": [("»", "«"), ("„", "”"), ("“", "”")],
           "abbr": "Mr Mevr Dr St enz bijv"},
    "en": {"stop": "the and that was his her with had for not you but which",
           "open": "\"“‘", "pairs": [("\"", "\""), ("“", "”")],
           "abbr": "Mr Mrs Ms Dr St Mt Jr Sr etc"},
}


def detect(text):
    words = re.findall(r"[^\W\d_]+", text[:200000].lower())
    counts = {lang: 0 for lang in LANGS}
    for lang, spec in LANGS.items():
        stop = set(spec["stop"].split())
        counts[lang] = sum(w in stop for w in words)
    return max(counts, key=counts.get)


def is_dialogue(par, lang):
    """True when the paragraph holds a spoken line in this language's marks."""
    spec = LANGS.get(lang, LANGS["en"])
    t = par.lstrip()
    if re.match(DASH, t) or (spec["open"] and t[:1] in spec["open"]):
        return True
    for o, c in spec["pairs"]:
        if o != c and t.rstrip().endswith(c) and o not in t:  # end of a speech begun earlier
            return True
        # a quoted stretch: three words or more, or a short cry ("Ah!", "Well,")
        for m in re.finditer(re.escape(o) + r"([^" + re.escape(o + c) + r"]+)" + re.escape(c), t):
            q = m.group(1).strip()
            if len(q.split()) >= 3 or re.search(r"[!?,.…]$", q):
                return True
    return False


def sentences(par, lang):
    spec = LANGS.get(lang, LANGS["en"])
    t = re.sub(r"[¿¡]", "", par)
    for a in spec["abbr"].split():  # protect abbreviation dots
        t = re.sub(r"\b" + re.escape(a) + r"\.", a.replace(".", "\u2024") + "\u2024", t)
    parts = re.findall(r"[^.!?…]+(?:[.!?…]+[»«\"“”„’']*|$)", t)
    return [p.replace("\u2024", ".").strip() for p in parts if p.strip()]


def main(book):
    files = sorted(Path(book).glob("ch*.txt"))
    pars = [m.group(1) for f in files for line in f.read_text(encoding="utf-8").splitlines()
            if (m := re.match(r"^\[c\d+p\d+\]\s*(.*)$", line.strip()))]
    lang = detect(" ".join(pars))
    words = sum(len(p.split()) for p in pars) or 1
    dia = sum(len(p.split()) for p in pars if is_dialogue(p, lang))
    sents = sum(len(sentences(p, lang)) for p in pars)
    print(f"{book}: lang {lang}, {len(pars)} paragraphs, dialogue {dia / words:.0%}, "
          f"{sents / max(1, len(pars)):.1f} sentences per paragraph")


if __name__ == "__main__":
    main(sys.argv[1])
