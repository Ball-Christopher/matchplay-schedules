"""Lane-rotating designs on Z_L x {a,b,c} (L even) with the oil split AND the lanes built in.

Same family as gen_rot.py (base weeks Q0, P0 developed mod L; L-1 invariant weeks
{a_i, b_(i+x), c_(i+y)}; patterns Q-orbit + n1 invariant, first half of P-orbit + n2,
second half + n3), plus lanes:
  * developed weeks rotate their lanes (trio on lane g moves to lane g+1), and the base
    lanes are such that every bowler meets every lane pair once in each full orbit;
  * the invariant weeks get free lanes, with for every bowler
      - all L-1 invariant-week lanes different, and
      - in patterns 2 and 3 none equal to a lane he has in that half of the P-orbit.
That gives zero excess in every pattern and exact season balance by construction.
Bowler number = L*class + x + 1.
usage: gen_rot2.py L n1 n2 n3 seed seconds out.json [workers]"""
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
m = cp_model.CpModel()
def base():
    b = [m.NewBoolVar('') for _ in T]
    for p in pts: m.AddExactlyOne(b[i] for i, t in enumerate(T) if p in t)
    n = {o: [] for o in ORB}
    for i, t in enumerate(T):
        for p, q in combinations(t, 2): n[orbit(p, q)].append(b[i])
    # base lanes: zl[i][l]; D[p][d] = the trio of point p=(c,u) sits on base lane u+d
    zl = [[m.NewBoolVar('') for l in range(L)] for _ in T]
    for i in range(len(T)): m.Add(sum(zl[i]) == b[i])
    for l in range(L): m.AddExactlyOne(zl[i][l] for i in range(len(T)))
    D = {p: [m.NewBoolVar('') for d in range(L)] for p in pts}
    for p in pts:
        mine = [i for i, t in enumerate(T) if p in t]
        for d in range(L): m.Add(D[p][d] == sum(zl[i][(p[1] + d) % L] for i in mine))
    for c in range(3):
        for d in range(L): m.AddExactlyOne(D[(c, u)][d] for u in range(L))
    return b, n, zl, D
P, nP, zP, DP = base(); Q, nQ, zQ, DQ = base()
slot_block = [0] * n1 + [1] * n2 + [2] * n3; NS = L - 1
Ix = [[m.NewBoolVar('') for x in range(L)] for s in range(NS)]
Iy = [[m.NewBoolVar('') for x in range(L)] for s in range(NS)]
Iz = [[m.NewBoolVar('') for x in range(L)] for s in range(NS)]
inv = [{o: [] for o in ORB} for _ in range(3)]
for s in range(NS):
    m.AddExactlyOne(Ix[s]); m.AddExactlyOne(Iy[s]); m.AddExactlyOne(Iz[s])
    for x in range(L):
        for y in range(L): m.AddBoolOr([Ix[s][x].Not(), Iy[s][y].Not(), Iz[s][(y - x) % L]])
        inv[slot_block[s]][(0, 1, x)].append(Ix[s][x]); inv[slot_block[s]][(0, 2, x)].append(Iy[s][x]); inv[slot_block[s]][(1, 2, x)].append(Iz[s][x])
    if s and slot_block[s] == slot_block[s - 1]:      # slots of one pattern are interchangeable: order them by x
        m.Add(sum(x * Ix[s - 1][x] for x in range(L)) < sum(x * Ix[s][x] for x in range(L)))
for o in ORB:
    if o in anti:
        m.Add(sum(nQ[o]) == 0); m.Add(sum(nP[o]) == 1); continue
    m.Add(sum(nQ[o]) + sum(inv[0][o]) <= 1)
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
m.AddExactlyOne(P[i] for i, t in enumerate(T) if (0, 0) in t and (0, H) in t)
for i in range(len(T)): m.AddAtMostOne([P[i], Q[i]])
# lanes of the invariant weeks
PI = [[[m.NewBoolVar('') for l in range(L)] for j in range(L)] for s in range(NS)]      # trio j (holding a_j) on lane l
BL = [{p: [m.NewBoolVar('') for l in range(L)] for p in pts} for s in range(NS)]        # bowler p on lane l in slot s
for s in range(NS):
    for j in range(L): m.AddExactlyOne(PI[s][j])
    for l in range(L): m.AddExactlyOne(PI[s][j][l] for j in range(L))
    for p in pts: m.AddExactlyOne(BL[s][p])
    for j in range(L):
        for l in range(L):
            m.Add(BL[s][(0, j)][l] == PI[s][j][l])
            for x in range(L):
                m.AddBoolOr([Ix[s][x].Not(), PI[s][j][l].Not(), BL[s][(1, (j + x) % L)][l]])
                m.AddBoolOr([Iy[s][x].Not(), PI[s][j][l].Not(), BL[s][(2, (j + x) % L)][l]])
for p in pts:
    c, x = p
    for l in range(L):
        m.AddAtMostOne(BL[s][p][l] for s in range(NS))
        used1 = sum(DP[(c, (x - i) % L)][(l - x) % L] for i in range(H))          # lane l used in P0..P(H-1)
        for s in range(NS):
            if slot_block[s] == 1: m.Add(BL[s][p][l] + used1 <= 1)
            if slot_block[s] == 2: m.Add(BL[s][p][l] + (1 - used1) <= 1)
sv = cp_model.CpSolver(); sv.parameters.num_workers = workers; sv.parameters.max_time_in_seconds = tl
sv.parameters.random_seed = seed; sv.parameters.randomize_search = True
r = sv.Solve(m)
print('gen_rot2', L, n1, n2, n3, 'seed', seed, sv.StatusName(r), 'time %.1f' % sv.WallTime(), flush=True)
if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): sys.exit(1)
num = lambda p: L * p[0] + p[1] + 1
def dev(b, zl, i):
    w = [None] * L
    for j in range(len(T)):
        if sv.Value(b[j]):
            l = next(l for l in range(L) if sv.Value(zl[j][l]))
            w[(l + i) % L] = tuple(sorted(num((c, (u + i) % L)) for c, u in T[j]))
    return w
def invw(s):
    x = next(x for x in range(L) if sv.Value(Ix[s][x])); y = next(y for y in range(L) if sv.Value(Iy[s][y]))
    w = [None] * L
    for j in range(L):
        l = next(l for l in range(L) if sv.Value(PI[s][j][l])); w[l] = tuple(sorted((num((0, j)), num((1, (j + x) % L)), num((2, (j + y) % L)))))
    return w, (x, y)
iw = [[invw(s) for s in range(NS) if slot_block[s] == k] for k in range(3)]
weeks = [dev(Q, zQ, i) for i in range(L)] + [w for w, _ in iw[0]] + [dev(P, zP, i) for i in range(H)] + [w for w, _ in iw[1]] + [dev(P, zP, i) for i in range(H, L)] + [w for w, _ in iw[2]]
def show(b, zl):
    o = []
    for j in range(len(T)):
        if sv.Value(b[j]):
            l = next(l for l in range(L) if sv.Value(zl[j][l])); o.append((l, '{' + ','.join('abc'[c] + str(u) for c, u in T[j]) + '}'))
    return ' '.join(t for _, t in sorted(o))
desc = ('Points Z_%d x {a,b,c} (bowler = %d*class + x + 1), x -> x+1 rotates the lane pairs. Base weeks (trios in base-lane order) Q0 = %s ; P0 = %s ; '
        'invariant weeks {a_i, b_(i+x), c_(i+y)} with (x,y) = %s in pattern 1, %s in pattern 2, %s in pattern 3 (free lanes). '
        'Pattern 1 = Q0..Q%d + its invariant weeks, pattern 2 = P0..P%d + its invariant weeks, pattern 3 = P%d..P%d + its invariant weeks. '
        'Found by CP-SAT (gen_rot2.py %s)') % (L, L, show(Q, zQ), show(P, zP), [t for _, t in iw[0]], [t for _, t in iw[1]], [t for _, t in iw[2]], L - 1, H - 1, H, L - 1, ' '.join(sys.argv[1:6]))
json.dump({"players": 3 * L, "group": 3, "lambda": 2, "blocks": [L + n1, H + n2, H + n3],
           "weeks": [[x for t in w for x in t] for w in weeks], "method": desc}, open(out, 'w'), indent=1)
