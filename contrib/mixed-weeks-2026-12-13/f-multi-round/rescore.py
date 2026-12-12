"""Choose the scoring night of every couple in a covering (weeks of groups) by CP-SAT, with chosen bowler types."""
from itertools import combinations
from collections import defaultdict
from ortools.sat.python import cp_model
def rescore(weeks, v, kinds, sec=60, workers=4, seed=1):
    """weeks: lists of groups (1-based). kinds: list of (a1, a2, a3, how many bowlers, or None for free).
    Returns (scored lists in the shape of weeks, kind index per bowler) or None."""
    m = cp_model.CpModel(); at = defaultdict(list); deg = defaultdict(list)
    for t, w in enumerate(weeks):
        for i, g in enumerate(w):
            for c in combinations(sorted(g), 2): at[c].append((t, i))
    x = {}
    for c in combinations(range(1, v + 1), 2):
        if not at[c]: return None
        for t, i in at[c]: x[c, t, i] = m.NewBoolVar('') if len(at[c]) > 1 else 1; deg[c[0], t].append(x[c, t, i]); deg[c[1], t].append(x[c, t, i])
        if len(at[c]) > 1: m.AddExactlyOne(x[c, t, i] for t, i in at[c])
    z = {(p, j): m.NewBoolVar('') for p in range(1, v + 1) for j in range(len(kinds))}
    for p in range(1, v + 1):
        m.AddExactlyOne(z[p, j] for j in range(len(kinds))); n = {1: [], 2: [], 3: []}
        for t in range(len(weeks)):
            d = deg[p, t]; b = {k: m.NewBoolVar('') for k in (1, 2, 3)}; m.AddExactlyOne(b.values()); m.Add(sum(d) == b[1] + 2 * b[2] + 3 * b[3])
            for k in b: n[k].append(b[k])
        for k in (1, 2, 3): m.Add(sum(n[k]) == sum(kinds[j][k - 1] * z[p, j] for j in range(len(kinds))))
    for j, kd in enumerate(kinds):
        if kd[3] is not None: m.Add(sum(z[p, j] for p in range(1, v + 1)) == kd[3])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = sec; s.parameters.num_workers = workers; s.parameters.random_seed = seed
    r = s.Solve(m)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): rescore.status = s.StatusName(r); return None
    sc = [[[] for _ in w] for w in weeks]
    for (c, t, i), y in x.items():
        if (y if isinstance(y, int) else s.Value(y)): sc[t][i].append(list(c))
    return sc, [next(j for j in range(len(kinds)) if s.Value(z[p, j])) for p in range(1, v + 1)]
