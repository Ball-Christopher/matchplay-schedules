"""Trios rounds with every bowler's lane pairs even inside every oil pattern AND over the season.

v = 3n bowlers, n lane pairs, patterns of n, n and n-1 weeks.  Symmetry Z_m, m = n-1 (odd), sigma: x -> x+1.
  bowlers  Z_m x {a,b,c}  plus three fixed bowlers i, j, k
  lanes    Z_m plus one fixed lane F
  weeks    pattern 1 = base week developed mod m + one fixed week; pattern 2 the same; pattern 3 = a developed base week
Developing a week by s moves bowler x to x+s and lane l to l+s (F stays).
A fixed week is one transversal trio {a_x,b_y,c_z} developed over the m rotating lanes, with {i,j,k} on F.
Conditions (one CP-SAT model for groups and lanes together):
  * every pair orbit in at most one trio of a pattern and in exactly two over the round
  * in every pattern (lane - x) is different for all the bowlers of a class: no lane pair twice in a pattern
  * lane F in a base week holds a transversal trio
usage: starter.py n seed seconds out.json [workers]      EXHAUST prints INFEASIBLE if the family is empty
MULT=u (u of order 3 mod m) also asks for the symmetry a_x -> b_ux -> c_uux, i -> j -> k, lane l -> ul inside every
base week and fixed week.  RELAX=1 drops the lane condition (positive control)."""
import sys, os, json
from itertools import combinations
from ortools.sat.python import cp_model
n, seed, tl, out = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
workers = int(sys.argv[5]) if len(sys.argv) > 5 else 2
m = n - 1; F = m; relax = os.environ.get('RELAX')
fin = [(c, x) for c in range(3) for x in range(m)]; INF = [(3, i) for i in range(3)]
def orb(p, q):
    if p > q: p, q = q, p
    if q[0] == 3: return (p[0], 3, q[1])                 # class c with fixed bowler
    d = (q[1] - p[1]) % m
    return (p[0], q[0], min(d, m - d) if p[0] == q[0] else d)
T = []
for t in combinations(fin + INF, 3):
    if sum(p[0] == 3 for p in t) > 1: continue
    o = [orb(p, q) for p, q in combinations(t, 2)]
    if len(set(o)) == 3: T.append((t, o))
trans = [i for i, (t, o) in enumerate(T) if [p[0] for p in t] == [0, 1, 2]]; ts = set(trans)
ORB = sorted({o for _, os_ in T for o in os_})
mult = int(os.environ.get('MULT', 0)); TI = {t: i for i, (t, o) in enumerate(T)}
img = lambda t: tuple(sorted((3, (x + 1) % 3) if c == 3 else ((c + 1) % 3, x * mult % m) for c, x in t))
M = cp_model.CpModel(); X = []; FX = []; cov = []
for k in range(3):
    x = {(i, l): M.NewBoolVar('') for i in range(len(T)) for l in range(n) if l != F or i in ts}
    for p in fin + INF: M.AddExactlyOne(x[i, l] for (i, l) in x if p in T[i][0])
    for l in range(n): M.AddExactlyOne(x[i, l] for i in range(len(T)) if (i, l) in x)
    f = {(y, z, l): M.NewBoolVar('') for y in range(m) for z in range(m) for l in range(m)} if k < 2 else {}
    if f: M.AddExactlyOne(f.values())
    if not relax:
        for c in range(3):
            for d in range(m):
                e = [x[i, l] for (i, l) in x if l != F for p in T[i][0] if p[0] == c and (l - p[1]) % m == d]
                e += [f[y, z, l] for (y, z, l) in f if (l - (0, y, z)[c]) % m == d]
                (M.AddExactlyOne if k < 2 else M.AddAtMostOne)(e)
    cv = {o: [] for o in ORB}
    for (i, l), b in x.items():
        for o in T[i][1]: cv[o].append(b)
    for (y, z, l), b in f.items():
        for o in (orb((0, 0), (1, y)), orb((0, 0), (2, z)), orb((1, y), (2, z))): cv[o].append(b)
    for o in ORB: M.AddAtMostOne(cv[o])
    if mult:
        for (i, l), b in x.items():
            i2, l2 = TI[img(T[i][0])], (F if l == F else l * mult % m)
            if (i2, l2) != (i, l): M.Add(b == x[i2, l2])
        for (y, z, l), b in f.items():      # {a_0,b_y,c_z} on lane l -> {b_0,c_uy,a_uz} on lane ul; bring a back to 0
            g = f[(-mult * z) % m, (mult * y - mult * z) % m, (mult * l - mult * z) % m]
            if g is not b: M.Add(b == g)
        if k < 2: pass
        X.append(x); FX.append(f); cov.append(cv); continue
    # a base week may be replaced by any of its m translates: put fixed bowler i on lane 0
    M.AddExactlyOne(b for (i, l), b in x.items() if l == 0 and (3, 0) in T[i][0])
    X.append(x); FX.append(f); cov.append(cv)
for o in ORB: M.Add(sum(sum(cv[o]) for cv in cov) == 2)
# which class fixed bowler i misses in pattern k: rename classes so that i=0 misses class k in pattern k
if not mult:
    for k in range(3): M.Add(sum(cov[k][(k, 3, 0)]) == 0)
S = cp_model.CpSolver(); S.parameters.num_workers = workers; S.parameters.max_time_in_seconds = tl; S.parameters.random_seed = seed
S.parameters.log_search_progress = bool(os.environ.get('LOG'))
r = S.Solve(M); print('n', n, 'seed', seed, 'relax', relax, S.StatusName(r), '%.0fs' % S.WallTime(), 'branches', S.NumBranches(), 'conflicts', S.NumConflicts(), flush=True)
if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): sys.exit(1)
num = lambda p: 3 * m + p[1] + 1 if p[0] == 3 else m * p[0] + p[1] + 1
nm = lambda t: '{' + ','.join('ijk'[p[1]] if p[0] == 3 else 'abc'[p[0]] + str(p[1]) for p in t) + '}'
weeks = []; desc = []
for k in range(3):
    base = {l: T[i][0] for (i, l), b in X[k].items() if S.Value(b)}
    for s in range(m):
        w = [None] * n
        for l, t in base.items(): w[F if l == F else (l + s) % m] = [num(p if p[0] == 3 else (p[0], (p[1] + s) % m)) for p in t]
        weeks.append([p for t in w for p in t])
    desc.append('pattern %d base week ' % (k + 1) + ' '.join(nm(base[l]) for l in range(n)))
    for (y, z, l), b in FX[k].items():
        if S.Value(b):
            w = [None] * n; w[F] = [num(p) for p in INF]
            for s in range(m): w[(l + s) % m] = [num((0, s)), num((1, (y + s) % m)), num((2, (z + s) % m))]
            weeks.append([p for t in w for p in t]); desc.append('fixed week {a0,b%d,c%d} on lane %d developed, {i,j,k} on the last lane' % (y, z, l))
json.dump({"players": 3 * n, "group": 3, "rounds": 1, "lambda": 2, "blocks": [n, n, m], "weeks": weeks,
  "method": "Points Z_%d x {a,b,c} (bowler = %d*class + x + 1) plus three fixed bowlers i,j,k (%d-%d); x -> x+1 rotates lane pairs 1-%d and fixes lane pair %d. Trios in lane order, each base week developed mod %d: " % (m, m, 3*m+1, 3*m+3, m, n, m) + '; '.join(desc) + '.'}, open(out, 'w'))
