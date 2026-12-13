"""12 bowlers: one 4-week pattern on its own (4 weeks x 4 lane pairs, no couple twice).
Least excess that is not zero (zero forces the Latin-square array, which cannot be completed
to a round - see v12_min.py case A).  usage: v12_block.py seconds workers [atleast]"""
import sys
from itertools import combinations
from ortools.sat.python import cp_model
tl, workers = float(sys.argv[1]), int(sys.argv[2]); atleast = int(sys.argv[3]) if len(sys.argv) > 3 else 1
v, L, W = 12, 4, 4
T = list(combinations(range(v), 3)); m = cp_model.CpModel()
y = [[[m.NewBoolVar('') for t in T] for l in range(L)] for w in range(W)]
for w in range(W):
    for l in range(L): m.AddExactlyOne(y[w][l])
    for x in range(v): m.AddExactlyOne(y[w][l][i] for l in range(L) for i, t in enumerate(T) if x in t)
for p in combinations(range(v), 2):
    m.AddAtMostOne(y[w][l][i] for w in range(W) for l in range(L) for i, t in enumerate(T) if p[0] in t and p[1] in t)
ex = []
for x in range(v):
    idx = [i for i, t in enumerate(T) if x in t]
    for l in range(L):
        s = sum(y[w][l][i] for w in range(W) for i in idx)
        e = m.NewIntVar(0, 3, ''); m.AddMaxEquality(e, [s - 1, 0]); ex.append(e); f = m.NewIntVar(0, 1, ''); m.AddMaxEquality(f, [1 - s, 0]); ex.append(f)
for l in range(L): m.Add(y[0][l][T.index((3 * l, 3 * l + 1, 3 * l + 2))] == 1)
m.Add(sum(ex) >= atleast)
import os
if os.environ.get('ATMOST'): m.Add(sum(ex) <= int(os.environ['ATMOST']))      # e.g. ATMOST=11: is there a pattern with excess 1..11 ?
else: m.Minimize(sum(ex))
s = cp_model.CpSolver(); s.parameters.num_workers = workers; s.parameters.max_time_in_seconds = tl
r = s.Solve(m)
print('4-week pattern, excess >=', atleast, ':', s.StatusName(r), 'value', sum(s.Value(e) for e in ex) if r in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None, 'time %.0f' % s.WallTime())
if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    for w in range(W): print([T[next(i for i in range(len(T)) if s.Value(y[w][l][i]))] for l in range(L)])
