"""Symmetry groups of the seasons found, against the counting tables in actions.py"""
import glob, json, collections, pynauty, layout, actions
from classes import graph
C = collections.Counter(); el = collections.Counter()
for f in sorted(glob.glob('seasons/r*.json')):
    g = pynauty.autgrp(graph(json.load(open(f))['weeks']))[0]; G = layout.close([tuple(x) for x in g]); o = []
    for x in G:
        k, y = 1, x
        while y != G[0]: y = tuple(x[i] for i in y); k += 1
        o.append(k); fx = (sum(x[i] == i for i in range(24)), sum(x[i] == i for i in range(88, 97)))
        if k in (2, 3): el[k, fx] += 1; assert fx in {2: actions.T2, 3: actions.T3}[k], (f, k, fx)
    n = str(sorted(collections.Counter(o).items())); C[n] += 1; print(f, 'order', len(G), 'elements by order', n)
print(C, el)
