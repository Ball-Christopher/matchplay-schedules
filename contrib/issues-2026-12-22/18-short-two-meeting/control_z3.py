"""Positive control for the split searches: the known kind of round of 23 in 8 weeks (0/2/6, two bowlers 1/0/7) under the same kind of symmetry
(cycles 3x7 + X,Y, weeks 3,3,1,1), with X's groups fixed and Y's split in the same way as z3b23_split.py. Must be solved."""
import itertools, random, sys
from orbit_cp import solve
X, Y = 21, 22; F = [(2, [X, Y]), (3, [X, 0, 1, 2]), (3, [Y, 3, 4, 5]), (0, [X, 3, 6, 9]), (1, [X, 12, 15, 18])]; J = []
for a in itertools.combinations((0, 2, 3, 4, 5, 6), 3):
    b = [i for i in (0, 2, 3, 4, 5, 6) if i not in a]
    for ph in itertools.product(range(3), repeat=5):
        P = dict(zip((0, 2, 3, 4, 5, 6), (0,) + ph)); A = [3 * i + P[i] for i in a]; B = [3 * i + P[i] for i in b]
        if {6, 9} & set(A) or {12, 15, 18} & set(B): continue
        J.append(F + [(0, [Y] + A), (1, [Y] + B)])
random.Random(1).shuffle(J); print(len(J), 'cases'); n = 0
for f in J:
    n += 1; r = solve(23, [3] * 7 + [1] * 2, [3, 3, 1, 1], 20, [(0, 2, 6)] * 7 + [(1, 0, 7)] * 2, workers=1, fix=f)
    if r[0] != 'INFEASIBLE': print(n, r, flush=True)
    if r[0] in ('OPTIMAL', 'FEASIBLE'): print('SOLVED, as it should be'); break
