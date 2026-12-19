"""Grid skeleton, idea 2: only the low-night pattern is fixed.

Cells (r, c) of a 5x5 grid.  Weeks R1..R4 have hole = row r, weeks C0..C4 have
hole = column c.  Row 0 holds the five players whose second low night is inside
a foursome: (0,0), (0,1) are the two-opponent corners of the diamond and
(0,2), (0,3), (0,4) the star leaves (star profile).  Everything else is free.
Exact feasibility by CP-SAT.

uv run --with ortools python grid_free.py [seconds] [out.json]
"""
import itertools, sys, json
from ortools.sat.python import cp_model
P = lambda r, c: 5 * r + c
E = lambda a, b: (min(a, b), max(a, b))
K = lambda g: [E(a, b) for a, b in itertools.combinations(g, 2)]

def build():
    M = cp_model.CpModel()
    cover = {E(a, b): [] for a, b in itertools.combinations(range(25), 2)}
    deg = {(p, d): [] for p in range(25) for d in (1, 2)}
    info = {}
    def add(w, wl, players, edges, tag):
        v = M.NewBoolVar("")
        info[v.Index()] = (w, tuple(players), tuple(edges), v)
        d = dict.fromkeys(players, 0)
        for a, b in edges:
            cover[E(a, b)].append(v); d[a] += 1; d[b] += 1
        for p, k in d.items():
            if k < 3: deg[p, k].append(v)
            wl[p].append(v)
        return v
    X, L = [P(0, 0), P(0, 1)], [P(0, 2), P(0, 3), P(0, 4)]
    diam, star = [], []
    weeks = [("R", r) for r in range(1, 5)] + [("C", c) for c in range(5)]
    for w, (kind, i) in enumerate(weeks):
        hole = [P(i, c) for c in range(5)] if kind == "R" else [P(r, i) for r in range(5)]
        rest = [p for p in range(25) if p not in hole]
        wl = {p: [] for p in range(25)}
        small = []
        for pair in itertools.combinations(hole, 2):
            trio = [p for p in hole if p not in pair]
            # pair and trio chosen jointly
            small.append(add(w, wl, hole, [pair] + K(trio), "tri"))
            if kind == "C":
                for cen in trio:
                    small.append(add(w, wl, hole, [pair] + [E(cen, q) for q in trio if q != cen], "path"))
        M.AddExactlyOne(small)
        fours = []
        for g in itertools.combinations(rest, 4):
            fours.append(add(w, wl, g, K(g), "k4"))
            if X[0] in g and X[1] in g:
                v = add(w, wl, g, [e for e in K(g) if e != E(*X)], "diamond"); fours.append(v); diam.append(v)
            if all(l in g for l in L):
                cen = [p for p in g if p not in L][0]
                v = add(w, wl, g, [E(cen, l) for l in L], "star"); fours.append(v); star.append(v)
        M.Add(sum(fours) == 5)
        for p in range(25): M.AddExactlyOne(wl[p])
    M.AddExactlyOne(diam); M.AddExactlyOne(star)
    for e, vs in cover.items(): M.AddExactlyOne(vs)
    for k, vs in deg.items(): M.AddExactlyOne(vs)
    return M, info

if __name__ == "__main__":
    t = float(sys.argv[1]) if len(sys.argv) > 1 else 600
    M, info = build()
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = t; S.parameters.num_workers = 14
    S.parameters.log_search_progress = False
    st = S.Solve(M)
    print(S.StatusName(st), len(info), "vars", round(S.WallTime()), "s", flush=True)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        weeks = [[] for _ in range(9)]
        for idx, (w, players, edges, v) in info.items():
            if S.Value(v):
                # split joint hole variable into pair + trio
                if len(players) == 5:
                    pair = edges[0]; trio = [p for p in players if p not in pair]
                    weeks[w].append({"group": [p + 1 for p in pair], "scored": [[pair[0] + 1, pair[1] + 1]]})
                    weeks[w].append({"group": [p + 1 for p in trio], "scored": [[a + 1, b + 1] for a, b in edges[1:]]})
                else:
                    weeks[w].append({"group": [p + 1 for p in players], "scored": [[a + 1, b + 1] for a, b in edges]})
        json.dump(weeks, open(sys.argv[2] if len(sys.argv) > 2 else "grid_free_solution.json", "w"))
