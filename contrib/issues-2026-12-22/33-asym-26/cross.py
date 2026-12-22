"""Cross-check against the 3,403 order-three sets of 13 December (../../asymmetric-2026-12-13/triples.py | quartets).
Each one that also has a symmetry of order two must be among the solutions here, in the file for that symmetry's type.
usage: cross.py designs.txt fixed:q:file[,file...] ...      (pynauty)"""
import sys, glob, itertools, collections
from pynauty import Graph, certificate, autgrp
V = 26
def graph(B): return Graph(V + len(B), adjacency_dict={V + i: list(b) for i, b in enumerate(B)}, vertex_coloring=[set(range(V)), set(range(V, V + len(B)))])
def group(B):
    g, *_ = autgrp(graph(B)); g = [tuple(x[:V]) for x in g]; e = tuple(range(V)); S = {e}; q = [e]
    for x in q:
        for h in g:
            y = tuple(h[i] for i in x)
            if y not in S: S.add(y); q.append(y)
    return S
def types(B):
    T = set()
    for g in group(B):
        if g != tuple(range(V)) and all(g[g[i]] == i for i in range(V)):
            f = sum(g[i] == i for i in range(V)); T.add((f, sum(1 for b in B if tuple(sorted(g[i] for i in b)) == b and not any(g[i] == i for i in b))))
    return T
sets = {}
for l in open(sys.argv[1]):
    x = list(map(int, l.split()))[1:]; B = sorted(tuple(i for i in range(V) if m >> i & 1) for m in x[:52]); sets.setdefault(certificate(graph(B)), B)
print('different order-three sets', len(sets)); want = collections.defaultdict(set)
for c, B in sets.items():
    for t in types(B): want[t].add(c)
mine = collections.defaultdict(set); sample = {}
for a in sys.argv[2:]:
    f, q, pat = a.split(':'); f = int(f)
    for fn in [z for p in pat.split(',') for z in glob.glob(p)]:
        for l in open(fn):
            x = list(map(int, l.split())); B = set()
            for i in range(0, len(x), 4): b = tuple(sorted(x[i:i + 4])); B |= {b, tuple(sorted(p ^ 1 if p < V - f else p for p in b))}
            B = sorted(B); c = certificate(graph(B)); mine[f, int(q)].add(c); sample[c] = B
ran = {(int(a.split(":")[0]), int(a.split(":")[1])) for a in sys.argv[2:]}
for t in sorted(set(want) | set(mine)): print('fixed, q =', t, 'here', len(mine[t]), 'order-three sets of this type', len(want[t]), 'missing here', len(want[t] - mine[t]))
# sets with several symmetries of order two must turn up under every one of their types
miss = sum(c not in mine[t] for c, B in sample.items() for t in types(B) if t in ran); print('types missed among sets found here', miss, 'of', len(sample), 'sets')
