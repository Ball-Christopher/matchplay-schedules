"""Control for routes_copy.cpp with doubles: a published 32-bowler draw in 11 weeks (1/0/10) and its symmetry of order two.
Writes the job (group sizes only) and the seats of K couples from the draw; the program must find the rest.
usage: routes_control.py draw.json K seed out      (pynauty)"""
import sys, json, itertools, random
from pynauty import Graph, autgrp
d = json.load(open(sys.argv[1])); K, seed, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
W = [[tuple(sorted(p - 1 for p in g)) for e in w if e is not None for g in (e['wrapped'] if isinstance(e, dict) else [e])] for w in d['weeks']]
V = max(v for w in W for g in w for v in g) + 1; R = len(W); B = [(g, i) for i, w in enumerate(W) for g in w]
g, *_ = autgrp(Graph(V + R + len(B), adjacency_dict={V + R + k: list(b) + [V + i] for k, (b, i) in enumerate(B)}, vertex_coloring=[set(range(V)), set(range(V, V + R)), set(range(V + R, V + R + len(B)))]))
gens = [tuple(x) for x in g]; e = tuple(range(V + R + len(B))); G = {e}; q = [e]
for x in q:
    for h in gens:
        y = tuple(h[i] for i in x)
        if y not in G: G.add(y); q.append(y)
inv = sorted(x for x in G if x != e and all(x[x[i]] == i for i in range(V))); s = inv[0]; fx = [v for v in range(V) if s[v] == v]
print('symmetries', len(G), 'of order two', len(inv), 'fixed bowlers', len(fx), 'fixed weeks', sum(s[V + i] == i + V for i in range(R)), file=sys.stderr)
ax = [v for v in range(V) if v < s[v]]; weeks = []; done = set()
for i in range(R):
    j = s[V + i] - V
    if i in done: continue
    done |= {i, j}; bl = []; seen = set()
    for g in W[i]:
        h = tuple(sorted(s[v] for v in g))
        if h in seen: continue
        seen.add(g); mask = sum(1 << fx.index(v) for v in g if v in fx); mv = [v for v in g if v not in fx]; ty = len(g)
        if i == j and h == g:
            if mv: bl.append(((len(mv) // 2, 2, mask, ty), mv))
        else: bl.append(((len(mv), 1, mask, ty), mv))
    rnd = random.Random(seed * 100 + i); rnd.shuffle(bl); bl.sort(key=lambda x: x[0]); weeks.append((i == j, bl))
weeks.sort(key=lambda w: (not w[0], [b[0] for b in w[1]]))
f, F = len(fx), sum(w[0] for w in weeks)
with open(out + '.job', 'w') as o:
    print(f'JOB {V} {f} {F} {len(ax)} 0 {len(weeks)}', file=o)
    for t, bl in weeks: print(int(t), len(bl), ' '.join('%d %d %d %d' % b[0] for b in bl), file=o)
    print(1, 0, sep='\n', file=o)
random.Random(seed).shuffle(ax); seats = {a: [] for a in ax}; k = 0
for t, bl in weeks:
    for (cap, mt, *_), mv in bl:
        for a in ax: seats[a] += [k] * ((a in mv) + (s[a] in mv) if not (mt == 2) else int(a in mv))
        k += 1
with open(out + '.known', 'w') as o:
    print(K, file=o)
    for a in ax[:K]: print(len(seats[a]), *sorted(seats[a]), file=o)
print('blocks', k, 'couples', len(ax), file=sys.stderr)
