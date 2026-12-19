"""Clean ring scaffolds, physical relaxation (ring of 9, or ring of 9 plus a centre).

R players pair off each week by the circle method: week w has the R pairs
{w+d, w-d}, d = 1..4, and either the lone R player w (ring 9) or the pair
{centre, w} (ring 10).  Assume R players are never in an unscored meeting and
meet every other player exactly once.  Then each A player's R companions over
the season are a set of weekly R parts that covers R exactly once (a 'route'),
each R player has exactly one night in a group of two and one in a group of
three, and the idle A's of each week form the remaining groups.

Relaxation: every A-A couple must share a group at least once.  Scoring and the
A players' own mix are ignored, so INFEASIBLE rules the scaffold out for an
exact draw, while FEASIBLE only gives a physical layout.

uv run --with ortools python ring_clean.py 9|10 SECONDS [workers]
"""
import itertools, sys, json
from ortools.sat.python import cp_model
nR = int(sys.argv[1]); nA = 25 - nR; A = range(nA)
cells = []                                   # (tuple of R players, week)
for w in range(9):
    for d in range(1, 5): cells.append((tuple(sorted(((w + d) % 9, (w - d) % 9))), w))
    cells.append(((w,), w) if nR == 9 else ((w, 9), w))
routes = []
def rec(need, usedw, cur):
    if not need: routes.append(tuple(cur)); return
    x = min(need)
    for i, (rs, w) in enumerate(cells):
        if x in rs and not usedw >> w & 1 and all(r in need for r in rs):
            rec(need - set(rs), usedw | 1 << w, cur + [i])
rec(set(range(nR)), 0, [])
print("routes:", len(routes), flush=True)
M = cp_model.CpModel()
x = [[M.NewBoolVar("") for _ in routes] for a in A]
for a in A: M.AddExactlyOne(x[a])
idx = [sum(i * x[a][i] for i in range(len(routes))) for a in A]
for a in range(nA - 1): M.Add(idx[a] <= idx[a + 1])
c = {}
for i in range(len(cells)):
    rs = [j for j, r in enumerate(routes) if i in r]
    for a in A:
        c[i, a] = M.NewBoolVar(""); M.Add(sum(x[a][j] for j in rs) == c[i, a])
size = {}
for i, (rs, w) in enumerate(cells):
    n = sum(c[i, a] for a in A)
    M.Add(n + len(rs) <= 4); M.Add(n + len(rs) >= 2)
    for k in (2, 3, 4):
        size[i, k] = M.NewBoolVar("")
        M.Add(n + len(rs) == k).OnlyEnforceIf(size[i, k])
    M.AddExactlyOne(size[i, k] for k in (2, 3, 4))
for r in range(nR):
    inc = [i for i, (rs, w) in enumerate(cells) if r in rs]
    M.AddExactlyOne(size[i, 2] for i in inc); M.AddExactlyOne(size[i, 3] for i in inc)
cover = {p: [] for p in itertools.combinations(A, 2)}
for i in range(len(cells)):
    for a, b in itertools.combinations(A, 2):
        z = M.NewBoolVar(""); M.AddBoolAnd([c[i, a], c[i, b]]).OnlyEnforceIf(z)
        M.AddBoolOr([c[i, a].Not(), c[i, b].Not(), z]); cover[a, b].append(z)
groups = []
for w in range(9):
    wc = [i for i, (rs, ww) in enumerate(cells) if ww == w]
    mem = {a: [] for a in A}; bysize = {2: [], 3: [], 4: []}
    for k in (2, 3, 4):
        for g in itertools.combinations(A, k):
            v = M.NewBoolVar(""); groups.append((v, w, g)); bysize[k].append(v)
            for a in g: mem[a].append(v)
            for p in itertools.combinations(g, 2): cover[p].append(v)
    for a in A: M.Add(sum(mem[a]) + sum(c[i, a] for i in wc) == 1)
    M.Add(sum(bysize[2]) + sum(size[i, 2] for i in wc) == 1)
    M.Add(sum(bysize[3]) + sum(size[i, 3] for i in wc) == 1)
    M.Add(sum(bysize[4]) + sum(size[i, 4] for i in wc) == 5)
for p, vs in cover.items(): M.AddBoolOr(vs)
S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = float(sys.argv[2])
S.parameters.num_workers = int(sys.argv[3]) if len(sys.argv) > 3 else 8
st = S.Solve(M)
print("RESULT ring", nR, S.StatusName(st), round(S.WallTime()), "s", flush=True)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    wk = [[] for _ in range(9)]
    for i, (rs, w) in enumerate(cells):
        wk[w].append([r + 1 for r in rs] + [nR + 1 + a for a in A if S.Value(c[i, a])])
    for v, w, g in groups:
        if S.Value(v): wk[w].append([nR + 1 + a for a in g])
    json.dump(wk, open(f"ring{nR}_clean_physical.json", "w")); print(wk)
