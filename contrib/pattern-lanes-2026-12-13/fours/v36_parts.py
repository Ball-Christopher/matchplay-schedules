"""36 bowlers, step 1: one perfect 9-week pattern as a translate orbit.

Bowlers (b, i): b = (b0, b1) in Z_3 x Z_3, layer i in 0..3, id 9 i + b0 + 3 b1.
Base week B: 9 groups, the group on lane pair (u, v) (index u + 3 v).  Week h = B + h,
and the group from lane (u, v) plays on (u + h0, v): translations (0, h1) keep lanes.
Every bowler visits all 9 lane pairs iff, per layer, the nine values (u - b0, v) of its
base points are distinct.  Same-layer couples with difference (0, +-1) (the 'kernel')
cannot be in B; we require the same-layer classes +-(1,1) and +-(2,1) (the kernels of
the other two long patterns) and leave +-(1,0) optional.  All difference classes used
are different, so the pattern is clash-free.
usage: v36_parts.py seed0 count out.jsonl"""
import sys, json, itertools, os
from ortools.sat.python import cp_model
P = 36


def sub(b, c): return ((b % 3 - c % 3) % 3) + 3 * ((b // 3 - c // 3) % 3)


def slot(p, q):
    i, b, j, c = p // 9, p % 9, q // 9, q % 9
    if i == j:
        d = sub(b, c); return ("p", i, min(d, sub(0, d)))
    if i > j: i, b, j, c = j, c, i, b
    return ("m", i, j, sub(c, b))


SLOTS = sorted({slot(p, q) for p, q in itertools.combinations(range(P), 2)})

if __name__ == "__main__":
    seed0, count, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    m = cp_model.CpModel()
    x = {(p, l): m.NewBoolVar("") for p in range(P) for l in range(9)}
    for p in range(P): m.AddExactlyOne(x[p, l] for l in range(9))
    for l in range(9): m.Add(sum(x[p, l] for p in range(P)) == 4)
    for i in range(4):
        for e in range(3):
            for v in range(3):
                m.AddExactlyOne(x[9 * i + b, (b % 3 + e) % 3 + 3 * v] for b in range(9))
    use = {s: [] for s in SLOTS}
    for p, q in itertools.combinations(range(P), 2):
        for l in range(9):
            t = m.NewBoolVar("")
            m.AddBoolAnd([x[p, l], x[q, l]]).OnlyEnforceIf(t)
            m.AddBoolOr([x[p, l].Not(), x[q, l].Not(), t]); use[slot(p, q)].append(t)
    u = {}
    for s in SLOTS:
        u[s] = m.NewBoolVar(""); m.Add(sum(use[s]) == u[s])
        if s[0] == "p" and s[2] in (4, 5) and os.environ.get("REQUIRE", "1") == "1":
            m.Add(u[s] == 1)     # classes +-(1,1) and +-(2,1) are required (REQUIRE=0 drops this)
    with open(out, "a") as f:
        for seed in range(seed0, seed0 + count):
            sol = cp_model.CpSolver(); sol.parameters.num_workers = int(os.environ.get("WORKERS", "1")); sol.parameters.random_seed = seed
            sol.parameters.randomize_search = "WORKERS" not in os.environ; sol.parameters.max_time_in_seconds = float(os.environ.get("TLIM", "120"))
            st = sol.Solve(m); print(seed, sol.StatusName(st), round(sol.WallTime(), 1), flush=True)
            if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
                f.write(json.dumps([[p for p in range(P) if sol.Value(x[p, l])] for l in range(9)]) + "\n"); f.flush()
