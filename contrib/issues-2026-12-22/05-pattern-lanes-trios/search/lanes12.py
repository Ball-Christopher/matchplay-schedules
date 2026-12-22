"""Sort the rounds listed by rounds12 into types (canonical forms, pynauty) and find the least pattern excess of each type with exact
season lanes (CP-SAT).  The order of weeks inside a pattern and of the patterns does not affect the excess.
usage: lanes12.py d12.txt seconds_per_type"""
import sys, json
from collections import Counter
import pynauty
from ortools.sat.python import cp_model
C, D = {}, []
for x in open(sys.argv[1]):
    a = x.split()
    if a[0] == 'C': q = list(map(int, a[2:])); C[int(a[1])] = [tuple(q[i:i + 3]) for i in range(0, 12, 3)]
    else: q = list(map(int, a[1:])); D.append((q[:3], q[3:7], q[7:]))
def cert(d):                     # canonical form of bowlers / trios / weeks / patterns, the pattern lengths told apart by colour
    adj, nt, nw = {}, 12, 12 + 44; pat = [12 + 44 + 11 + i for i in range(3)]
    for i, b in enumerate(d):
        for w in b:
            adj[nw] = [pat[i]]
            for t in C[w]: adj[nt] = list(t) + [nw]; nt += 1
            nw += 1
    g = pynauty.Graph(70, adjacency_dict=adj, vertex_coloring=[set(range(12)), set(range(12, 56)), set(range(56, 67)), {pat[0]}, set(pat[1:])])
    return pynauty.certificate(g), pynauty.autgrp(g)[1:3]
types = []
for d in D:
    h, au = cert(d)
    for t in types:
        if t[1] == h: t[3] += 1; break
    else: types.append([au, h, d, 1])
print(len(D), 'rounds,', len(types), 'types', flush=True)
def lanes(d, tl, season=True, patterns=(0, 1, 2)):
    m = cp_model.CpModel(); ex = []; V = [Counter() for _ in range(12)]; tot = {}
    Z = {}
    for i, b in enumerate(d):
        if i not in patterns: continue
        cnt = {(p, l): [] for p in range(12) for l in range(4)}
        for w in b:
            z = {(t, l): m.NewBoolVar('') for t in C[w] for l in range(4)}; Z[i, w] = z
            for t in C[w]: m.AddExactlyOne(z[t, l] for l in range(4))
            for l in range(4): m.AddExactlyOne(z[t, l] for t in C[w])
            for (t, l), v in z.items():
                for p in t: cnt[p, l].append(v); tot.setdefault((p, l), []).append(v)
        lo, hi = len(b) // 4, -(-len(b) // 4)
        for c in cnt.values():
            e = m.NewIntVar(0, 3, ''); m.Add(e >= sum(c) - hi); ex.append(e)
            if lo: f = m.NewBoolVar(''); m.Add(f >= lo - sum(c)); ex.append(f)
    if season:
        for c in tot.values(): m.Add(sum(c) >= 2); m.Add(sum(c) <= 3)
    first = next(iter(Z.values()))                       # lane pairs may be renamed: pin one week
    for l, t in enumerate(sorted({t for t, _ in first})): m.Add(first[t, l] == 1)
    m.Minimize(sum(ex)); s = cp_model.CpSolver(); s.parameters.num_workers = 2; s.parameters.max_time_in_seconds = tl
    r = s.Solve(m); name = s.StatusName(r)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return name, None, s.BestObjectiveBound(), None
    return name, int(s.ObjectiveValue()), s.BestObjectiveBound(), [[[t for l in range(4) for t in C[w] if s.Value(Z[i, w][t, l])] for w in b] for i, b in enumerate(d) if i in patterns]
res = []
for i, (G, h, d, k) in enumerate(types):
    trios = Counter(t for b in d for w in b for t in C[w]); single = [lanes(d, 60, False, (j,))[:2] for j in range(3)]
    r = lanes(d, float(sys.argv[2])); print('type', i, 'symmetries %d' % round(G[0] * 10 ** G[1]), 'rounds', k, 'repeated trios', sum(c - 1 for c in trios.values()), 'each pattern alone (3,4,4 weeks)', single, 'season exact:', r[:3], flush=True)
    if r[3]: res.append((r[1], r[0], i, r[3]))
if res:
    json.dump([[t[2][1], t[2][2], t[2][0]] for i, t in enumerate(types) if any(x[2] == i and x[0] == min(y[0] for y in res) for x in res)], open('types27.json', 'w'))
    e, st, i, W = min(res, key=lambda x: x[0])
    json.dump({"players": 12, "group": 3, "rounds": 1, "lambda": 2, "blocks": [4, 4, 3], "method": "type %d of the complete list of 4+4+3 rounds; excess %d" % (i, e), "weeks": [[p + 1 for t in w for p in t] for b in (W[1], W[2], W[0]) for w in b]}, open('best12.json', 'w'))
