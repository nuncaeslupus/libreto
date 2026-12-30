import json, glob, sys
from lb_data import *
F = found()
for b in sys.argv[1:]:
    st = exp.walk(b, CFG)[1]
    lean = exp.flags_of(b, st["j"])
    ss = seeds(b); inc = []
    for f in glob.glob(f"<home>/exp/inc/{b}-c*.json"):
        c = f.split("-")[-1][:3]
        inc += [(c, x) for x in json.load(open(f)).get("flags", [])]
    hit = lambda fl, s: any(exp.hits((x.get("a",""), x.get("b","")), s) for x in fl)
    inc_hit = {s["id"] for s in ss if hit([x for c, x in inc if c == max([s["para"][:3]] + [o[:3] for o in s["others"]])], s)}
    lean_hit = {s["id"] for s in ss if hit(lean, s)}
    final = {k for k, v in F[b].items() if v}
    print(b, f"incremental judge {len(inc_hit)}/{len(ss)} with {len(inc)} flags; lean judge (pre-verify) {len(lean_hit)} with {len(lean)} flags; lean-events final {len(final)}; inc-only {sorted(inc_hit-lean_hit)} lean-only {sorted(lean_hit-inc_hit)}")
