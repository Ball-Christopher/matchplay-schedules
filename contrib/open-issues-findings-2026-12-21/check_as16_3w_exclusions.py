"""CP-SAT proofs ruling out extending 4w of AG(2,4) or either order-4 Latin square
(Z_2 x Z_2 or Z_4) to a 6-week exact-lane covering of K_16 (miss=0)."""
import itertools
from ortools.sat.python import cp_model

def check_fixed(base, name, limit=20.0):
    k_keep = len(base)
    N, W, P = 16, 6, 4
    for i, j in itertools.combinations(range(k_keep), 2):
        for g1 in base[i]:
            for g2 in base[j]:
                assert len(set(g1) & set(g2)) == 1
    model = cp_model.CpModel()
    y_ag = {}
    for w in range(1, k_keep):
        for g in range(4):
            for p in range(4): y_ag[w, g, p] = model.NewBoolVar(f"y_{w}_{g}_{p}")
        for g in range(4): model.Add(sum(y_ag[w, g, p] for p in range(4)) == 1)
        for p in range(4): model.Add(sum(y_ag[w, g, p] for g in range(4)) == 1)
    x = {(w, b, p): model.NewBoolVar(f"x_{w}_{b}_{p}") for w in range(W) for b in range(N) for p in range(P)}
    for b in range(N):
        p0 = next(p for p in range(4) if b in base[0][p])
        for p in range(4): model.Add(x[0, b, p] == (1 if p == p0 else 0))
    for w in range(1, k_keep):
        for b in range(N):
            gw = next(g for g in range(4) if b in base[w][g])
            for p in range(4): model.Add(x[w, b, p] == y_ag[w, gw, p])
    for w in range(k_keep, W):
        for b in range(N): model.Add(sum(x[w, b, p] for p in range(P)) == 1)
        for p in range(P): model.Add(sum(x[w, b, p] for b in range(N)) == 4)
    for b in range(N):
        for p in range(P):
            v = sum(x[w, b, p] for w in range(W))
            model.Add(v >= 1)
            model.Add(v <= 2)
    covered = set()
    for w in range(k_keep):
        for g in base[w]:
            for a, b in itertools.combinations(g, 2): covered.add((min(a, b), max(a, b)))
    missing = [(a, b) for a in range(N) for b in range(a+1, N) if (a, b) not in covered]
    for a, b in missing:
        ms = []
        for w in range(k_keep, W):
            for p in range(P):
                z = model.NewBoolVar(f"z_{w}_{a}_{b}_{p}")
                model.AddBoolAnd([x[w, a, p], x[w, b, p]]).OnlyEnforceIf(z)
                model.AddBoolOr([x[w, a, p].Not(), x[w, b, p].Not()]).OnlyEnforceIf(z.Not())
                ms.append(z)
        model.Add(sum(ms) >= 1)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = limit
    solver.parameters.num_search_workers = 4
    st = solver.Solve(model)
    print(f"{name}: {solver.StatusName(st)} ({solver.WallTime():.2f}s)")

if __name__ == "__main__":
    add = [[0,1,2,3],[1,0,3,2],[2,3,0,1],[3,2,1,0]]
    mul = [[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
    ag = [[tuple(4*x + add[mul[m][x]][c] for x in range(4)) for c in range(4)] for m in range(4)]
    ag.append([tuple(4*c + y for y in range(4)) for c in range(4)])
    z4 = [
        [tuple(4*r + c for c in range(4)) for r in range(4)],
        [tuple(4*r + c for r in range(4)) for c in range(4)],
        [tuple(4*r + ((s - r) % 4) for r in range(4)) for s in range(4)],
    ]
    check_fixed(ag[:4], "AG(2,4) 4 weeks")
    check_fixed(ag[:3], "AG(2,4) 3 weeks (Z_2 x Z_2 Latin square)")
    check_fixed(z4, "Z_4 Latin square (3 weeks)")
