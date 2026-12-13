"""Pattern-balanced trios rounds on Z_L x {a,b,c} (L even, H = L/2), patterns L + L + (L-1).

Bowler = L*class + x + 1; x -> x+1 rotates the L lane pairs.
  Two base weeks Q0 and P0, developed mod L with rotating lanes (the trio on lane g moves to g+1).
  Pattern X = Q0..Q(H-1) + P0..P(H-1)          (L weeks)
  Pattern Y = Q(H)..Q(L-1) + P(H)..P(L-1)      (L weeks)
  Pattern Z = L-1 invariant weeks {a_i, b_(i+x), c_(i+y)}, lanes rotating too.
Couples: a pair-orbit is used by the base weeks either once (then Z covers it once more) or
twice at offset H (then the two half-developments tile it exactly once in X and once in Y);
each antipodal orbit {x, x+H} is used once (once in X, once in Y).
Lanes: in X (and so in Y) every bowler has each lane pair exactly once; in Z the L-1 lane pairs
of a bowler are all different.  So the excess is zero in every pattern, the season balance is
exact, and nobody repeats a lane pair inside a pattern - all by construction.
usage: gen_hh.py L seed seconds out.json [workers]"""
import sys, json, os
from itertools import combinations
from ortools.sat.python import cp_model
L, seed, tl, out = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
workers = int(sys.argv[5]) if len(sys.argv) > 5 else 1
H = L // 2; NS = L - 1
pts = [(c, u) for c in range(3) for u in range(L)]
def orbit(p, q):
    if p > q: p, q = q, p
    (c1, u1), (c2, u2) = p, q
    d = (u2 - u1) % L
    if c1 == c2:
        if d > H: return (c1, c2, L - d), u2
        return (c1, c2, d), u1
    return (c1, c2, d), u1            # orbit, key (position of the pair inside its orbit)
ORB = sorted({orbit(p, q)[0] for p, q in combinations(pts, 2)})
T = list(combinations(pts, 3)); TI = {t: i for i, t in enumerate(T)}
m = cp_model.CpModel()
pres = {o: {} for o in ORB}           # pres[o][key] = list of base-trio variables (Q or P) holding that pair
def base():
    b = [m.NewBoolVar('') for _ in T]
    for p in pts: m.AddExactlyOne(b[i] for i, t in enumerate(T) if p in t)
    for i, t in enumerate(T):
        for p, q in combinations(t, 2):
            o, k = orbit(p, q); pres[o].setdefault(k, []).append(b[i])
    zl = [[m.NewBoolVar('') for l in range(L)] for _ in T]
    for i in range(len(T)): m.Add(sum(zl[i]) == b[i])
    for l in range(L): m.AddExactlyOne(zl[i][l] for i in range(len(T)))
    D = {p: [m.NewBoolVar('') for d in range(L)] for p in pts}
    for p in pts:
        mine = [i for i, t in enumerate(T) if p in t]
        for d in range(L): m.Add(D[p][d] == sum(zl[i][(p[1] + d) % L] for i in mine))
    return b, zl, D
Q, zQ, DQ = base(); P, zP, DP = base()
Ix = [[m.NewBoolVar('') for x in range(L)] for s in range(NS)]
Iy = [[m.NewBoolVar('') for x in range(L)] for s in range(NS)]
Iz = [[m.NewBoolVar('') for x in range(L)] for s in range(NS)]
S = [[m.NewBoolVar('') for x in range(L)] for s in range(NS)]          # lane of the trio holding a_0
Sb = [[m.NewBoolVar('') for x in range(L)] for s in range(NS)]         # lane offset of class b = s - x
Sc = [[m.NewBoolVar('') for x in range(L)] for s in range(NS)]         # lane offset of class c = s - y
for s in range(NS):
    for arr in (Ix, Iy, Iz, S, Sb, Sc): m.AddExactlyOne(arr[s])
    for x in range(L):
        for y in range(L):
            m.AddBoolOr([Ix[s][x].Not(), Iy[s][y].Not(), Iz[s][(y - x) % L]])
            m.AddBoolOr([S[s][x].Not(), Ix[s][y].Not(), Sb[s][(x - y) % L]])
            m.AddBoolOr([S[s][x].Not(), Iy[s][y].Not(), Sc[s][(x - y) % L]])
    if s: m.Add(sum(x * Ix[s - 1][x] for x in range(L)) < sum(x * Ix[s][x] for x in range(L)))    # slots are interchangeable
for x in range(L):
    for arr in (Ix, Iy, Iz, S, Sb, Sc): m.AddAtMostOne(arr[s][x] for s in range(NS))
m.Add(S[0][0] == 1)
zc = {}
for x in range(L):
    zc[(0, 1, x)] = sum(Ix[s][x] for s in range(NS)); zc[(0, 2, x)] = sum(Iy[s][x] for s in range(NS)); zc[(1, 2, x)] = sum(Iz[s][x] for s in range(NS))
for o in ORB:
    allv = [x for k in pres[o] for x in pres[o][k]]
    if o[0] == o[1] and o[2] == H:
        m.Add(sum(allv) == 1); continue
    for k in pres[o]: m.AddAtMostOne(pres[o][k])
    act = [m.NewBoolVar('') for r in range(H)]
    for k in pres[o]:
        for x in pres[o][k]: m.AddImplication(x, act[k % H])
    m.AddAtMostOne(act)
    m.Add(sum(allv) + zc.get(o, 0) == 2)
m.AddExactlyOne(Q[i] for i, t in enumerate(T) if (0, 0) in t and (0, H) in t)      # symmetry: class a's antipodal pair sits in Q0 as {a0, aH, .}
sh = lambda t, i: tuple(sorted((c, (u + i) % L) for c, u in t))
for i, t in enumerate(T):                                                           # no trio twice in the round
    if i == min(TI[sh(t, j)] for j in range(L)):
        m.AddAtMostOne([b[TI[sh(t, j)]] for j in range(L) for b in (Q, P)] if len({sh(t, j) for j in range(L)}) == L else [b[TI[tt]] for tt in {sh(t, j) for j in range(L)} for b in (Q, P)])
    cl = sorted(c for c, u in t)
    if cl == [0, 1, 2]:
        (ca, ua), (cb_, ub), (cc, uc) = sorted(t)
        for s in range(NS):
            m.AddBoolOr([Ix[s][(ub - ua) % L].Not(), Iy[s][(uc - ua) % L].Not(), Q[i].Not()]); m.AddBoolOr([Ix[s][(ub - ua) % L].Not(), Iy[s][(uc - ua) % L].Not(), P[i].Not()])
# lanes: over Q0..Q(H-1) and P0..P(H-1) a bowler has every lane pair once
for (c, x) in pts:
    if os.environ.get('NOLANES'): break          # groups only
    for d in range(L):
        m.Add(sum(DQ[(c, (x - i) % L)][d] for i in range(H)) + sum(DP[(c, (x - i) % L)][d] for i in range(H)) == 1)
sv = cp_model.CpSolver(); sv.parameters.num_workers = workers; sv.parameters.max_time_in_seconds = tl; sv.parameters.random_seed = seed
sv.parameters.log_search_progress = bool(os.environ.get('LOG'))
r = sv.Solve(m)
print('gen_hh', L, 'seed', seed, sv.StatusName(r), 'time %.1f' % sv.WallTime(), flush=True)
if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): sys.exit(1)
num = lambda p: L * p[0] + p[1] + 1
def dev(b, zl, i):
    w = [None] * L
    for j in range(len(T)):
        if sv.Value(b[j]):
            l = next(l for l in range(L) if sv.Value(zl[j][l])); w[(l + i) % L] = tuple(sorted(num((c, (u + i) % L)) for c, u in T[j]))
    return w
def invw(s):
    x = next(x for x in range(L) if sv.Value(Ix[s][x])); y = next(y for y in range(L) if sv.Value(Iy[s][y])); o = next(o for o in range(L) if sv.Value(S[s][o]))
    return [tuple(sorted((num((0, (l - o) % L)), num((1, (l - o + x) % L)), num((2, (l - o + y) % L))))) for l in range(L)], (x, y, o)
def show(b, zl):
    o = []
    for j in range(len(T)):
        if sv.Value(b[j]): o.append((next(l for l in range(L) if sv.Value(zl[j][l])), '{' + ','.join('abc'[c] + str(u) for c, u in T[j]) + '}'))
    return ' '.join(t for _, t in sorted(o))
iw = [invw(s) for s in range(NS)]
weeks = [dev(Q, zQ, i) for i in range(H)] + [dev(P, zP, i) for i in range(H)] + [dev(Q, zQ, i) for i in range(H, L)] + [dev(P, zP, i) for i in range(H, L)] + [w for w, _ in iw]
desc = ('Points Z_%d x {a,b,c} (bowler = %d*class + x + 1); x -> x+1 rotates the %d lane pairs. Base weeks, trios in lane order: Q0 = %s ; P0 = %s . '
        'Pattern X = Q0..Q%d + P0..P%d, pattern Y = Q%d..Q%d + P%d..P%d (weeks developed mod %d, the trio on lane g moving to lane g+1), '
        'pattern Z = the %d invariant weeks {a_i, b_(i+x), c_(i+y)} with a_i on lane i+s, for (x,y,s) = %s. '
        'Each pair-orbit is used by the base weeks once (and once in Z) or twice at offset %d (tiling X once and Y once); every bowler has each lane pair exactly once in X and in Y and %d different ones in Z. '
        'Base weeks, invariant weeks and base lanes found together by CP-SAT (gen_hh.py %d, seed %d).') % (
        L, L, L, show(Q, zQ), show(P, zP), H - 1, H - 1, H, L - 1, H, L - 1, L, NS, ' '.join('(%d,%d,%d)' % t for _, t in iw), H, NS, L, seed)
json.dump({"players": 3 * L, "group": 3, "lambda": 2, "blocks": [L, L, NS], "weeks": [[x for t in w for x in t] for w in weeks], "method": desc}, open(out, 'w'), indent=1)
