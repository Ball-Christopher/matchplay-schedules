"""Independent lane-optimum checker (CP-SAT, cross-checked with z3).

A design = list of 8 weeks, each a list of groups (lists of bowlers 1..24).
Exactly one week has eight trios; its lanes are fixed (trio i -> lane i), WLOG.
"""
import itertools, json, sys, time

NL = 8


def validate(weeks, n=24):
    meet = {}
    for w in weeks:
        pts = [b for g in w for b in g]
        assert sorted(pts) == list(range(1, n + 1)), "week not a partition"
        for g in w:
            for a, b in itertools.combinations(sorted(g), 2):
                meet[(a, b)] = meet.get((a, b), 0) + 1
    assert len(meet) == n * (n - 1) // 2 and set(meet.values()) == {1}, "couples not once"
    sizes = sorted(tuple(sorted(len(g) for g in w)) for w in weeks)
    assert sizes == [(3,) * 8] + [(4,) * 6] * 7, sizes


def count_exact(weeks_with_lanes, n=24):
    """weeks_with_lanes[w][L] = group or None."""
    seen = {b: [] for b in range(1, n + 1)}
    for w in weeks_with_lanes:
        for L, g in enumerate(w):
            if g:
                for b in g:
                    seen[b].append(L)
    return sum(1 for b in seen if sorted(seen[b]) == list(range(NL)))


def split(weeks):
    trio = [w for w in weeks if len(w[0]) == 3]
    fours = [w for w in weeks if len(w[0]) == 4]
    assert len(trio) == 1 and len(fours) == 7
    return trio[0], fours


def cpsat_max(weeks, at_least=None, n=24, time_limit=600):
    from ortools.sat.python import cp_model
    trio, fours = split(weeks)
    tl = {b: i for i, g in enumerate(trio) for b in g}  # trio lane fixed
    m = cp_model.CpModel()
    x = {}
    for w, wk in enumerate(fours):
        for g in range(6):
            for L in range(NL):
                x[w, g, L] = m.NewBoolVar("")
            m.AddExactlyOne(x[w, g, L] for L in range(NL))
        for L in range(NL):
            m.AddAtMostOne(x[w, g, L] for g in range(6))
    gof = {(w, b): g for w, wk in enumerate(fours) for g, grp in enumerate(wk) for b in grp}
    ex = {}
    for b in range(1, n + 1):
        ex[b] = e = m.NewBoolVar("")
        for L in range(NL):
            s = sum(x[w, gof[w, b], L] for w in range(7))
            m.Add(s == (0 if L == tl[b] else 1)).OnlyEnforceIf(e)
    tot = sum(ex.values())
    if at_least is None:
        m.Maximize(tot)
    else:
        m.Add(tot >= at_least)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = time_limit
    s.parameters.num_workers = 8
    s.parameters.random_seed = int(__import__("os").environ.get("SEED", "0"))
    t = time.time()
    st = s.Solve(m)
    dt = time.time() - t
    name = s.StatusName(st)
    val = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        lanes = []
        for w, wk in enumerate(fours):
            row = [None] * NL
            for g in range(6):
                for L in range(NL):
                    if s.Value(x[w, g, L]):
                        row[L] = wk[g]
            lanes.append(row)
        lanes.append(list(trio))
        val = count_exact(lanes, n)
    return name, val, dt


def z3_feasible(weeks, k, n=24):
    import z3
    trio, fours = split(weeks)
    tl = {b: i for i, g in enumerate(trio) for b in g}
    s = z3.Solver()
    lane = [[z3.Int(f"l{w}_{g}") for g in range(6)] for w in range(7)]
    for w in range(7):
        for g in range(6):
            s.add(lane[w][g] >= 0, lane[w][g] < NL)
        s.add(z3.Distinct(lane[w]))
    gof = {(w, b): g for w, wk in enumerate(fours) for g, grp in enumerate(wk) for b in grp}
    ex = []
    for b in range(1, n + 1):
        e = z3.Bool(f"e{b}")
        ls = [lane[w][gof[w, b]] for w in range(7)]
        s.add(z3.Implies(e, z3.And(z3.Distinct(ls), *[l != tl[b] for l in ls])))
        ex.append(e)
    s.add(z3.PbGe([(e, 1) for e in ex], k))
    t = time.time()
    r = s.check()
    return str(r), time.time() - t


if __name__ == "__main__":
    d = json.load(open(sys.argv[1]))
    weeks = [[g for g in w if g] for w in d["weeks"]]
    validate(weeks)
    print("design valid (partitions, every couple once, 1 trio + 7 fours weeks)")
    print("file's own lane assignment: exact bowlers =", count_exact(d["weeks"]))
    print("CP-SAT maximise:", cpsat_max(weeks))
    print("CP-SAT >=13:", cpsat_max(weeks, at_least=13))
    print("z3 >=12:", z3_feasible(weeks, 12))
    print("z3 >=13:", z3_feasible(weeks, 13))
