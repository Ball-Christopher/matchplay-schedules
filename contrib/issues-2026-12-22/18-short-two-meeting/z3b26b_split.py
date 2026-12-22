"""26 bowlers, 10 weeks, order 3 (cycles 3x8 + X,Y; weeks 3,3,1,1,1,1): fixed weeks {XY}; {X C0}{Y C1}; {X C2}{Y C3}; {X C4}{Y C5}.
Same splitting as z3b23_split.py. C0, C2, C4 are turned so that Y meets bowlers 0, 6 and 12. python3 z3b26b_split.py seconds_each start step"""
import sys, itertools, collections
from orbit_cp import solve
X, Y = 24, 25; mx = [(2, 1, 7)] * 8 + [(1, 3, 6)] * 2; F = [(2, [X, Y]), (3, [X, 0, 1, 2]), (3, [Y, 3, 4, 5]), (4, [X, 6, 7, 8]), (4, [Y, 9, 10, 11]), (5, [X, 12, 13, 14]), (5, [Y, 15, 16, 17])]
J = {}
for t in ((1, 3), (1, 6), (6, 7)):
    xt = [3 * i for i in t]; xf = [3 * i for i in (1, 3, 5, 6, 7) if i not in t]
    for wt in (0, 1):                       # base week of Y's trio; its four is in the other one
        for yt in itertools.combinations((0, 2, 4, 6, 7), 2):
            for ph in itertools.product(range(3), repeat=2):
                P = {0: 0, 2: 6, 4: 12, 6: 18 + ph[0], 7: 21 + ph[1]}; a = [P[i] for i in yt]; b = [P[i] for i in P if i not in yt]
                xs = {0: xt, 1: xf}
                if set(xs[wt]) & set(a) or set(xs[1 - wt]) & set(b): continue       # one bowler in two groups the same week
                sw = lambda q: str((wt, sorted(q.get(i, i) for i in yt), sorted((q.get(i, i), P[i] % 3) for i in (6, 7))))
                k = str(t) + (sw({}) if t == (1, 6) else min(sw({}), sw({6: 7, 7: 6})))
                d = lambda S: {(x // 3, y // 3, (y - x) % 3) for x, y in itertools.combinations(sorted(S), 2)}
                if (d(xt) | d(xf)) & (d(a) | d(b)): continue                        # a couple meeting twice
                J.setdefault(k, F + [(0, [X] + xt), (1, [X] + xf), (wt, [Y] + a), (1 - wt, [Y] + b)])
n = collections.Counter(); secs, a, b = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); print(len(J), 'cases', flush=True); u = []
for i, (k, fx) in enumerate(J.items()):
    if i % b != a: continue
    s = solve(26, [3] * 8 + [1] * 2, [3, 3, 1, 1, 1, 1], secs, mx, out='tmp/z3b26b.json', workers=1, fix=fx); n[s[0]] += 1; print(i, s[0], f'{s[2]:.0f}s', s[3], dict(n), flush=True)
    if s[0] in ('OPTIMAL', 'FEASIBLE'): print('FOUND', fx); break
print('done', dict(n))
