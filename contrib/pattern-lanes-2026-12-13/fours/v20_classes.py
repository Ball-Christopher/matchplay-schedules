"""Group the base weeks from v20_baseweeks.py into classes under: translating one layer,
permuting layers, multiplying x by 2 (all keep 'clash-free Z_5 block with all same-layer
couples'), then find for one representative of each class the least number of
(bowler, lane pair) misses of its 5-week block over all lane assignments (CP-SAT).
usage: v20_classes.py bw20.json out.json"""
import sys, json, itertools
from ortools.sat.python import cp_model
N = 5
weeks = [tuple(tuple(g) for g in w) for w in json.load(open(sys.argv[1]))]
def canon(w):
    return min(tuple(sorted(tuple(sorted((p // N) * N + (p % N + h) % N for p in g)) for g in w)) for h in range(N))
S = {canon(w) for w in weeks}
def gens(w):
    yield canon(tuple(tuple((p + 1) % N if p < N else p for p in g) for g in w))           # shift layer 0
    yield canon(tuple(tuple((p // N) * N + (2 * (p % N)) % N for p in g) for g in w))        # multiply by 2
    yield canon(tuple(tuple(((p // N + 1) % 4) * N + p % N for p in g) for g in w))          # rotate layers
    sw = {0: 1, 1: 0, 2: 2, 3: 3}
    yield canon(tuple(tuple(sw[p // N] * N + p % N for p in g) for g in w))                 # swap layers 0,1
classes = []; seen = set()
for w in sorted(S):
    if w in seen: continue
    orb = {w}; st = [w]
    while st:
        a = st.pop()
        for b in gens(a):
            assert b in S
            if b not in orb: orb.add(b); st.append(b)
    seen |= orb; classes.append((w, len(orb)))
print(len(classes), "classes", [c[1] for c in classes], flush=True)
def block(w):
    return [[[(p // N) * N + (p % N + h) % N for p in g] for g in w] for h in range(N)]
def best_lanes(w, tl=60):
    B = block(w); m = cp_model.CpModel()
    x = {(h, j, l): m.NewBoolVar("") for h in range(N) for j in range(N) for l in range(N)}
    for h in range(N):
        for j in range(N): m.AddExactlyOne(x[h, j, l] for l in range(N))
        for l in range(N): m.AddExactlyOne(x[h, j, l] for j in range(N))
    for j in range(N): m.Add(x[0, j, j] == 1)
    zs = []
    for p in range(20):
        for l in range(N):
            c = sum(x[h, j, l] for h in range(N) for j in range(N) if p in B[h][j])
            z = m.NewBoolVar(""); m.Add(c >= 1).OnlyEnforceIf(z.Not()); m.Add(c == 0).OnlyEnforceIf(z); zs.append(z)
    m.Minimize(sum(zs))
    s = cp_model.CpSolver(); s.parameters.num_workers = 1; s.parameters.max_time_in_seconds = tl
    st = s.Solve(m)
    lanes = [[[l for l in range(N) if s.Value(x[h, j, l])][0] for j in range(N)] for h in range(N)]
    return int(s.ObjectiveValue()), s.StatusName(st), lanes
out = []
for w, n in classes:
    z, st, lanes = best_lanes(w)
    print(z, st, n, w, flush=True)
    out.append({"base": w, "class_size": n, "misses": z, "status": st, "lanes": lanes})
json.dump(out, open(sys.argv[2], "w"))
