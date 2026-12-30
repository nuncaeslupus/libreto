"""Embedding candidate-pair coverage on the long books (no LLM calls).

For each fact row, take its k nearest rows from OTHER chapters by cosine similarity
(intfloat/multilingual-e5-small, local, CPU). Report how many planted seeds have both sides in
one pair (exact paragraph and +-1 paragraph), against random pairs of the same count, and how
many of the current `lean-events` misses the pairs cover. Needs `pip install sentence-transformers`
and the experiment state under /home/claude (rows in exp/gist, answer keys in keys/norm).

    python3 embed_cover.py 1 2 3 5 10
"""
import json
import sys

import numpy as np
from sentence_transformers import SentenceTransformer

H = "/home/claude"
BOOKS = ["ix3", "ix17", "ix28"]


def cover(rows, key, pairs, w):
    def near(x, p):
        return x[:3] == p[:3] and abs(int(x[4:7]) - int(p[4:7])) <= w

    return {s["id"] for s in key for i, j in pairs
            if (near(rows[i][0], s["para"]) and any(near(rows[j][0], o) for o in s["others"]))
            or (near(rows[j][0], s["para"]) and any(near(rows[i][0], o) for o in s["others"]))}


def main():
    ks = [int(x) for x in sys.argv[1:]] or [1, 2, 3, 5, 10]
    log = [json.loads(line) for line in open(f"{H}/libreto/spikes/index-poc/exp/log.jsonl")]
    found = {b["book"]: b["found"] for r in log if r["config"] == "lean-events" for b in r["results"]}
    model = SentenceTransformer("intfloat/multilingual-e5-small")
    rng = np.random.default_rng(0)
    for b in BOOKS:
        rows = json.load(open(f"{H}/exp/gist/{b}-rows.json"))
        n = len(rows)
        emb = model.encode([f"passage: {r[1]} {r[2]} {r[3]}" for r in rows],
                           batch_size=64, normalize_embeddings=True, show_progress_bar=False)
        sim = emb @ emb.T
        ch = np.array([r[0][:3] for r in rows])
        sim[ch[:, None] == ch[None, :]] = -1  # other chapters only
        order = np.argsort(-sim, axis=1)
        key = [s for s in json.load(open(f"{H}/keys/norm/{b}.json")) if not s["trap"]]
        miss = {x for x, v in found[b].items() if not v}
        for k in ks:
            pairs = {tuple(sorted((i, int(j)))) for i in range(n) for j in order[i, :k]}
            rand = set()
            while len(rand) < len(pairs):
                i, j = rng.integers(0, n, 2)
                if ch[i] != ch[j]:
                    rand.add((min(i, j), max(i, j)))
            chars = sum(len(" | ".join(rows[i])) + len(" | ".join(rows[j])) for i, j in pairs)
            exact = cover(rows, key, pairs, 0)
            print(b, f"k={k}", len(pairs), "pairs", chars // 1000, "k chars;",
                  "exact", len(exact), "random", len(cover(rows, key, rand, 0)),
                  "| +-1", len(cover(rows, key, pairs, 1)), "random", len(cover(rows, key, rand, 1)),
                  "| misses covered", len(exact & miss), "/", len(miss), flush=True)


if __name__ == "__main__":
    main()
