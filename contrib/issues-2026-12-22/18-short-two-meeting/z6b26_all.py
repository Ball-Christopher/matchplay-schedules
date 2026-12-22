"""26 in 10 weeks: every action of order 6 whose square is one of the three order-3 actions not excluded by all_cp.py. python3 z6b26_all.py seconds_each start step"""
import sys, collections
from orbit_cp import solve
from cycle_types_mix import types
from cases import C
R, cl = C['b26']; f = lambda L: ','.join(f'{c}x{k}' for c, k in sorted(collections.Counter(L).items(), reverse=True)); n = collections.Counter()
sq = lambda L: tuple(sorted(x for c in L for x in ([c // 2] * 2 if c % 2 == 0 else [c])))
OK = {(sq([3] * a + [1] * (26 - 3 * a)), sq([3] * b + [1] * (10 - 3 * b))) for a, b in ((8, 3), (8, 2), (6, 2))}
J = [(L, M, W) for L, M, W in types(cl, R, 6) if (sq(L), sq(W)) in OK]; J.sort(key=lambda z: len(z[0]) + len(z[2])); print(len(J), 'actions', flush=True)
for i, (L, M, W) in enumerate(J):
    if i % int(sys.argv[3]) != int(sys.argv[2]): continue
    r = solve(26, L, W, float(sys.argv[1]), M, out='tmp/z6b26all.json', workers=1); n[r[0]] += 1
    if r[0] != 'INFEASIBLE': print(f(L), 'second class', f([c for c, x in zip(L, M) if x == cl[1][1]]), 'weeks', f(W), r, flush=True)
    if r[0] in ('OPTIMAL', 'FEASIBLE'): print('FOUND'); break
print('done', dict(n))
