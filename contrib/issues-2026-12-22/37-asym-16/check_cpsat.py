"""Second proof, separate from words.c: CP-SAT on x[bowler, week, lane pair].
16 bowlers, 6 weeks, 4 lane pairs, four on each, 1 or 2 visits to every pair, and at most `miss`
couples who never meet.  Without --free, bowlers 0 and 1 are made to meet in weeks 0-2 (the counting
argument in README.md says some couple does), which leaves two cases for their lane pairs.
--free drops that and fixes only bowler 0's lane pairs.
usage: check_cpsat.py miss seconds [--free]"""
import itertools, sys
from ortools.sat.python import cp_model
miss, limit = int(sys.argv[1]), float(sys.argv[2])
N, W, P = 16, 6, 4
def run(name, fix):
    m = cp_model.CpModel()
    x = {k: m.NewBoolVar("") for k in itertools.product(range(N), range(W), range(P))}
    for b in range(N):
        for w in range(W): m.AddExactlyOne(x[b, w, p] for p in range(P))
        for p in range(P): m.AddLinearConstraint(sum(x[b, w, p] for w in range(W)), 1, 2)
    for w in range(W):
        for p in range(P): m.Add(sum(x[b, w, p] for b in range(N)) == 4)
    for b, w, p in fix: m.Add(x[b, w, p] == 1)
    never = []
    for a, b in itertools.combinations(range(N), 2):
        t = []
        for w in range(W):
            for p in range(P):
                z = m.NewBoolVar("")
                m.AddImplication(z, x[a, w, p]); m.AddImplication(z, x[b, w, p])
                m.AddBoolOr([z, x[a, w, p].Not(), x[b, w, p].Not()])
                t.append(z)
        u = m.NewBoolVar(""); never.append(u); m.AddBoolOr(t + [u])
    m.Add(sum(never) <= miss)
    # each bowler has 18 seats beside them for 15 opponents: redundant, but speeds the proof
    s = cp_model.CpSolver(); s.parameters.num_workers = 2; s.parameters.max_time_in_seconds = limit
    r = s.StatusName(s.Solve(m)); print(name, r, f"{s.WallTime():.0f}s", flush=True)
    if r in ("OPTIMAL", "FEASIBLE"):
        for w in range(W): print("|".join(" ".join(str(b + 1) for b in range(N) if s.Value(x[b, w, p])) for p in range(P)))
if "--free" in sys.argv:
    run("free", [(0, w, p) for w, p in enumerate((0, 0, 1, 1, 2, 3))])
else:
    for name, l in (("lanes 0,0,1", (0, 0, 1)), ("lanes 0,1,2", (0, 1, 2))):
        run(name, [(b, w, p) for b in (0, 1) for w, p in enumerate(l)])
