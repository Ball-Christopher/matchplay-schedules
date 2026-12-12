"""Joint cyclic-quotient search: weekly groups AND exact lanes (CP-SAT).
Like cyc.py, but g also permutes the lane pairs with the given cycles, and every block carries its lane.
usage: cycl.py out.json CYCLES LANECYCLES a2 a3 a4 TIME WORKERS SEED  L:p,t,f ...
Optional env FIX=file.json : keep the blocks of an earlier cyc.py solution (lanes only).
Optional env WRAP=1 : two 2-way matches may share a lane pair.
Optional env SOFT=1 : minimise bowler orbits off balance instead of forcing exact lanes."""
import sys, json, time, os
from itertools import combinations
from math import lcm
from collections import defaultdict
from ortools.sat.python import cp_model
def cycles(a):
    r = []
    for t in a.split(','):
        s, k = map(int, t.split('x')); r += [s] * k
    return r
out = sys.argv[1]; cyc = cycles(sys.argv[2]); lcyc = cycles(sys.argv[3])
A = dict(zip((2, 3, 4), map(int, sys.argv[4:7]))); tl = float(sys.argv[7]); nw = int(sys.argv[8]); seed = int(sys.argv[9])
specs = [(int(a.split(':')[0]), tuple(map(int, a.split(':')[1].split(',')))) for a in sys.argv[10:]]
m = lcm(*cyc, *lcyc, *[L for L, _ in specs]); v = sum(cyc); R = sum(L for L, _ in specs); G = sum(lcyc)
def maker(cyc):
    start = []; orb = []
    for i, s in enumerate(cyc): start.append(len(orb)); orb += [i] * s
    return start, orb, (lambda p, i: start[orb[p]] + (p - start[orb[p]] + i) % cyc[orb[p]])
start, orb, g = maker(cyc); lstart, lorb, h = maker(lcyc)
for s, i in ((2, 0), (3, 1), (4, 2)): assert sum(L * w[i] for L, w in specs) * s == A[s] * v, s
assert all(2 * w[0] + 3 * w[1] + 4 * w[2] == v for _, w in specs) and A[2] + 2 * A[3] + 3 * A[4] == v - 1
porb = {}; po = []
for pq in combinations(range(v), 2):
    if pq in porb: continue
    O = {tuple(sorted((g(pq[0], i), g(pq[1], i)))) for i in range(m)}
    for q in O: porb[q] = len(po)
    po.append(len(O))
fix = None; WRAP = bool(os.environ.get('WRAP'))
if os.environ.get('FIX'):
    fx = json.load(open(os.environ['FIX']))['weeks']; fix = []; i = 0
    for L, _ in specs: fix.append({tuple(sorted(p - 1 for p in b)) for b in fx[i]}); i += L
M = cp_model.CpModel(); cov = defaultdict(list); fmt = defaultdict(list); wv = []; vis = defaultdict(list)
for wi, (L, w) in enumerate(specs):
    inc = defaultdict(list); cnt = defaultdict(list); X = []; n = m // L; onlane = defaultdict(list)
    for s in (2, 3, 4):
        if not w[s - 2]: continue
        for B in combinations(range(v), s):
            if fix and B not in fix[wi]: continue
            im = [tuple(sorted(g(p, L * i) for p in B)) for i in range(n)]; O = sorted(set(im))
            if O[0] != B: continue
            pts = [p for b in O for p in b]
            if len(set(pts)) != len(pts): continue
            pc = defaultdict(int)
            for b in O:
                for q in combinations(b, 2): pc[porb[q]] += L
            if any(c > po[k] for k, c in pc.items()): continue
            per = len(O); oc = defaultdict(int)
            for p in pts: oc[orb[p]] += L
            zs = []
            for l in range(G):
                if h(l, L * per) != l: continue                # stabiliser of B must fix its lane
                place = [(im[i], h(l, L * i)) for i in range(per)]
                load = defaultdict(int)
                for b, a in place: load[a] += 1 if len(b) == 2 and WRAP else 2
                if max(load.values()) > 2: continue
                z = M.NewBoolVar(''); zs.append(z); X.append((z, place))
                for a, c in load.items(): onlane[a].append((z, c))
                # visits over the whole season, charged to orbit representatives of (point, lane)
                for b, a in place:
                    for i in range(L):
                        la = h(a, i)
                        for p in b:
                            q = g(p, i)
                            if q == start[orb[q]]: vis[q, la].append(z)
            if not zs: continue
            if len(zs) == 1: x = zs[0]
            else: x = sum(zs)
            for k, c in pc.items(): cov[k].append((zs, c))
            for p in pts: inc[p] += zs
            cnt[s].append((x, per))
            for o, c in oc.items(): fmt[o, s].append((x, c))
    for p in range(v): M.AddExactlyOne(inc[p])
    for s in (2, 3, 4):
        if w[s - 2]: M.Add(sum(c * x for x, c in cnt[s]) == w[s - 2])
    for l in range(G):
        if WRAP and w[0] > 1:
            if len({c for _, c in onlane[l]}) == 1 and onlane[l][0][1] == 2: M.AddAtMostOne(z for z, _ in onlane[l])
            else: M.Add(sum(c * z for z, c in onlane[l]) <= 2)
        else: (M.AddExactlyOne if sum(w) == G else M.AddAtMostOne)(z for z, _ in onlane[l])
    wv.append((L, X))
for k, n in enumerate(po):
    if all(c == n for _, c in cov[k]): M.AddExactlyOne(z for zs, _ in cov[k] for z in zs)
    else: M.Add(sum(c * z for zs, c in cov[k] for z in zs) == n)
for o, s in enumerate(cyc):
    for k in (2, 3, 4):
        if A[k] or fmt[o, k]: M.Add(sum(c * x for x, c in fmt[o, k]) == A[k] * s)
lo, hi = R // G, -(-R // G); off = []
for o, s in enumerate(cyc):
    b = M.NewBoolVar('') if os.environ.get('SOFT') else None
    if b is not None: off.append(s * b)
    for l in range(G):
        n = sum(vis[start[o], l]); c = (M.Add(n >= lo), M.Add(n <= hi))
        if b is not None: [x.OnlyEnforceIf(b.Not()) for x in c]
if off: M.Minimize(sum(off))
S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = nw; S.parameters.random_seed = seed
t0 = time.time(); st = S.Solve(M)
print(' '.join(sys.argv[2:]), 'wrap' if WRAP else '', 'vars', sum(len(X) for _, X in wv), S.StatusName(st), f'{time.time()-t0:.0f}s', 'off' if off else '', S.ObjectiveValue() if off and st in (2,4) else '', flush=True)
if st in (2, 4):
    weeks = []
    for L, X in wv:
        base = [t for z, pl in X if S.Value(z) for t in pl]
        for i in range(L):
            wk = [None] * G
            for b, a in base:
                q = [g(p, i) + 1 for p in b]; c = h(a, i)
                wk[c] = q if wk[c] is None else {'wrapped': [wk[c], q]}
            weeks.append(wk)
    json.dump({'players': v, 'lane_pairs': G, 'weeks': weeks, 'args': sys.argv[2:]}, open(out, 'w')); print('wrote', out)
