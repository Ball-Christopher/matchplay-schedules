"""Fewer wrapped lane pairs with the lanes kept exact: frees the kept week and up to K others, CP-SAT fits them again. usage: wraps.py in.lan out.lan K seconds_per_try"""
import sys, itertools; from ortools.sat.python import cp_model
L = [list(map(int, x.split())) for x in open(sys.argv[1]) if x.strip()]; v, n, R = L[0]; L = L[1:]; K = int(sys.argv[3])
S = []
for w in range(R):
    wk = []
    for r in L[w*n:(w+1)*n]:
        g = []; i = 0
        while i < len(r):
            if r[i]: g.append(r[i+1:i+1+r[i]])
            i += r[i] + 1
        wk.append(g)
    S.append(wk)
lo, hi = R//n, -(-R//n); wr = lambda S: sum(len(g) > 1 for w in S for g in w); D = max(range(R), key=lambda w: sum(map(len, S[w]))); best = wr(S); print('start', best)
low = sum(max(0, sum(map(len, w)) - n) for w in S); st = {}
for k in range(K + 1):
    for o in itertools.combinations([w for w in range(R) if w != D], k):
        if best == low: break
        F = (D,) + o; c = [[0]*n for _ in range(v)]
        for w in range(R):
            if w not in F:
                for l in range(n):
                    for g in S[w][l]:
                        for p in g: c[p][l] += 1
        m = cp_model.CpModel(); X = {}; tot = []; cov = [[[] for _ in range(n)] for _ in range(v)]
        for w in F:
            G = [g for l in S[w] for g in l]
            for i, g in enumerate(G):
                for l in range(n):
                    if all(c[p][l] < hi for p in g): X[w, i, l] = b = m.NewBoolVar(''); [cov[p][l].append(b) for p in g]
                m.AddExactlyOne(X[w, i, l] for l in range(n) if (w, i, l) in X)
            for l in range(n):
                y = m.NewBoolVar(''); tot.append(y); z = [X[w, i, l] for i, g in enumerate(G) if (w, i, l) in X]; m.Add(sum(z) <= 1 + y)
                for i, g in enumerate(G):
                    if len(g) > 2 and (w, i, l) in X: m.Add(sum(z) <= 1).OnlyEnforceIf(X[w, i, l])
        for p in range(v):
            for l in range(n): m.AddLinearConstraint(sum(cov[p][l]), lo - c[p][l], hi - c[p][l])
        m.Add(sum(tot) <= best - 1); m.Minimize(sum(tot)); s = cp_model.CpSolver(); s.parameters.num_workers = 2; s.parameters.max_time_in_seconds = float(sys.argv[4]); r = s.Solve(m); st[k, s.StatusName(r)] = st.get((k, s.StatusName(r)), 0) + 1
        if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            for w in F:
                G = [g for l in S[w] for g in l]; S[w] = [[g for i, g in enumerate(G) if (w, i, l) in X and s.Value(X[w, i, l])] for l in range(n)]
            best = wr(S); print('wraps', best, 'weeks freed', F, flush=True)
print('final', best, 'lower bound', low, st)
with open(sys.argv[2], 'w') as f:
    print(v, n, R, file=f)
    for w in S:
        for l in w: print(*([y for g in l for y in [len(g)] + g] or [0]), file=f)
