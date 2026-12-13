"""Z_4 x L layers construction (L = 5 or 9), found with CP-SAT.

Bowlers are (x, i) with x in Z_4 and i one of L layers; Z_4 adds to x and leaves every
lane pair where it is.  A pattern is
  * one fixed week: layer i (its four bowlers) on lane pair i, and
  * (L-1)/4 base weeks, each developed by Z_4 into 4 weeks; lane pair j of a base week
    holds one bowler from each of 4 different layers, never layer j, and over the
    pattern's base weeks the 4 bowlers of layer i sit on L-1 different lane pairs.
So in a pattern every bowler visits every lane pair exactly once.
A couple from different layers i<j has a difference d = x_j - x_i (mod 4).  It meets
at most once per pattern iff each (i, j, d) is used at most once by the pattern's base
weeks, and three times in the season iff each (i, j, d) is used by exactly three of the
four patterns.  Same-layer couples meet in the fixed weeks, so the short pattern is the
one that drops its fixed week.
usage: z4_search.py L seed out.json [time]
"""
import sys, json, itertools
from ortools.sat.python import cp_model

L = int(sys.argv[1]); seed = int(sys.argv[2]); out = sys.argv[3]
tlim = float(sys.argv[4]) if len(sys.argv) > 4 else 600
GRP = sys.argv[5] if len(sys.argv) > 5 else 'z4'   # z4 or v4 (Klein four-group)
def gadd(a, d): return (a + d) % 4 if GRP == 'z4' else a ^ d
NB = (L - 1) // 4            # base weeks per pattern

if L == 5:
    support = [[[i for i in range(5) if i != j] for j in range(5)]]
elif L == 9:
    # layers = GF(9) = a+3b, i^2 = -1 ; lane j holds j+squares in base week 0, j+non-squares in 1
    def add(a, b): return (a % 3 + b % 3) % 3 + 3 * ((a // 3 + b // 3) % 3)
    def mul(a, b):
        a0, a1, b0, b1 = a % 3, a // 3, b % 3, b // 3
        return (a0 * b0 - a1 * b1) % 3 + 3 * ((a0 * b1 + a1 * b0) % 3)
    sq = sorted({mul(a, a) for a in range(1, 9)}); nsq = [a for a in range(1, 9) if a not in sq]
    support = [[sorted(add(j, s) for s in S) for j in range(9)] for S in (sq, nsq)]
else:
    raise SystemExit("L must be 5 or 9")

m = cp_model.CpModel()
# y[k][s][j][i][a] : in pattern k, base week s, lane j, the bowler of layer i is (a, i)
y = {}
for k in range(4):
    for s in range(NB):
        for j in range(L):
            for i in support[s][j]:
                for a in range(4):
                    y[k, s, j, i, a] = m.NewBoolVar(f"y{k}_{s}_{j}_{i}_{a}")
                m.AddExactlyOne(y[k, s, j, i, a] for a in range(4))
        for i in range(L):
            for a in range(4):   # each bowler of layer i once per base week
                m.AddExactlyOne(y[k, s, j, i, a] for j in range(L) if i in support[s][j])
use = {}
for k in range(4):
    for i, j in itertools.combinations(range(L), 2):
        for d in range(4):
            terms = []
            for s in range(NB):
                for g in range(L):
                    if i in support[s][g] and j in support[s][g]:
                        for a in range(4):
                            b = m.NewBoolVar("")
                            m.AddBoolAnd([y[k, s, g, i, a], y[k, s, g, j, gadd(a, d)]]).OnlyEnforceIf(b)
                            m.AddBoolOr([y[k, s, g, i, a].Not(), y[k, s, g, j, gadd(a, d)].Not(), b])
                            terms.append(b)
            u = m.NewBoolVar(""); m.Add(sum(terms) == u); use[k, i, j, d] = u
for i, j in itertools.combinations(range(L), 2):
    for d in range(4):
        m.Add(sum(use[k, i, j, d] for k in range(4)) == 3)
# symmetry: fix layer 0's bowlers in pattern 0 base week 0
js = [j for j in range(L) if 0 in support[0][j]]
for a, j in enumerate(js): m.Add(y[0, 0, j, 0, a] == 1)
sol = cp_model.CpSolver(); sol.parameters.num_workers = 2; sol.parameters.random_seed = seed
sol.parameters.max_time_in_seconds = tlim; sol.parameters.log_search_progress = False
st = sol.Solve(m); print(sol.StatusName(st), sol.WallTime())
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    res = [[[[[a for a in range(4) if sol.Value(y[k, s, j, i, a])][0] if i in support[s][j] else None
               for i in range(L)] for j in range(L)] for s in range(NB)] for k in range(4)]
    json.dump({"L": L, "group": GRP, "base": res}, open(out, "w"))
