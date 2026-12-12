"""Cyclic-quotient search for regular hybrid seasons with weeks of mixed shape (CP-SAT).
g acts on points with the given cycle lengths and on weeks in orbits of given lengths.
usage: cyc.py out.json CYCLES a2 a3 a4 TIME WORKERS SEED  L:p,t,f [L:p,t,f ...]
  CYCLES e.g. 3x8 or 7x3,1x3 (length x count); L = length of that orbit of weeks;
  p,t,f = pairs, trios, fours in each week of the orbit."""
import sys, json, time
from itertools import combinations
from math import lcm
from collections import defaultdict
from ortools.sat.python import cp_model
out = sys.argv[1]; cyc = []
for t in sys.argv[2].split(','):
    s, k = map(int, t.split('x')); cyc += [s] * k
A = dict(zip((2, 3, 4), map(int, sys.argv[3:6]))); tl = float(sys.argv[6]); nw = int(sys.argv[7]); seed = int(sys.argv[8])
specs = [(int(a.split(':')[0]), tuple(map(int, a.split(':')[1].split(',')))) for a in sys.argv[9:]]
m = lcm(*cyc, *[L for L, _ in specs]); v = sum(cyc); R = sum(L for L, _ in specs)
start = []; orb = []
for i, s in enumerate(cyc): start.append(len(orb)); orb += [i] * s
def g(p, i): o = orb[p]; return start[o] + (p - start[o] + i) % cyc[o]
for s, i in ((2, 0), (3, 1), (4, 2)): assert sum(L * w[i] for L, w in specs) * s == A[s] * v, s
assert all(2 * w[0] + 3 * w[1] + 4 * w[2] == v for _, w in specs) and A[2] + 2 * A[3] + 3 * A[4] == v - 1
porb = {}; po = []
for pq in combinations(range(v), 2):
    if pq in porb: continue
    O = {tuple(sorted((g(pq[0], i), g(pq[1], i)))) for i in range(m)}
    for q in O: porb[q] = len(po)
    po.append(len(O))
M = cp_model.CpModel(); cov = defaultdict(list); fmt = defaultdict(list); wv = []
for wi, (L, w) in enumerate(specs):
    inc = defaultdict(list); cnt = defaultdict(list); X = []; n = m // L
    for s in (2, 3, 4):
        if not w[s - 2]: continue
        for B in combinations(range(v), s):
            O = {tuple(sorted(g(p, L * i) for p in B)) for i in range(n)}
            if min(O) != B: continue
            pts = [p for b in O for p in b]
            if len(set(pts)) != len(pts): continue
            pc = defaultdict(int)
            for b in O:
                for q in combinations(b, 2): pc[porb[q]] += L
            # pc counts pairs of that orbit used over the whole season; may not exceed the orbit size
            if any(c > po[k] for k, c in pc.items()): continue
            x = M.NewBoolVar(''); X.append((x, O)); cnt[s].append((x, len(O)))
            for k, c in pc.items(): cov[k].append((x, c))
            done = set()
            for p in pts:
                inc[p].append(x)
            oc = defaultdict(int)
            for p in pts: oc[orb[p]] += L
            for o, c in oc.items(): fmt[o, s].append((x, c))
    for p in range(v): M.AddExactlyOne(inc[p])
    for s in (2, 3, 4):
        if w[s - 2]: M.Add(sum(c * x for x, c in cnt[s]) == w[s - 2])
    wv.append((L, X))
for k, n in enumerate(po):
    if all(c == n for _, c in cov[k]): M.AddExactlyOne(x for x, _ in cov[k])
    else: M.Add(sum(c * x for x, c in cov[k]) == n)
for o, s in enumerate(cyc):
    for k in (2, 3, 4):
        if A[k] or fmt[o, k]: M.Add(sum(c * x for x, c in fmt[o, k]) == A[k] * s)
S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = nw; S.parameters.random_seed = seed
t0 = time.time(); st = S.Solve(M)
print(' '.join(sys.argv[2:]), 'vars', sum(len(X) for _, X in wv), S.StatusName(st), f'{time.time()-t0:.0f}s', flush=True)
if st in (2, 4):
    weeks = []
    for L, X in wv:
        base = [b for x, O in X if S.Value(x) for b in O]
        for i in range(L): weeks.append([[g(p, i) + 1 for p in b] for b in base])
    json.dump({'players': v, 'weeks': weeks, 'args': sys.argv[2:]}, open(out, 'w')); print('wrote', out)
