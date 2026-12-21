"""12 bowlers in fours: EVERY possible first week of round 2 (all 34,650 lane-labelled weeks), whatever comes after it.
For each file: which (same lane, repeat meetings) pairs at the change of round allow a rainbow week, i.e. position gap 1. Standard library only."""
import json, os, sys
from itertools import combinations
from collections import Counter
H = os.path.dirname(os.path.abspath(__file__)); R = H+"/../../../4way/"
for f in ("v12_x2", "v12_moves_x2"):
    W = json.load(open(R+f+".json"))["weeks"][:11]; seat = {p: Counter() for p in range(1, 13)}
    for w in W:
        for i, p in enumerate(w): seat[p][i % 4] += 1
    miss = {p: min(range(4), key=lambda q: seat[p][q]) for p in seat}; assert all(seat[p][miss[p]] == 2 for p in seat)
    last = [set(W[-1][i:i+4]) for i in (0, 4, 8)]; al, rb = Counter(), Counter(); P = set(range(1, 13))
    for a in combinations(sorted(P), 4):
        for b in combinations(sorted(P-set(a)), 4):
            w = [set(a), set(b), P-set(a)-set(b)]
            o = [[len(x & y) for y in last] for x in w]; key = (sum(o[i][i] for i in range(3)), sum(z*(z-1)//2 for r in o for z in r)); al[key] += 1
            if all(len({miss[p] for p in g}) == 4 for g in w): rb[key] += 1
    print(f, "missing position classes", [sorted(p for p in P if miss[p] == q) for q in range(4)], "last week", [sorted(g) for g in last])
    print("  weeks", sum(al.values()), "rainbow", sum(rb.values())); print("  totals of 6: all    ", {k: v for k, v in sorted(al.items()) if sum(k) == 6}); print("               rainbow", {k: v for k, v in sorted(rb.items()) if sum(k) == 6}, "\n  (0, x) and (1, x) rainbow", {k: v for k, v in sorted(rb.items()) if k[0] < 2})
