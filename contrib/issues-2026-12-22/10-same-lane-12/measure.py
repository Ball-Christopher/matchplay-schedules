"""Every measure the library scores for a 12-slot draw in fours, computed from the weeks alone.
Written separately from the search programs. Usage: python3 measure.py FILE.json [FILE.json ...]"""
import json, sys
from itertools import combinations
from collections import Counter

def measure(d, blocks=None):
    W, vac = d["weeks"], d.get("vacant"); blocks = blocks or d.get("blocks")
    real = [p for p in range(1, 13) if p != vac]; n = len(W); rounds = n // 11
    assert all(sorted(w) == list(range(1, 13)) for w in W)
    at = [{p: i // 4 for i, p in enumerate(w)} for w in W]; seat = [{p: i % 4 for i, p in enumerate(w)} for w in W]
    grp = [[tuple(sorted(p for p in w[i:i+4] if p != vac)) for i in (0, 4, 8)] for w in W]
    cp = list(combinations(real, 2)); met = Counter(); spread = gap = pgap = 0
    lane = {p: [0]*3 for p in real}; pos = {p: [0]*4 for p in real}
    for t in range(n):
        for g in grp[t]: met.update(combinations(g, 2))
        v = [met[c] for c in cp]; spread = max(spread, max(v)-min(v))
        for p in real:
            lane[p][at[t][p]] += 1; pos[p][seat[t][p]] += 1
            gap = max(gap, max(lane[p])-min(lane[p])); pgap = max(pgap, max(pos[p])-min(pos[p]))
    assert set(met.values()) == {3*rounds} and len(met) == len(cp), "couples not equal"
    lo, hi = n//3, -(-n//3); plo, phi = n//4, -(-n//4)
    assert all(plo <= c <= phi for p in real for c in pos[p]), "positions"
    m = {"bowlers off balance": sum(any(not lo <= c <= hi for c in lane[p]) for p in real),
         "season lane visits off": sum(max(0, c-hi)+max(0, lo-c) for p in real for c in lane[p]),
         "worst prefix spread": spread, "worst running lane gap": gap,
         "groups repeated": sum(c-1 for c in Counter(g for w in grp for g in w).values()),
         "same lane pair next week": sum(at[t][p] == at[t-1][p] for t in range(1, n) for p in real),
         "couples meeting in consecutive weeks": sum(len(set(a) & set(b))*(len(set(a) & set(b))-1)//2 for t in range(1, n) for a in grp[t-1] for b in grp[t]),
         "lane pairs walked": sum(abs(at[t][p]-at[t-1][p]) for t in range(1, n) for p in real),
         "worst running position gap": pgap}
    if blocks:
        i = clash = exc = off = 0
        for b in blocks:
            c = Counter(e for t in range(i, i+b) for g in grp[t] for e in combinations(g, 2)); clash += sum(x-1 for x in c.values())
            for p in real:
                q = [sum(at[t][p] == l for t in range(i, i+b)) for l in range(3)]
                e = sum(max(0, x-(-(-b//3)))+max(0, b//3-x) for x in q); exc += e; off += e > 0
            i += b
        m["repeat meetings on one pattern"] = clash; m["lane visits off within patterns"] = exc
    return m
if __name__ == "__main__":
    ms = [measure(json.load(open(f))) for f in sys.argv[1:]]
    keys = list(dict.fromkeys(k for m in ms for k in m))
    for k in keys: print(f"{k:40}", *(f"{m.get(k, '-'):>6}" for m in ms))
