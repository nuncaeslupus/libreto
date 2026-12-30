import json, random, collections
from lb_data import *
def near1(x, p): return x[:3] == p[:3] and abs(int(x[4:7]) - int(p[4:7])) <= 1
def ok(ids, s):  # both sides (±1), not just one near row pair the judge ignores
    a = [x for x in ids if near1(x, s["para"])]; o = [x for x in ids for q in s["others"] if near1(x, q)]
    return any(not (x[:3] == y[:3] and abs(int(x[4:7]) - int(y[4:7])) < 5) for x in a for y in o)
L = lambda r: len(" | ".join(r))
tot = collections.Counter()
for b in BOOKS6:
    secs = sections(b)
    big = max(secs, key=lambda s: sum(L(r) for r in s[2]))[2]
    props = json.load(open(f"../topics/{b}-props.json")); T = json.load(open(f"../topics/{b}.json"))["topics"]
    pt = collections.defaultdict(set)
    for t, x in enumerate(T):
        for i in x["ids"]: pt[props[i]].add(t)
    def evalg(pt):
        G = collections.defaultdict(list)
        for r in big:
            for t in pt[r[2]]: G[t].append(r)
        ss = seeds(b)
        base = sum(ok([r[0] for r in big], s) for s in ss)
        cov = sum(any(ok([r[0] for r in g], s) for g in G.values()) for s in ss)
        size = [sum(map(L, g)) for g in G.values()]
        chs = sorted({r[0][:3] for r in big}); dl = []
        for c in chs:
            dl.append(sum(sum(map(L, g)) for g in G.values() if any(r[0][:3] == c for r in g)))
        dl.sort()
        return base, cov, sum(size), max(size), dl[len(dl)//2]
    full = sum(map(L, big))
    base, cov, ts, mx, md = evalg(pt)
    random.seed(0); sh = list(pt.values()); random.shuffle(sh); rp = dict(zip(pt.keys(), sh))
    _, rcov, _, _, rmd = evalg(rp)
    tot.update(base=base, cov=cov, rcov=rcov)
    print(f"{b} giant {full//1000}k: seeds {base} -> topics {cov} (random {rcov}); total {ts//1000}k, max group {mx//1000}k; edited-chapter delta median {md//1000}k ({100*md//full}%) random {100*rmd//full}%")
print(dict(tot))
