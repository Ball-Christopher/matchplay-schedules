"""Lane-rotating designs on Z_L x {a,b,c} (L even), with the oil split built in.

Weeks: base week Q0 developed mod L (L weeks), base week P0 developed mod L (L weeks),
and L-1 invariant weeks {a_i, b_(i+x), c_(i+y)}.
Patterns:  1 = Q0..Q(L-1) + n1 invariant weeks      (every pair-orbit at most once)
           2 = P0..P(L/2-1) + n2 invariant weeks
           3 = P(L/2)..P(L-1) + n3 invariant weeks
P0 holds each antipodal pair-orbit {x, x+L/2} once, so P_i clashes only with P_(i+L/2).
Bowler number = L*class + x + 1.

usage: gen_rot.py L n1 n2 n3 seed seconds out.json [workers]
Only the groups are made here (lanes are whatever order the trios come out in)."""
import sys, json, random
from itertools import combinations
from ortools.sat.python import cp_model
L, n1, n2, n3, seed, tl, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6]), sys.argv[7]
workers = int(sys.argv[8]) if len(sys.argv) > 8 else 1
assert n1 + n2 + n3 == L - 1
H = L // 2
pts = [(c, u) for c in range(3) for u in range(L)]
def orbit(p, q):
    if p > q: p, q = q, p
    (c1, u1), (c2, u2) = p, q
    d = (u2 - u1) % L
    if c1 == c2: d = min(d, L - d)
    return (c1, c2, d)
ORB = sorted({orbit(p, q) for p, q in combinations(pts, 2)})
anti = {o for o in ORB if o[0] == o[1] and o[2] == H}
T = list(combinations(pts, 3))
rnd = random.Random(seed)
m = cp_model.CpModel()
def base():
    b = [m.NewBoolVar('') for _ in T]
    for p in pts: m.AddExactlyOne(b[i] for i, t in enumerate(T) if p in t)
    n = {o: [] for o in ORB}
    for i, t in enumerate(T):
        for p, q in combinations(t, 2): n[orbit(p, q)].append(b[i])
    return b, n
P, nP = base(); Q, nQ = base()
I = [{(x, y): m.NewBoolVar('') for x in range(L) for y in range(L)} for _ in range(3)]
inv = [{o: [] for o in ORB} for _ in range(3)]
for k in range(3):
    for (x, y), var in I[k].items():
        for o in ((0, 1, x), (0, 2, y), (1, 2, (y - x) % L)): inv[k][o].append(var)
    m.Add(sum(I[k].values()) == (n1, n2, n3)[k])
if L % 3 == 0:      # the week of pure triangles {c_i, c_(i+L/3), c_(i+2L/3)} is invariant too
    for k in range(3):
        I[k]['tri'] = m.NewBoolVar('')
        for c in range(3): inv[k][(c, c, L // 3)].append(I[k]['tri'])
        m.Add(sum(I[k].values()) == (n1, n2, n3)[k])
for xy in I[0]: m.AddAtMostOne(I[k][xy] for k in range(3))          # no repeated invariant week
for o in ORB:
    if o in anti:
        m.Add(sum(nQ[o]) == 0); m.Add(sum(nP[o]) == 1)
        continue
    m.Add(sum(nQ[o]) + sum(inv[0][o]) <= 1)                          # pattern 1 clash-free
    # P0 may hold an orbit twice only at offset L/2 (then P_i meets P_(i+L/2) there as well)
    g = [m.NewBoolVar('') for _ in range(H)]
    for i, t in enumerate(T):
        for p, q in combinations(t, 2):
            if orbit(p, q) == o:
                if p > q: p, q = q, p
                key = p[1] if (o[0] != o[1] or (q[1] - p[1]) % L == o[2]) else q[1]
                m.AddImplication(P[i], g[key % H])
    m.AddAtMostOne(g)
    hasP = m.NewBoolVar(''); m.AddMaxEquality(hasP, g)
    m.Add(hasP + sum(inv[1][o]) <= 1); m.Add(hasP + sum(inv[2][o]) <= 1)
    m.Add(sum(nP[o]) + sum(nQ[o]) + sum(sum(inv[k][o]) for k in range(3)) == 2)
# symmetry: the P0 trio holding the antipodal pair of class a is {a0, aH, .}
m.AddExactlyOne(P[i] for i, t in enumerate(T) if (0, 0) in t and (0, H) in t)
# no trio orbit used by both base weeks, nor a base trio that is an invariant-week trio
for i, t in enumerate(T):
    m.AddAtMostOne([P[i], Q[i]])
s = cp_model.CpSolver(); s.parameters.num_workers = workers; s.parameters.max_time_in_seconds = tl
s.parameters.random_seed = seed; s.parameters.randomize_search = True
for b in (P, Q):
    for var in b: m.AddHint(var, 0) if rnd.random() < 0.7 else None
r = s.Solve(m)
print('gen_rot', L, n1, n2, n3, 'seed', seed, s.StatusName(r), 'time %.1f' % s.WallTime(), flush=True)
if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): sys.exit(1)
num = lambda p: L * p[0] + p[1] + 1
def dev(b, i): return [tuple(sorted(num((c, (u + i) % L)) for c, u in T[j])) for j in range(len(T)) if s.Value(b[j])]
def invw(x, y=None):
    if x == 'tri': return sorted({tuple(sorted(num((c, (u + j * L // 3) % L)) for j in range(3))) for c in range(3) for u in range(L)})
    return [tuple(sorted((num((0, i)), num((1, (i + x) % L)), num((2, (i + y) % L))))) for i in range(L)]
iw = [[(invw('tri') if xy == 'tri' else invw(*xy)) for xy, var in I[k].items() if s.Value(var)] for k in range(3)]
weeks = [dev(Q, i) for i in range(L)] + iw[0] + [dev(P, i) for i in range(H)] + iw[1] + [dev(P, i) for i in range(H, L)] + iw[2]
desc = {'P0': [[list(p) for p in T[j]] for j in range(len(T)) if s.Value(P[j])], 'Q0': [[list(p) for p in T[j]] for j in range(len(T)) if s.Value(Q[j])],
        'inv': [[xy for xy, var in I[k].items() if s.Value(var)] for k in range(3)]}
json.dump({"players": 3 * L, "group": 3, "lambda": 2, "blocks": [L + n1, H + n2, H + n3],
           "weeks": [[x for t in w for x in t] for w in weeks], "method": "gen_rot.py " + ' '.join(sys.argv[1:6]), "design": desc}, open(out, 'w'))
