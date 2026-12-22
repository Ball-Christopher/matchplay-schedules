"""z6b26.py split further by Y's foursome in the 6-cycle of weeks: {Y, C0+p, 12+q, 18+r}, q <= r (C2 and C3 can be swapped).
python3 z6b26_split.py seconds_each start step   (runs every step-th case)"""
import sys, itertools, collections
from orbit_cp import solve
X, Y = 24, 25; mx = [(2, 1, 7)] * 4 + [(1, 3, 6)] * 2; fx = [(2, [X, Y]), (1, [X, 0, 3]), (0, [X, 6, 12, 18])]
J = [(h, p, q, r) for h in range(3) for p in range(6) for q in range(6) for r in range(q, 6)]; n = collections.Counter(); secs, a, b = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
for i, (h, p, q, r) in enumerate(J):
    if i % b != a: continue
    s = solve(26, [6] * 4 + [1] * 2, [6, 3, 1], secs, mx, out='tmp/z6b26.json', workers=1, fix=fx + [(1, [Y, 6 + h, 9 + h]), (0, [Y, p, 12 + q, 18 + r])]) if (0, q) != (0, 0) and r != 0 else ('INFEASIBLE', 0, 0, 0)
    n[s[0]] += 1; print((h, p, q, r), *s[:1], f'{s[2]:.0f}s', s[3], dict(n), flush=True)
    if s[0] in ('OPTIMAL', 'FEASIBLE'): print('FOUND'); break
print(len(J), 'cases,', dict(n))
