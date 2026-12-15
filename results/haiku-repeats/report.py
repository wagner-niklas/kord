"""Report for the Haiku repeats, as fixed in README.md (unadjusted exact McNemar per run, as in the paper)."""
import json, sys
from math import comb
from pathlib import Path
# argument: a directory holding fixed-prompt/ and fixed-prompt-dev/ of both evaluation archives (v1.1.0 and v1.1.1)
W = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / "Developer/kord-dev/work"
def path(rep, cond, hints):
    n = f"fixed-{cond}-haiku-5.5" if hints == "with" else f"nohints-minidev-sqlite-{cond}-haiku-5.5"
    if rep > 1: return W / "fixed-prompt" / f"rep{rep}-{n}" / "scores.json"
    return next(p for p in (W / "fixed-prompt" / n / "scores.json", W / "fixed-prompt-dev" / n / "scores.json") if p.is_file())
def load(p): return {t: v["outcome"] == "correct" for t, v in json.load(open(p))["results"].items()}
def mcn(a, b):
    x = sum(a[t] and not b[t] for t in a); y = sum(b[t] and not a[t] for t in a); n, k = x + y, min(x, y)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n) if n else 1.0
C = {"schema": "Schema", "descriptions": "Schema + descriptions", "bundle": "Schema + KORD", "bundle-only": "KORD only"}
for hints in ("with", "without"):
    print(f"\n=== {hints} hints ===")
    R = {c: [load(path(r, c, hints)) for r in (1, 2, 3)] for c in C}
    assert all(len(x) == 500 for v in R.values() for x in v)
    for c, name in C.items():
        ex = [100 * sum(x.values()) / 500 for x in R[c]]
        allc = 100 * sum(all(x[t] for x in R[c]) for t in R[c][0]) / 500
        maj = {t: sum(x[t] for x in R[c]) >= 2 for t in R[c][0]}
        line = f"{name:22s} runs {ex[0]:5.1f} {ex[1]:5.1f} {ex[2]:5.1f}  mean {sum(ex)/3:5.2f}  all3 {allc:5.1f}  majority {100*sum(maj.values())/500:5.1f}"
        if c != "schema":
            d = [ex[i] - 100 * sum(R['schema'][i].values()) / 500 for i in range(3)]
            p = [mcn(R["schema"][i], R[c][i]) for i in range(3)]
            mj = {t: sum(x[t] for x in R["schema"]) >= 2 for t in maj}
            line += f"\n{'':22s} change {d[0]:+.1f} {d[1]:+.1f} {d[2]:+.1f}  p {p[0]:.4f} {p[1]:.4f} {p[2]:.4f}  majority p {mcn(mj, maj):.4f}"
        print(line)
