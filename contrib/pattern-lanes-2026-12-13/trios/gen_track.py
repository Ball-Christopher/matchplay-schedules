"""Designs on Z_n x C classes (n odd, v = n*C bowlers, bowler = n*class + x + 1) whose lane
pairs form C/3 tracks of n lanes; x -> x+1 fixes every pattern and rotates each track.

Weeks: base weeks developed mod n (n weeks each) and invariant weeks (made of pure
class trios {c_0..} (n=3 only) and transversal trio orbits).  A pattern is some whole
orbits plus some invariant weeks, so "no couple twice in a pattern" is "no pair-orbit
twice in a pattern".  Lanes: a base trio on lane (track, g) moves to (track, g+1) each
week; invariant weeks have free lanes.  The model demands, for every bowler and lane
pair, floor/ceil visits in every pattern and over the season, so excess is zero by
construction.  One CP-SAT model for the groups and the lanes together.

usage: gen_track.py n C "b1,i1 b2,i2 b3,i3" seed seconds out.json [workers]
   (b = base weeks, i = invariant weeks of each pattern)
   18 bowlers 8+5+4:  gen_track.py 3 6 "2,2 1,2 1,1" ...
   30 bowlers 14+9+6: gen_track.py 5 6 "2,4 1,4 1,1" ..."""
import sys, json, os
from itertools import combinations
from ortools.sat.python import cp_model
n, C = int(sys.argv[1]), int(sys.argv[2]); spec = [tuple(map(int, s.split(','))) for s in sys.argv[3].split()]
seed, tl, out = int(sys.argv[4]), float(sys.argv[5]), sys.argv[6]; workers = int(sys.argv[7]) if len(sys.argv) > 7 else 1
v, L = n * C, n * C // 3; W = sum(b * n + i for b, i in spec); assert W == v - 1 and n % 2 == 1
pts = [(c, u) for c in range(C) for u in range(n)]
def orbit(p, q):
    if p > q: p, q = q, p
    d = (q[1] - p[1]) % n
    if p[0] == q[0]: d = min(d, n - d)
    return (p[0], q[0], d)
ORB = sorted({orbit(p, q) for p, q in combinations(pts, 2)})
T = list(combinations(pts, 3)); TI = {t: i for i, t in enumerate(T)}
sh = lambda t, i: tuple(sorted((c, (u + i) % n) for c, u in t))
rot = lambda l, i: (l // n) * n + (l % n + i) % n            # lane l after i weeks
by_pt = {p: [i for i, t in enumerate(T) if p in t] for p in pts}
pairs_of = [[orbit(p, q) for p, q in combinations(t, 2)] for t in T]
m = cp_model.CpModel()
cover = [{o: [] for o in ORB} for _ in spec]                 # terms in thirds... units of 1/n orbit
weeks = []                                                   # (kind, sel, lane vars, pattern)
for k, (nb, ni) in enumerate(spec):
    for j in range(nb + ni):
        isbase = j < nb
        sel = [m.NewBoolVar('') for _ in T]
        zl = [[m.NewBoolVar('') for l in range(L)] for _ in T]
        for i in range(len(T)): m.Add(sum(zl[i]) == sel[i])
        for l in range(L): m.AddExactlyOne(zl[i][l] for i in range(len(T)))
        for p in pts: m.AddExactlyOne(sel[i] for i in by_pt[p])
        if not isbase:
            for i, t in enumerate(T):
                i2 = TI[sh(t, 1)]
                if i2 != i: m.Add(sel[i] == sel[i2])
        for i in range(len(T)):
            for o in pairs_of[i]: cover[k][o].append((n if isbase else 1, sel[i]))
        weeks.append((isbase, sel, zl, k))
for o in ORB:
    for k in range(len(spec)): m.Add(sum(c * x for c, x in cover[k][o]) <= n)
    m.Add(sum(c * x for k in range(len(spec)) for c, x in cover[k][o]) == 2 * n)
for i in range(len(T)): m.AddAtMostOne(w[1][i] for w in weeks)     # no repeated trios
# symmetry: equal-role weeks of a pattern are interchangeable -> order by the trio of bowler 1
idx0 = by_pt[(0, 0)]
for a in range(len(weeks) - 1):
    A, B = weeks[a], weeks[a + 1]
    if A[0] == B[0] and A[3] == B[3]:
        m.Add(sum(r * A[1][i] for r, i in enumerate(idx0)) < sum(r * B[1][i] for r, i in enumerate(idx0)))
# lanes: visits[k][p][l] as linear expressions
def visits(wk, p, l):
    isbase, sel, zl, k = wk
    if not isbase: return [zl[i][l] for i in by_pt[p]]
    c, x = p
    return [zl[i][rot(l, -s)] for s in range(n) for i in by_pt[(c, (x - s) % n)]]      # week s: base trio of (c, x-s), on lane l-s
for p in pts:
    if os.environ.get('NOLANES'): break        # groups only (to see whether the family has designs at all)
    for l in range(L):
        tot = []
        for k, (nb, ni) in enumerate(spec):
            b = nb * n + ni; e = [x for wk in weeks if wk[3] == k for x in visits(wk, p, l)]
            m.Add(sum(e) >= b // L); m.Add(sum(e) <= -(-b // L)); tot += e
        m.Add(sum(tot) >= W // L); m.Add(sum(tot) <= -(-W // L))
sv = cp_model.CpSolver(); sv.parameters.num_workers = workers; sv.parameters.max_time_in_seconds = tl; sv.parameters.random_seed = seed
import os
sv.parameters.log_search_progress = bool(os.environ.get('LOG'))
r = sv.Solve(m)
print('gen_track', n, C, spec, 'seed', seed, sv.StatusName(r), 'time %.1f' % sv.WallTime(), flush=True)
if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): sys.exit(1)
num = lambda p: n * p[0] + p[1] + 1
name = lambda t: '{' + ','.join(chr(97 + c) + str(u) for c, u in t) + '}'
outw = []; desc = []
for isbase, sel, zl, k in weeks:
    base = {}
    for i in range(len(T)):
        if sv.Value(sel[i]): base[next(l for l in range(L) if sv.Value(zl[i][l]))] = T[i]
    for s in range(n if isbase else 1):
        w = [None] * L
        for l, t in base.items(): w[rot(l, s)] = tuple(sorted(num(q) for q in sh(t, s)))
        outw.append(w)
    desc.append('pattern %d %s: %s' % (k + 1, 'base week (developed mod %d)' % n if isbase else 'invariant week', ' '.join(name(base[l]) for l in range(L))))
blocks = [nb * n + ni for nb, ni in spec]
json.dump({"players": v, "group": 3, "lambda": 2, "blocks": blocks, "weeks": [[x for t in w for x in t] for w in outw],
           "method": ('Points Z_%d x %d classes (bowler = %d*class + x + 1), lane pairs in %d tracks of %d; x -> x+1 rotates each track. ' % (n, C, n, L // n, n))
                     + 'Trios listed in lane order. ' + ' | '.join(desc) + '. Groups and lanes found together by CP-SAT (gen_track.py %s "%s" seed %d).' % (sys.argv[1] + ' ' + sys.argv[2], sys.argv[3], seed)},
          open(out, 'w'), indent=1)
