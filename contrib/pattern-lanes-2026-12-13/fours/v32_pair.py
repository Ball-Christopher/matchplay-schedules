"""32 bowlers (superseded by v32_obstruction.py): fix two long patterns (types 0 and 1, disjoint unused
classes) from v32_parts.py and solve jointly for the third long pattern and the short one.
usage: v32_pair.py dir part nparts out.json [time per pair]"""
import sys, json, os
from ortools.sat.python import cp_model
import v32_parts as vp
d, part, nparts, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
tl = float(sys.argv[5]) if len(sys.argv) > 5 else 60
mixed = [s for s in vp.SLOTS if s[0] == "m"]
L = [[json.loads(l) for l in open(os.path.join(d, f"long_{j}.jsonl"))] for j in range(2)]
n = 0
for ia, a in enumerate(L[0]):
    ma = {tuple(s) for s in a["miss"]}
    for ib, b in enumerate(L[1]):
        mb = {tuple(s) for s in b["miss"]}
        if ma & mb: continue
        if tuple((t - a["tau"][0]) % 7 for t in a["tau"]) == tuple((t - b["tau"][0]) % 7 for t in b["tau"]): continue
        n += 1
        if n % nparts != part: continue
        # quick filter: D is already determined on the layer pairs (2,3), (1,2), (0,2)
        m0, x0, i0, u0, _ = vp.model(False, 3)
        for s in mixed:
            if (s[1], s[2]) in ((2, 3), (1, 2), (0, 2)): m0.Add(u0[s] == (1 if (s in ma or s in mb) else 0))
        s0 = cp_model.CpSolver(); s0.parameters.num_workers = 1; s0.parameters.max_time_in_seconds = 10
        if s0.Solve(m0) == cp_model.INFEASIBLE:
            print(n, (ia, ib), "filtered", round(s0.WallTime(), 2), flush=True); continue
        m = cp_model.CpModel()
        _, xc, ic, uc, tc = vp.model(True, 2, m, lanes=os.environ.get('NLC') is None)
        _, xd, idd, ud, _ = vp.model(False, 3, m, lanes=os.environ.get('NLD') is None)
        for s in mixed:
            if s in ma or s in mb:
                m.Add(uc[s] == 1); m.Add(ud[s] == 1)
            else: m.Add(uc[s] + ud[s] == 1)
        sol = cp_model.CpSolver(); sol.parameters.num_workers = 1; sol.parameters.max_time_in_seconds = tl
        sol.parameters.random_seed = n
        st = sol.Solve(m); print(n, (ia, ib), sol.StatusName(st), round(sol.WallTime(), 2), flush=True)
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            tau = [[x for x in range(7) if sol.Value(tc[i, x])][0] for i in range(4)]
            json.dump({"long": [{"tau": a["tau"], "B": a["B"]}, {"tau": b["tau"], "B": b["B"]},
                                {"tau": tau, "B": vp.groups(sol, xc, ic)}], "D": vp.groups(sol, xd, idd)}, open(out, "w"))
            sys.exit()
