"""Distinct foursome sets with a symmetry of order two, one line each: fixed bowlers, q, size of the symmetry group, then one foursome
from each swapped pair (bowlers 2a and 2a+1 swap; the last `fixed` stay). Also counts all sets with any symmetry, using the 3,403 order-three sets.
usage: sets.py designs.txt out fixed:q:files ...   (pynauty)"""
import sys, glob, collections
from pynauty import Graph, certificate, autgrp
V = 26
def graph(B): return Graph(V + len(B), adjacency_dict={V + i: list(b) for i, b in enumerate(B)}, vertex_coloring=[set(range(V)), set(range(V, V + len(B)))])
seen = {}
with open(sys.argv[2], 'w') as o:
    for a in sys.argv[3:]:
        f, q, p = a.split(':'); f = int(f)
        for l in (l for fn in sorted(glob.glob(p)) for l in open(fn)):
            x = list(map(int, l.split())); R = [tuple(sorted(x[i:i + 4])) for i in range(0, len(x), 4)]
            B = sorted({c for b in R for c in (b, tuple(sorted(y ^ 1 if y < V - f else y for y in b)))}); c = certificate(graph(B))
            if c in seen: continue
            g = autgrp(graph(B)); seen[c] = round(g[1] * 10 ** g[2]); print(f, q, seen[c], *[''.join(chr(97 + y) for y in b) for b in R], file=o)
three = {}
for l in open(sys.argv[1]):
    B = sorted(tuple(i for i in range(V) if m >> i & 1) for m in list(map(int, l.split()))[1:53]); c = certificate(graph(B))
    if c not in three: g = autgrp(graph(B)); three[c] = round(g[1] * 10 ** g[2])
print('order two', len(seen), 'order three', len(three), 'both', len(set(seen) & set(three)), 'any symmetry', len(set(seen) | set(three)))
print('group orders', sorted(collections.Counter({**three, **seen}.values()).items()))
