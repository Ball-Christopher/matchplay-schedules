"""Running position gap of every two-round file, and what round 1 forces on round 2's first week."""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[3]
def gaps(W, k, v):
    c = {p: [0]*k for p in range(1, v+1)}; out = []
    for w in W:
        for j, p in enumerate(w): c[p][j % k] += 1
        out.append(max(max(x)-min(x) for x in c.values()))
    return out
def missing(W, k, v):
    c = {p: [0]*k for p in range(1, v+1)}
    for w in W:
        for j, p in enumerate(w): c[p][j % k] += 1
    return {p: [q for q in range(k) if c[p][q] == min(c[p])] for p in c}
if __name__ == "__main__":
    for f in sorted(list((R/"3way").glob("*x2.json")) + list((R/"4way").glob("*x2.json"))):
        d = json.loads(f.read_text()); W = d["weeks"]; k, v = d["group"], d["players"]; n = len(W)//2
        g = gaps(W, k, v); mi = missing(W[:n], k, v)
        ok = []
        for t in range(n, 2*n):
            gr = [W[t][j:j+k] for j in range(0, v, k)]
            ok.append(sum(len({mi[p][0] for p in x}) == k for x in gr))
        single = all(len(x) == 1 for x in mi.values())
        print(f.parent.name, f.stem, "weeks", len(W), "gap r1", max(g[:n]), "r2", max(g[n:]), "last", g[-1], "bad weeks", [i+1 for i, x in enumerate(g) if x > 1], "| one missing each" , single, "| rainbow groups per r2 week", ok if single else "-", "of", v//k)
