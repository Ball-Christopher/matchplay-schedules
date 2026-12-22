"""Automorphism group of a season's groups (forgetting weeks and lanes). autos(B, v) -> generators, order; elements(gens, limit)."""
import json, sys, pynauty
from collections import Counter
def flat(d): return [tuple(sorted(p - 1 for p in x)) for w in d['weeks'] for e in w if e for x in (e['wrapped'] if isinstance(e, dict) else [e])]
def autos(B, v):
    n = v + len(B); adj = {v + i: list(b) for i, b in enumerate(B)}
    col = [set(range(v))] + [s for s in ({v + i for i, b in enumerate(B) if len(b) == k} for k in (2, 3, 4)) if s]
    g = pynauty.Graph(n, adjacency_dict=adj, vertex_coloring=col)
    gens, m, e, orb, no = pynauty.autgrp(g); return [tuple(x[:v]) for x in gens], round(m * 10 ** e)
def elements(gens, v, limit=20000):
    G = {tuple(range(v))}; fr = list(G)
    while fr and len(G) < limit:
        nf = []
        for h in fr:
            for k in gens:
                q = tuple(k[x] for x in h)
                if q not in G: G.add(q); nf.append(q)
        fr = nf
    return G
def order(s):
    q = s; n = 1
    while any(i != x for i, x in enumerate(q)): q = tuple(s[x] for x in q); n += 1
    return n
def ctype(s):
    seen = set(); c = Counter()
    for i in range(len(s)):
        if i in seen: continue
        n = 0
        while i not in seen: seen.add(i); i = s[i]; n += 1
        c[n] += 1
    return tuple(sorted(c.items()))
if __name__ == '__main__':
    for f in sys.argv[1:]:
        d = json.load(open(f)); B = flat(d); g, o = autos(B, d['players']); E = elements(g, d['players'])
        c = Counter((order(s), ctype(s), sum(tuple(sorted(s[x] for x in b)) == b for b in B)) for s in E); print(f.split('/')[-1], 'order', o); [print('   ', k, n) for k, n in sorted(c.items())]
