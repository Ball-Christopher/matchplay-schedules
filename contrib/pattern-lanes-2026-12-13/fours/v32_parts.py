"""32 bowlers, the Z_7 + four fixed bowlers scheme: single patterns by CP-SAT.
(The scheme cannot give a whole round - see README and v32_obstruction.py.)

Bowlers: 28 'normal' ones (x, i), x in Z_7, layer i in 0..3 (id 7 i + x) and 4 fixed
ones (ids 28..31).  Lane pairs: 0..6 (cyclic) and 7 (fixed).  Z_7 adds to x and to the
cyclic lane pairs.

Long pattern (8 weeks) = fixed week + base week B developed mod 7:
  fixed week: fixed bowlers on lane 7; T+h on lane h, T = {(tau_i, i)};
  B: lane 7 holds one bowler per layer; lanes 0..6 hold 4 groups 'fixed bowler + 3',
     and 3 groups of 4 normal bowlers.
  lanes: bowler (x,i) coming from base point (b,i) on cyclic lane l plays on l - b + x,
     so the six values l - b of a layer must be distinct and avoid -tau_i.
Short pattern (7 weeks) = base week D developed mod 7, same but no fixed week.
Counting forces every 4-normal group to be 3 bowlers of one layer with differences
{1,2,3} plus one other bowler, and each pattern to leave out the same-layer couples of
exactly one layer; we ask that pattern number j (0,1,2 long, 3 short) leaves out layer j
and that fixed bowler k never meets layer MU[j][k] in pattern j (env MU; each column of
MU must be a permutation of the layers).

usage: v32_parts.py long j seed0 count out.jsonl
       v32_parts.py short out.json  slots.json     (slots = mixed classes D must use)
"""
import sys, json, itertools
from ortools.sat.python import cp_model
N = 7; P = 28; INF = 7


def slot(p, q):
    i, b, j, c = p // N, p % N, q // N, q % N
    if i == j:
        d = (b - c) % N; return ("p", i, min(d, N - d))
    if i > j: i, b, j, c = j, c, i, b
    return ("m", i, j, (c - b) % N)


SLOTS = sorted({slot(p, q) for p, q in itertools.combinations(range(P), 2)})


import os
LANES = os.environ.get('NOLANES') is None


MU = json.loads(os.environ.get('MU', '[[0,1,2,3],[1,2,3,0],[2,3,0,1],[3,0,1,2]]'))   # MU[j][k]: layer fixed bowler k never meets in pattern j


def model(long, j, m=None, lanes=None):
    lanes = LANES if lanes is None else lanes
    m = m or cp_model.CpModel()
    x = {(p, l): m.NewBoolVar("") for p in range(P) for l in range(8)}
    inf = {(k, l): m.NewBoolVar("") for k in range(4) for l in range(N)}
    for p in range(P): m.AddExactlyOne(x[p, l] for l in range(8))
    for k in range(4): m.AddExactlyOne(inf[k, l] for l in range(N))
    use = {s: [] for s in SLOTS}
    t = None
    if long:
        t = {(i, a): m.NewBoolVar("") for i in range(4) for a in range(N)}
        for i in range(4): m.AddExactlyOne(t[i, a] for a in range(N))
        for i, i2 in itertools.combinations(range(4), 2):
            for a in range(N):
                for b in range(N):
                    v = m.NewBoolVar("")
                    m.AddBoolAnd([t[i, a], t[i2, b]]).OnlyEnforceIf(v)
                    m.AddBoolOr([t[i, a].Not(), t[i2, b].Not(), v]); use[("m", i, i2, (b - a) % N)].append(v)
    for l in range(N):
        m.Add(sum(inf[k, l] for k in range(4)) <= 1)
        m.Add(sum(x[p, l] for p in range(P)) + sum(inf[k, l] for k in range(4)) == 4)
    for i in range(4):
        m.Add(sum(x[N * i + b, INF] for b in range(N)) == 1)
        for e in range(N if lanes else 0):
            tt = [x[N * i + b, (b + e) % N] for b in range(N)]
            if long: m.Add(sum(tt) + t[i, (-e) % N] <= 1)
            else: m.Add(sum(tt) <= 1)
    for p, q in itertools.combinations(range(P), 2):
        for l in range(8):
            v = m.NewBoolVar("")
            m.AddBoolAnd([x[p, l], x[q, l]]).OnlyEnforceIf(v)
            m.AddBoolOr([x[p, l].Not(), x[q, l].Not(), v]); use[slot(p, q)].append(v)
    u = {}
    for s in SLOTS:
        u[s] = m.NewBoolVar(""); m.Add(sum(use[s]) == u[s])
        if s[0] == "p": m.Add(u[s] == (0 if s[1] == j else 1))
    for k in range(4):
        for i in range(4):
            ts = []
            for l in range(N):
                for b in range(N):
                    v = m.NewBoolVar("")
                    m.AddBoolAnd([inf[k, l], x[N * i + b, l]]).OnlyEnforceIf(v)
                    m.AddBoolOr([inf[k, l].Not(), x[N * i + b, l].Not(), v]); ts.append(v)
            m.Add(sum(ts) == (0 if i == MU[j][k] else 1))
    return m, x, inf, u, t


def groups(sol, x, inf):
    g = [[p for p in range(P) if sol.Value(x[p, l])] for l in range(8)]
    for k in range(4):
        for l in range(N):
            if sol.Value(inf[k, l]): g[l].append(P + k)
    return g


if __name__ == "__main__":
    if sys.argv[1] == "long":
        j, seed0, count, out = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
        m, x, inf, u, t = model(True, j)
        with open(out, "a") as f:
            for seed in range(seed0, seed0 + count):
                sol = cp_model.CpSolver(); sol.parameters.num_workers = 1; sol.parameters.random_seed = seed
                sol.parameters.randomize_search = True; sol.parameters.max_time_in_seconds = 60
                st = sol.Solve(m)
                if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): continue
                tau = [[a for a in range(N) if sol.Value(t[i, a])][0] for i in range(4)]
                miss = [list(s) for s in SLOTS if s[0] == "m" and not sol.Value(u[s])]
                f.write(json.dumps({"j": j, "tau": tau, "B": groups(sol, x, inf), "miss": miss}) + "\n"); f.flush()
    else:
        out = sys.argv[2]; need = {tuple(s) for s in json.load(open(sys.argv[3]))}
        m, x, inf, u, t = model(False, 3)
        for s in SLOTS:
            if s[0] == "m": m.Add(u[s] == (1 if s in need else 0))
        sol = cp_model.CpSolver(); sol.parameters.num_workers = 1; sol.parameters.max_time_in_seconds = 60
        st = sol.Solve(m); print(sol.StatusName(st), sol.WallTime(), flush=True)
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE): json.dump({"D": groups(sol, x, inf)}, open(out, "w"))
