"""23 bowlers, 9 weeks, order 3 (cycles 3x7 + X,Y; weeks 3,3,1,1,1), as z3cases.py but split by Y's trio and four as well.
C0 and C2 are turned so that Y meets bowlers 0 and 6; C4-C6 (alike for X's trio choice) are taken up to swaps. python3 z3b23_split.py seconds_each start step"""
import sys, itertools, collections
from orbit_cp import solve
X, Y = 21, 22; mx = [(2, 1, 6)] * 7 + [(1, 3, 5)] * 2; F = [(2, [X, Y]), (3, [X, 0, 1, 2]), (3, [Y, 3, 4, 5]), (4, [X, 6, 7, 8]), (4, [Y, 9, 10, 11])]
J = {}
for t in ((1, 3), (1, 4), (4, 5)):
    xt = [3 * i for i in t]; xf = [3 * i for i in (1, 3, 4, 5, 6) if i not in t]
    for wt in (0, 1):                       # base week of Y's trio; its four is in the other one
        for yt in itertools.combinations((0, 2, 4, 5, 6), 2):
            for ph in itertools.product(range(3), repeat=3):
                P = {0: 0, 2: 6, 4: 12 + ph[0], 5: 15 + ph[1], 6: 18 + ph[2]}; a = [P[i] for i in yt]; b = [P[i] for i in P if i not in yt]
                xs = {0: xt, 1: xf}
                if set(xs[wt]) & set(a) or set(xs[1 - wt]) & set(b): continue       # one bowler in two groups the same week
                k = min(str((sorted((m.get(i, i), 0) for i in t), wt, sorted(m.get(i, i) for i in yt), sorted((m.get(i, i), P[i] % 3) for i in (4, 5, 6))))
                        for q in itertools.permutations((4, 5, 6)) for m in [dict(zip((4, 5, 6), q))] if sorted(m.get(i, i) for i in t) == sorted(t))
                d = lambda S: {(x // 3, y // 3, (y - x) % 3) for x, y in itertools.combinations(sorted(S), 2)}
                if (d(xt) | d(xf)) & (d(a) | d(b)): continue                        # a couple meeting twice
                J.setdefault(k, F + [(0, [X] + xt), (1, [X] + xf), (wt, [Y] + a), (1 - wt, [Y] + b)])
n = collections.Counter(); secs, a, b = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); print(len(J), 'cases', flush=True); u = []
for i, (k, fx) in enumerate(J.items()):
    if i % b != a: continue
    s = solve(23, [3] * 7 + [1] * 2, [3, 3, 1, 1, 1], secs, mx, out='tmp/z3b23.json', workers=1, fix=fx); n[s[0]] += 1; print(i, s[0], f'{s[2]:.0f}s', s[3], dict(n), flush=True)
    if s[0] in ('OPTIMAL', 'FEASIBLE'): print('FOUND', fx); break
print('done', dict(n))
