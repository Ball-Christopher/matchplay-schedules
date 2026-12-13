"""32 bowlers: why the Z_7 + 4 fixed bowlers scheme (v32_parts.py) cannot work.

Counting (README) forces, in every pattern, the same-layer couples of exactly one layer j
to be left out and each fixed bowler k to skip one layer MU[j][k]; either MU[j] is a
permutation of the layers ('type A') or it avoids j and repeats one layer ('type B').
CP-SAT then shows (each line is a complete infeasibility proof):
 1. no type-B long pattern exists with the lane rule;
 2. in a type-A long pattern that leaves out layer 0, the three differences between
    layers 1 and 2 that are not used always form a translate of {1,2,4} or {3,5,6};
 3. in a type-A short pattern that leaves out layer 3, the three differences used
    between layers 0 and 1 never form such a translate.
With three type-A long patterns the short one is type A too, and it has to use exactly
the three differences that the long pattern 'leaving out layer 2' does not use between
layers 0 and 1 - contradiction.  (By the symmetry of the roles of the layers, 2 and 3 are
checked for one representative layer pair only.)
usage: v32_obstruction.py"""
import itertools, os, json
from ortools.sat.python import cp_model
import v32_parts as vp
QR = [sorted((x + h) % 7 for x in base) for base in ((1, 2, 4), (3, 5, 6)) for h in range(7)]


def solve(m, t=600):
    s = cp_model.CpSolver(); s.parameters.num_workers = 5; s.parameters.max_time_in_seconds = t
    st = s.Solve(m); return s.StatusName(st), round(s.WallTime(), 1)


vp.MU[:] = [[1, 1, 2, 3], [0, 2, 3, 2], [3, 3, 0, 1], [2, 0, 1, 0]]
for row in ([1, 1, 2, 3], [1, 2, 1, 3], [1, 2, 3, 1], [2, 1, 1, 3], [1, 2, 2, 3], [1, 3, 3, 2]):
    vp.MU[0] = row
    m, x, inf, u, t = vp.model(True, 0)
    print("1. type-B long pattern, fixed bowlers skip layers", row, ":", *solve(m), flush=True)
vp.MU[:] = [[0, 1, 2, 3], [1, 2, 3, 0], [2, 3, 0, 1], [3, 0, 1, 2]]
m, x, inf, u, t = vp.model(True, 0)
for q in QR: m.AddBoolOr([u[("m", 1, 2, d)] for d in q])
print("2. type-A long pattern whose unused (1,2) differences are NOT a translate of {1,2,4}/{3,5,6}:", *solve(m), flush=True)
m, x, inf, u, t = vp.model(False, 3)
lits = []
for q in QR:
    b = m.NewBoolVar("")
    m.Add(sum(u[("m", 0, 1, d)] for d in q) == 3).OnlyEnforceIf(b); lits.append(b)
m.AddBoolOr(lits)
print("3. type-A short pattern whose used (0,1) differences ARE such a translate:", *solve(m), flush=True)
