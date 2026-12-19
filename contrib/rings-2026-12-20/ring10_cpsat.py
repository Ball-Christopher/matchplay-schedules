"""Ring of ten, clean, decided case by case with CP-SAT (physical draw only).

Set-up (Fable, contrib/fable-asym25-2026-12-19 section 7): R = 0..9 play the
circle method, week w pairs {w+i, w-i} mod 9 (i = 1..4) and {9, w}. All ten
are clean. Then E0 (R pairs alone, the weekly pair) and E1 (R pairs taking one
free player, the weekly trio) are disjoint rainbow matchings, every other R
pair takes two free players, and each of the 15 free players follows a rainbow
matching ("route"). In each week the idle free players form the two remaining
groups, whose sizes follow from whether the week holds an E0 and/or E1 pair.

A clean exact draw needs every free couple to share a group at least once
(111 shared groups for 105 couples, so at most six repeats). This script fixes
E0 up to the 54 symmetries of the ring and E1 up to the stabiliser of E0, and
asks CP-SAT for routes and idle groups giving full free coverage. INFEASIBLE in
every case rules out the clean ring of ten. A feasible physical draw would
still need a 1/1/7 scoring (checked separately).

Run: uv run --with ortools python ring10_cpsat.py [seconds_per_case]
"""
import json, sys, time
from itertools import combinations
from ortools.sat.python import cp_model
import ring10_stageA as A

LIMIT = float(sys.argv[1]) if len(sys.argv) > 1 else 600
F = 15
W = range(9)
EW = {w: [e for e in A.EDGES if A.week(e) == w] for w in W}


def e1_reps(E0):
    stab = [s for s in A.SYMS if A.img(E0, s) == tuple(sorted(E0))]
    seen, reps = set(), []
    for m in A.RAINBOW:
        if set(m) & set(E0) or m in seen:
            continue
        seen |= {A.img(m, s) for s in stab}
        reps.append(m)
    return reps, len(stab)


def solve(E0, E1, maximise=False):
    E0, E1 = set(E0), set(E1)
    need = {e: (0 if e in E0 else 1 if e in E1 else 2) for e in A.EDGES}
    routes = [m for m in A.RAINBOW if all(need[e] > 0 for e in m)]
    m = cp_model.CpModel()
    x = [[m.NewBoolVar("") for _ in routes] for _ in range(F)]
    rid = []
    for f in range(F):
        m.AddExactlyOne(x[f])
        r = m.NewIntVar(0, len(routes) - 1, "")
        m.Add(r == sum(i * v for i, v in enumerate(x[f])))
        rid.append(r)
    for f in range(F - 1):
        m.Add(rid[f] <= rid[f + 1])            # free players are interchangeable
    y = [{e: sum(x[f][i] for i, r in enumerate(routes) if e in r) for e in A.EDGES} for f in range(F)]
    for e in A.EDGES:
        m.Add(sum(y[f][e] for f in range(F)) == need[e])
    # idle groups: sizes per week
    idle, z = {}, {}
    for w in W:
        a = any(e in E0 for e in EW[w]); b = any(e in E1 for e in EW[w])
        sizes = {(1, 1): (4, 4), (1, 0): (4, 3), (0, 1): (4, 2), (0, 0): (3, 2)}[(a, b)]
        for f in range(F):
            iv = m.NewBoolVar("")
            m.Add(iv == 1 - sum(y[f][e] for e in EW[w]))
            idle[f, w] = iv
            z[f, w] = m.NewBoolVar("")          # 1 = first idle group
            m.AddImplication(z[f, w], iv)
        m.Add(sum(z[f, w] for f in range(F)) == sizes[0])
        m.Add(sum(idle[f, w] for f in range(F)) == sum(sizes))
    # every free couple shares a group at least once
    covered = []
    for f, g in combinations(range(F), 2):
        lits = []
        for e in A.EDGES:
            if need[e] == 2:
                s = m.NewBoolVar("")
                m.AddBoolAnd([s.Not()]).OnlyEnforceIf(s.Not())
                # s -> both host e
                ye_f = m.NewBoolVar(""); m.Add(y[f][e] == 1).OnlyEnforceIf(ye_f); m.Add(y[f][e] == 0).OnlyEnforceIf(ye_f.Not())
                ye_g = m.NewBoolVar(""); m.Add(y[g][e] == 1).OnlyEnforceIf(ye_g); m.Add(y[g][e] == 0).OnlyEnforceIf(ye_g.Not())
                m.AddImplication(s, ye_f); m.AddImplication(s, ye_g)
                lits.append(s)
        for w in W:
            for side in (0, 1):
                s = m.NewBoolVar("")
                m.AddImplication(s, idle[f, w]); m.AddImplication(s, idle[g, w])
                if side == 0:
                    m.AddImplication(s, z[f, w]); m.AddImplication(s, z[g, w])
                else:
                    m.AddImplication(s, z[f, w].Not()); m.AddImplication(s, z[g, w].Not())
                lits.append(s)
        if maximise:
            c = m.NewBoolVar(""); m.AddBoolOr(lits).OnlyEnforceIf(c); covered.append(c)
        else:
            m.AddBoolOr(lits)
    if maximise:
        m.Maximize(sum(covered))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = LIMIT
    s.parameters.num_workers = 8
    st = s.Solve(m)
    out = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        out = {"routes": [routes[next(i for i, v in enumerate(x[f]) if s.Value(v))] for f in range(F)],
               "idle_groups": {w: [[f for f in range(F) if s.Value(idle[f, w]) and s.Value(z[f, w]) == side]
                                   for side in (1, 0)] for w in W}}
    if maximise:
        return s.StatusName(st), s.WallTime(), (s.ObjectiveValue(), s.BestObjectiveBound())
    return s.StatusName(st), s.WallTime(), out


if __name__ == "__main__":
    results = []
    for k, E0 in enumerate(A.reps):
        reps, ns = e1_reps(E0)
        print(f"E0 class {k}: stabiliser {ns}, {len(reps)} E1 cases", flush=True)
        for j, E1 in enumerate(reps):
            st, t, out = solve(E0, E1)
            print(f"  E0 {k} E1 {j}: {st} {t:.1f}s", flush=True)
            results.append({"E0": k, "E1": j, "status": st, "seconds": round(t, 1), "E0m": E0, "E1m": E1, "draw": out})
            json.dump(results, open("ring10_results.json", "w"))
    from collections import Counter
    print(Counter(r["status"] for r in results))
