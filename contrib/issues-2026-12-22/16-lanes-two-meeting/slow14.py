"""Slow, separate check of exact14's round-1 table: all 24^4 layouts of the published round 1 with week 1 fixed."""
from itertools import permutations, product; from collections import Counter
R = [l.split() for l in open('tmp/p14_1.txt').read().split('\n')[1:6]]; G = []
for l in R:
    x = list(map(int, l)); i = 0; w = []
    for _ in range(4):
        assert x[i] == 1; s = x[i + 1]; w.append(x[i + 2:i + 2 + s]); i += 2 + s
    G.append(w)
B = [b for b in range(14) if any(b in g and len(g) == 2 for w in G for g in w)]; P = list(permutations(range(4))); seen = {}; seen_raw = set()
def add(c, w, p):
    c = [list(r) for r in c]
    for g, l in zip(w, p):
        for b in g: c[b][l] += 1
    return c
def rec(c, k):
    if k == 5:
        t = tuple(map(tuple, c)); q = sum(max(0, x - 2) + (x == 0) for r in t for x in r)
        if t in seen_raw: return
        seen_raw.add(t); key = min((tuple(sorted(tuple(t[b][i] for i in p) for b in B)), tuple(sorted(tuple(t[b][i] for i in p) for b in range(14) if b not in B))) for p in P); seen[key] = q; return
    for p in P:
        d = add(c, G[k], p)
        if max(max(r) for r in d) <= 3: rec(d, k + 1)
rec(add([[0] * 4 for _ in range(14)], G[0], range(4)), 1); print(sorted(Counter(q for q in seen.values() if q <= 24).items()))
