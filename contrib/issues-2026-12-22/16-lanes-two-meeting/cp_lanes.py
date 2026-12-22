"""Groups and bowler names exactly as in a season file, lanes free: CP-SAT for the fewest bowlers off, or for exact lanes.
python3 cp_lanes.py whole.txt seconds [min]   whole.txt: lay.h format, all weeks together"""
import sys
from ortools.sat.python import cp_model
L = open(sys.argv[1]).read().split('\n'); v, n, W = map(int, L[0].split()); m = cp_model.CpModel(); at = [[[] for _ in range(n)] for _ in range(v)]; lo, hi = W // n, -(-W // n)
for t, l in enumerate(L[1:W + 1]):
    x = list(map(int, l.split())); i = 0; gs = []
    for _ in range(n):
        k = x[i]; i += 1
        for _ in range(k): gs.append(x[i + 1:i + 1 + x[i]]); i += 1 + x[i]
    y = [[m.NewBoolVar('') for _ in range(n)] for _ in gs]
    for r in y: m.AddExactlyOne(r)
    for c in range(n): m.Add(sum((2 if len(g) > 2 else 1) * r[c] for g, r in zip(gs, y)) <= 2)
    if t == 0:                       # lane pairs are interchangeable: fix the first week's big groups
        for j, g in enumerate([j for j, g in enumerate(gs) if len(g) > 2]): m.Add(y[g][j] == 1)
    for g, r in zip(gs, y):
        for p in g:
            for c in range(n): at[p][c].append(r[c])
off = [m.NewBoolVar('') for _ in range(v)]
for p in range(v):
    for c in range(n):
        s = sum(at[p][c])
        if len(sys.argv) > 3: m.Add(s >= lo).OnlyEnforceIf(off[p].Not()); m.Add(s <= hi).OnlyEnforceIf(off[p].Not())
        else: m.AddLinearConstraint(s, lo, hi)
if len(sys.argv) > 3: m.Minimize(sum(off))
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = float(sys.argv[2]); s.parameters.num_workers = 1; r = s.Solve(m)
print(sys.argv[1], s.StatusName(r), round(s.WallTime(), 1), (s.ObjectiveValue(), s.BestObjectiveBound()) if len(sys.argv) > 3 and r in (2, 4) else '')
