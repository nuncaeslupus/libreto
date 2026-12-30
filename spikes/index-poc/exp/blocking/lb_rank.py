"""Rank row pairs inside each book's giant section; leave-one-book-out logistic regression vs single features.
Coverage = seeds with a pair (both sides within ±1 paragraph) among the top-K pairs."""
import re, math, numpy as np, scipy.sparse as sp
from sklearn.linear_model import LogisticRegression
from lb_data import *
W = re.compile(r"[^\W\d_]{4,}")
def near1(x, p): return x[:3] == p[:3] and abs(int(x[4:7]) - int(p[4:7])) <= 1
def mat(texts, vocab=None):
    toks = [set(W.findall(t.lower())) for t in texts]
    if vocab is None:
        vocab = {w: i for i, w in enumerate(sorted(set().union(*toks)))}
    r, c = [], []
    for i, ts in enumerate(toks):
        for w in ts:
            if w in vocab: r.append(i); c.append(vocab[w])
    return sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(len(texts), len(vocab))), vocab
def book_pairs(b):
    secs = sections(b)
    allrows = [r for s in secs for r in s[2]]
    big = max(secs, key=lambda s: sum(len(" | ".join(r)) for r in s[2]))[2]
    n = len(big)
    # IDF over every row of the book (rows as documents)
    A, voc = mat([" ".join(r[1:4]) for r in allrows])
    df = np.asarray((A > 0).sum(0)).ravel(); idf = np.log(len(allrows) / df)
    def wm(texts):
        M, _ = mat(texts, voc); M = M.multiply(idf).tocsr()
        nr = np.sqrt(M.multiply(M).sum(1)).A.ravel() + 1e-9
        return sp.diags(1 / nr) @ M
    V = wm([r[3] for r in big]); P = wm([r[2] for r in big]); E = wm([r[1] for r in big]); X = wm([" ".join(r[1:4]) for r in big])
    feats = {"all": (X @ X.T).toarray(), "val": (V @ V.T).toarray(), "prop": (P @ P.T).toarray(),
             "ent": (E @ E.T).toarray(), "pv": (P @ V.T).toarray()}
    feats["pv"] = np.maximum(feats["pv"], feats["pv"].T)
    ch = np.array([int(r[0][1:3]) for r in big]); pa = np.array([int(r[0][4:7]) for r in big])
    feats["dch"] = np.log1p(np.abs(ch[:, None] - ch[None, :]))
    iu = np.triu_indices(n, 1)
    keep = ~((ch[iu[0]] == ch[iu[1]]) & (np.abs(pa[iu[0]] - pa[iu[1]]) < 5))  # judge ignores near rows
    I, J = iu[0][keep], iu[1][keep]
    F = np.stack([feats[k][I, J] for k in ["all", "val", "prop", "ent", "pv", "dch"]], 1)
    ids = [r[0] for r in big]
    lab = np.full(len(I), -1)
    ss = seeds(b)
    for si, s in enumerate(ss):
        a = np.array([near1(x, s["para"]) for x in ids])
        o = np.array([any(near1(x, q) for q in s["others"]) for x in ids])
        m = (a[I] & o[J]) | (o[I] & a[J])
        lab[m] = si
    return F, lab, len(ss), n
data = {b: book_pairs(b) for b in BOOKS6}
names = ["all", "val", "prop", "ent", "pv", "dch"]
for b in BOOKS6:
    F, lab, ns, n = data[b]
    tr = [x for x in BOOKS6 if x != b]
    Xs, ys = [], []
    rng = np.random.default_rng(0)
    for t in tr:
        Ft, lt, _, _ = data[t]
        pos = lt >= 0; neg = np.flatnonzero(~pos); neg = rng.choice(neg, min(len(neg), 100000), replace=False)
        Xs += [Ft[pos], Ft[neg]]; ys += [np.ones(pos.sum()), np.zeros(len(neg))]
    clf = LogisticRegression(class_weight="balanced", max_iter=1000).fit(np.vstack(Xs), np.concatenate(ys))
    scores = {"learned": clf.decision_function(F), "all": F[:, 0], "random": rng.random(len(F))}
    out = [f"{b} n={n} pairs={len(F)//1000}k seeds-with-pairs={len(set(lab[lab>=0]))}/{ns}"]
    for nm, sc in scores.items():
        o = np.argsort(-sc); cov = []
        for K in [n, 3 * n, 10 * n]:
            cov.append(len(set(lab[o[:K]][lab[o[:K]] >= 0])))
        out.append(f"{nm} {cov}")
    print(" | ".join(out), "| w", np.round(clf.coef_[0], 2))
