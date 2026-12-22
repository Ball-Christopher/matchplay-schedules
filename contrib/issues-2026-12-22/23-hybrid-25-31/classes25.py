"""usage: classes25.py z5.log out_dir. Sorts the Z5 solutions into classes under the 1.5 million relabellings that keep the symmetry
(track permutations, multipliers, a rotation of each track); writes one season per class."""
import sys, json, itertools, os, numpy as np
from collections import Counter
os.makedirs(sys.argv[2], exist_ok=True)
def season(l):
    b = [(t[0], tuple(map(int, t[2:].split(',')))) for t in l.split()[1:]]
    return [[tuple(p // 5 * 5 + (p + i) % 5 for p in g) for k, g in b if k == K] for K in 'AB' for i in range(5)]
def inv(W):
    # colour refinement on bowlers/groups/weeks, individualising each bowler in turn
    G = [(w, len(g), g) for w, wk in enumerate(W) for g in wk]; res = []
    for x in range(25):
        c = [int(p == x) for p in range(25)]; wc = [0] * 10; gc = [0] * len(G)
        for _ in range(5):
            gc = [hash((wc[w], s, tuple(sorted(c[p] for p in g)))) for w, s, g in G]
            wc = [hash((wc[w], tuple(sorted(gc[i] for i, t in enumerate(G) if t[0] == w)))) for w in range(10)]
            gc = [hash((gc[i], wc[G[i][0]])) for i in range(len(G))]
            inc = [[] for _ in range(25)]
            for i, t in enumerate(G):
                for p in t[2]: inc[p].append(gc[i])
            c = [hash((c[p], tuple(sorted(inc[p])))) for p in range(25)]
        res.append(hash(tuple(sorted(c))))
    return hash(tuple(sorted(res)))
seen = Counter()
for l in open(sys.argv[1]):
    if not l.startswith('SOLUTION'): continue
    W = season(l); k = inv(W)
    if not seen[k]: json.dump({'weeks': [[[p + 1 for p in g] for g in w] for w in W], 'symmetry': 'Z5 on bowlers and weeks'}, open(f'{sys.argv[2]}/c{len(seen)}.json', 'w'))
    seen[k] += 1
print(len(seen), 'classes at least (colour refinement), sizes', sorted(seen.values()))
