"""26 bowlers, 10 weeks, order 3 (cycles 3x8 + X,Y; weeks 3,3,3,1): X's groups fixed by relabelling ({X C0 C1}, {X C2 C3 C4}, {X C5 C6 C7} in
base weeks 0,1,2), split by Y's trio and two fours, up to the swaps that keep X's groups. python3 z3b26_split.py seconds_each start step [limit]"""
import sys, itertools, collections, random
from orbit_cp import solve
X, Y = 24, 25; mx = [(2, 1, 7)] * 8 + [(1, 3, 6)] * 2; XG = [(0, 1), (2, 3, 4), (5, 6, 7)]
sym = [dict(enumerate(a + b + c)) for a in itertools.permutations(XG[0]) for b in itertools.permutations(XG[1]) for c in itertools.permutations(XG[2])]
sym += [dict(enumerate(a + c + b)) for a in itertools.permutations(XG[0]) for b in itertools.permutations(XG[1]) for c in itertools.permutations(XG[2])]
same = {frozenset(e) for g in XG for e in itertools.combinations(g, 2)}; J = {}
wk = lambda i: 0 if i < 2 else 1 if i < 5 else 2           # base week in which X meets cycle i (at phase 0)
for t in itertools.combinations(range(8), 2):
    R = [i for i in range(8) if i not in t]
    for f in itertools.combinations(R[1:], 2):
        f1 = (R[0],) + f; f2 = tuple(i for i in R if i not in f1)
        for ws in itertools.permutations(range(3)):
            g = list(zip(ws, (t, f1, f2)))
            for ph in itertools.product(range(3), repeat=8):
                if any(wk(i) == w and ph[i] == 0 for w, S in g for i in S): continue
                if any(frozenset((i, j)) in same and ph[i] == ph[j] for _, S in g for i, j in itertools.combinations(S, 2)): continue
                a = tuple(sorted((w, tuple(sorted((i, ph[i]) for i in S))) for w, S in g))
                J[a] = 1
def canon(a):
    out = []
    for k, m in enumerate(sym):
        q = {0: 0, 1: 1, 2: 2} if k < 72 else {0: 0, 1: 2, 2: 1}
        out.append(tuple(sorted((q[w], tuple(sorted((m[i], p) for i, p in S))) for w, S in a)))
    return min(out)
reps = []; seen = set()
for a in J:
    if a not in seen:
        reps.append(a)
        for k, m in enumerate(sym):
            q = {0: 0, 1: 1, 2: 2} if k < 72 else {0: 0, 1: 2, 2: 1}
            seen.add(tuple(sorted((q[w], tuple(sorted((m[i], p) for i, p in S))) for w, S in a)))
random.Random(1).shuffle(reps); print(len(J), 'raw,', len(reps), 'cases', flush=True)
n = collections.Counter(); secs, s0, st = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); lim = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
for i, a in enumerate(reps[s0::st][:lim]):
    fx = [(3, [X, Y])] + [(w, [X] + [3 * j for j in c]) for w, c in enumerate(XG)] + [(w, [Y] + [3 * j + p for j, p in S]) for w, S in a]
    s = solve(26, [3] * 8 + [1] * 2, [3, 3, 3, 1], secs, mx, out='tmp/z3b26.json', workers=1, fix=fx); n[s[0]] += 1; print(i, s[0], f'{s[2]:.0f}s', s[3], dict(n), flush=True)
    if s[0] in ('OPTIMAL', 'FEASIBLE'): print('FOUND', fx); break
print('done', dict(n))
