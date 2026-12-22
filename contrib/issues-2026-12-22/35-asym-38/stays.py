"""From exact lanes: fewer bowlers on the same lane pair two weeks running. CP-SAT frees a few weeks at a time, keeps lanes exact,
then the exact order DP. usage: stays.py weeks.json start-lanes seconds seed out"""
import json, sys, random, time
from ortools.sat.python import cp_model
W = json.load(open(sys.argv[1])); L = 10; cur = {}; order = []
for line in open(sys.argv[2]): w, *l = map(int, line.split()); cur[w] = l; order.append(w)
random.seed(int(sys.argv[4])); T = time.time(); at = lambda w: {p: l for g, l in zip(W[w], cur[w]) for p in g}
def dp():
    A = [at(w) for w in range(13)]; s = [[sum(A[a][p] == A[b][p] for p in A[a]) for b in range(13)] for a in range(13)]; f = {(1 << w, w): (0, None) for w in range(13)}
    for q in range(1, 8192):
        for w in range(13):
            if q >> w & 1 and (q, w) in f:
                c = f[q, w][0]
                for u in range(13):
                    if not q >> u & 1:
                        k = (q | 1 << u, u)
                        if k not in f or f[k][0] > c + s[w][u]: f[k] = (c + s[w][u], w)
    c, w = min((f[8191, w][0], w) for w in range(13)); q = 8191; o = []
    while w is not None: o.append(w); p = f[q, w][1]; q ^= 1 << w; w = p
    return c, o[::-1]
best, order = dp(); print('start', best, flush=True); it = 0
while best and time.time() - T < float(sys.argv[3]):
    it += 1; F = random.sample(range(13), random.choice((3, 4, 5))); m = cp_model.CpModel(); x = {}; A = {w: at(w) for w in range(13)}
    for w in F:
        for i, g in enumerate(W[w]):
            for l in range(L): x[w, i, l] = m.NewBoolVar('')
            m.AddExactlyOne(x[w, i, l] for l in range(L))
        for l in range(L): m.Add(sum(len(g) * x[w, i, l] for i, g in enumerate(W[w])) <= 4)
    idx = {(w, p): i for w in F for i, g in enumerate(W[w]) for p in g}; v = lambda w, p, l: x[w, idx[w, p], l] if w in F else int(A[w][p] == l); obj = []
    for p in range(1, 39):
        for l in range(L): m.AddLinearConstraint(sum(v(w, p, l) for w in range(13)), 1, 2)
        for a, b in zip(order, order[1:]):
            if a in F or b in F:
                for l in range(L):
                    s = v(a, p, l) + v(b, p, l)
                    if isinstance(s, int): continue
                    u = m.NewBoolVar(''); m.Add(s <= 1 + u); obj.append(u)
    m.Minimize(20 * sum(obj) - sum(random.choice((0, 0, 1)) * y for y in x.values())); s = cp_model.CpSolver(); s.parameters.num_workers = 1; s.parameters.max_time_in_seconds = 10; s.parameters.random_seed = it
    if s.Solve(m) in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        old = {w: cur[w] for w in F}
        for w in F: cur[w] = [next(l for l in range(L) if s.Value(x[w, i, l])) for i in range(len(W[w]))]
        c, o = dp()
        if c > best: cur.update(old)
        else:
            if c < best: print(it, c, flush=True)
            best, order = c, o
open(sys.argv[5], 'w').write('\n'.join(' '.join(map(str, [w] + cur[w])) for w in order) + '\n'); print('end', best, 'steps', it)
