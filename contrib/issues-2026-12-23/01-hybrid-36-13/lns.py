"""From an exact season, frees K weeks at a time (all choices) and asks CP-SAT for exact lanes with at most W shared lane pairs and nobody on the same lane pair two weeks running, in the week order walk.c gives.
usage: lns.py in.lan out.lan W K"""
import sys, itertools, subprocess; from ortools.sat.python import cp_model
raw = [list(map(int, x.split())) for x in open(sys.argv[1]) if x.strip()]; v, n, R = raw[0]; raw = raw[1:]; W, K = int(sys.argv[3]), int(sys.argv[4]); S = []
for w in range(R):
    wk = []
    for r in raw[w*n:(w+1)*n]:
        g = []; i = 0
        while i < len(r):
            if r[i]: g.append(r[i+1:i+1+r[i]])
            i += r[i] + 1
        wk.append(g)
    S.append(wk)
def lanes(S):
    T = [[0]*v for _ in S]
    for w, wk in enumerate(S):
        for l, c in enumerate(wk):
            for g in c:
                for p in g: T[w][p] = l
    return T
T = lanes(S); o = subprocess.run(['tmp/walk', '1', '1', '1'], input=f"{v} {n} {R}\n" + '\n'.join(' '.join(map(str, t)) for t in T), text=True, capture_output=True).stdout.strip().split('\n')[-1]
S = [S[int(w)] for w in o.split('|')[2].split()[1:]]; T = lanes(S); stay = lambda T: sum(a == b for x, y in zip(T, T[1:]) for a, b in zip(x, y)); print('start', stay(T), 'same-lane weeks', sum(len(c) > 1 for w in S for c in w), 'shared', flush=True)
lo, hi = R//n, -(-R//n); cnt = {}
for k in range(1, K + 1):
    for F in itertools.combinations(range(R), k):
        if any(T[t][p] == T[t+1][p] for t in range(R-1) if t not in F and t+1 not in F for p in range(v)): continue
        wr = sum(len(c) > 1 for w in range(R) if w not in F for c in S[w])
        if wr > W: continue
        c = [[0]*n for _ in range(v)]
        for w in range(R):
            if w not in F:
                for p in range(v): c[p][T[w][p]] += 1
        m = cp_model.CpModel(); X = {}; tot = []; at = {}
        for w in F:
            G = [g for l in S[w] for g in l]
            for i, g in enumerate(G):
                for l in range(n):
                    if all(c[p][l] < hi for p in g) and not any(0 <= u < R and u not in F and T[u][p] == l for u in (w-1, w+1) for p in g):
                        X[w, i, l] = b = m.NewBoolVar('')
                        for p in g: at.setdefault((p, l), {})[w] = b
                m.AddExactlyOne([X[w, i, l] for l in range(n) if (w, i, l) in X])
            for l in range(n):
                y = m.NewBoolVar(''); tot.append(y); z = [X[w, i, l] for i in range(len(G)) if (w, i, l) in X]; m.Add(sum(z) <= 1 + y)
                for i, g in enumerate(G):
                    if len(g) > 2 and (w, i, l) in X: m.Add(sum(z) <= 1).OnlyEnforceIf(X[w, i, l])
        for p in range(v):
            for l in range(n):
                q = at.get((p, l), {}); m.AddLinearConstraint(sum(q.values()), lo - c[p][l], hi - c[p][l])
                for w in q:
                    if w + 1 in q: m.AddBoolOr([q[w].Not(), q[w+1].Not()])
        m.Add(sum(tot) + wr <= W); s = cp_model.CpSolver(); s.parameters.num_workers = 1; s.parameters.max_time_in_seconds = 10; r = s.StatusName(s.Solve(m)); cnt[k, r] = cnt.get((k, r), 0) + 1
        if r in ('OPTIMAL', 'FEASIBLE'):
            for w in F:
                G = [g for l in S[w] for g in l]; S[w] = [[g for i, g in enumerate(G) if (w, i, l) in X and s.Value(X[w, i, l])] for l in range(n)]
            print('FOUND, weeks freed', F, stay(lanes(S)))
            with open(sys.argv[2], 'w') as h:
                print(v, n, R, file=h)
                for w in S:
                    for l in w: print(*([y for g in l for y in [len(g)] + g] or [0]), file=h)
            print(cnt); sys.exit()
print(cnt)
