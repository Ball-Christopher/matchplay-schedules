"""Ring of ten, clean version, physical relaxation.

R = ring Z_9 plus a centre; week w has the circle-method pairs.  Assume the ten
R players are never in an unscored meeting and meet every A exactly once.  Then
each A owns one of the 189 rainbow perfect matchings of R, each R pair hosts
0, 1 or 2 A's, each R player has exactly one R pair hosting 0 (its pair night)
and one hosting 1 (its triangle night).  The idle A's of a week form the other
groups.  Physical A-A meetings then number exactly 111 = 105 + 6.

Relaxation solved here: every A-A couple meets at least once (scoring and the
A players' own low nights are ignored).  INFEASIBLE proves no exact draw has
such a ring; a FEASIBLE layout still needs a scoring check.

uv run --with ortools python ring10_clean.py SECONDS [workers]
"""
import itertools, sys, json
from ortools.sat.python import cp_model
import room_pairs as rp
rm, edges, week = rp.rm, rp.edges, rp.week
E = rp.E
A = range(15)
M = cp_model.CpModel()
x = [[M.NewBoolVar("") for m in rm] for a in A]
for a in A: M.AddExactlyOne(x[a])
idx = [sum(i * x[a][i] for i in range(len(rm))) for a in A]
for a in range(14): M.Add(idx[a] < idx[a + 1])
c = {}
for e in edges:
    ms = [i for i, m in enumerate(rm) if e in m]
    for a in A:
        c[e, a] = M.NewBoolVar(""); M.Add(sum(x[a][i] for i in ms) == c[e, a])
empty, single = {}, {}
for e in edges:
    n = sum(c[e, a] for a in A); M.Add(n <= 2)
    empty[e] = M.NewBoolVar(""); single[e] = M.NewBoolVar("")
    M.Add(n == 0).OnlyEnforceIf(empty[e]); M.Add(n >= 1).OnlyEnforceIf(empty[e].Not())
    M.Add(n == 1).OnlyEnforceIf(single[e]); M.Add(n != 1).OnlyEnforceIf(single[e].Not())
for r in range(10):
    inc = [e for e in edges if r in e]
    M.AddExactlyOne(empty[e] for e in inc); M.AddExactlyOne(single[e] for e in inc)
cover = {p: [] for p in itertools.combinations(A, 2)}
for e in edges:
    for a, b in itertools.combinations(A, 2):
        z = M.NewBoolVar(""); M.AddBoolAnd([c[e, a], c[e, b]]).OnlyEnforceIf(z)
        M.AddBoolOr([c[e, a].Not(), c[e, b].Not(), z]); cover[a, b].append(z)
groups = []
for w in range(9):
    we = [e for e in edges if week(*e) == w]
    mem = {a: [] for a in A}; bysize = {2: [], 3: [], 4: []}
    for k in (2, 3, 4):
        for g in itertools.combinations(A, k):
            v = M.NewBoolVar(""); groups.append((v, w, g)); bysize[k].append(v)
            for a in g: mem[a].append(v)
            for p in itertools.combinations(g, 2): cover[p].append(v)
    for a in A:
        M.Add(sum(mem[a]) + sum(c[e, a] for e in we) == 1)
    M.Add(sum(bysize[2]) + sum(empty[e] for e in we) == 1)
    M.Add(sum(bysize[3]) + sum(single[e] for e in we) == 1)
for p, vs in cover.items(): M.AddBoolOr(vs)
S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = float(sys.argv[1])
S.parameters.num_workers = int(sys.argv[2]) if len(sys.argv) > 2 else 12
st = S.Solve(M)
print("RESULT", S.StatusName(st), round(S.WallTime()), "s", flush=True)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    wk = [[] for _ in range(9)]
    for e in edges:
        wk[week(*e)].append(list(e) + [10 + a for a in A if S.Value(c[e, a])])
    for v, w, g in groups:
        if S.Value(v): wk[w].append([10 + a for a in g])
    json.dump(wk, open("ring10_clean_physical.json", "w")); print(wk)
