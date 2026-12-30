import json, collections
from lb_data import *
L = lambda r: len(" | ".join(r))
jobs, stats = [], []
P = "<home>/libreto/spikes/index-poc"
for b in ["ix3", "ix13", "ix15", "ix17"]:
    secs = sections(b)
    full = sum(L(r) for s in secs for r in s[2])
    eds = sorted({max([s["para"][:3]] + [o[:3] for o in s["others"]]) for s in seeds(b)})
    for c in eds:
        out = []
        for f, name, rows in secs:
            new = [r for r in rows if r[0][:3] == c]
            if not new: continue
            old = [r for r in rows if r[0][:3] != c]
            out.append(f"## {name}\n" + "\n".join(" | ".join(r) for r in old) + "\n### new\n" + "\n".join(" | ".join(r) for r in new))
        txt = "\n\n".join(out) + "\n"
        fin = f"<home>/exp/inc/{b}-{c}.md"; open(fin, "w").write(txt)
        stats.append((b, c, len(txt), full))
        jobs.append({"prompt": f"Read {P}/fact-judge-step.md, {P}/detail-judge-groups.md and {P}/inc-judge-step.md: they are your instructions. Apply them to {fin} (part of the fact table of a novel in {exp.BOOKS[b]['lang']}; it may be long: read it whole, in parts). Write the JSON to <home>/exp/inc/{b}-{c}.json with python3 and check it loads. Read no other files. Reply only \"ok\" and the flag count."})
json.dump(jobs, open("<home>/exp/inc/jobs.json", "w"), ensure_ascii=False)
json.dump(stats, open("<home>/exp/inc/stats.json", "w"))
for b in ["ix3", "ix13", "ix15", "ix17"]:
    s = [x for x in stats if x[0] == b]
    print(b, len(s), "chapters; input per edit median", sorted(x[2] for x in s)[len(s)//2]//1000, "k of", s[0][3]//1000, "k; sum", sum(x[2] for x in s)//1000, "k")
print(len(jobs), "jobs")
