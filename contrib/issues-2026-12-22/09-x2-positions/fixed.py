"""Exact yes/no: groups, lanes and weeks fixed, round 1 fixed. Is there an order inside round 2's groups with gap <= G after every week?
Controls: the same model on the new draws' groups (must be yes for G=1), and G=2 on the current files (must be yes)."""
import json
from rename import *
def ask(W, k, v, G):
    n = len(W)//2; m = cp_model.CpModel(); run = {p: [0]*k for p in range(1, v+1)}
    for t, w in enumerate(W):
        for j in range(0, v, k):
            g = w[j:j+k]
            if t < n:
                for q, p in enumerate(g): run[p][q] += 1
            else:
                z = {(p, q): m.NewBoolVar("") for p in g for q in range(k)}
                for p in g: m.AddExactlyOne(z[p, q] for q in range(k)); run[p] = [run[p][q]+z[p, q] for q in range(k)]
                for q in range(k): m.AddExactlyOne(z[p, q] for p in g)
        if t >= n:
            for p in run:
                for a in range(k):
                    for b in range(k):
                        if a != b: m.Add(run[p][a]-run[p][b] <= G)
        # season totals even: implied by the gap at the last week only for G=1, so ask for it
    T = len(W)
    for p in run:
        for q in range(k): m.AddLinearConstraint(run[p][q], T//k, -(-T//k))
    s = cp_model.CpSolver(); s.parameters.num_workers = 2; s.parameters.max_time_in_seconds = 120; return s.StatusName(s.Solve(m))
for f in ("3way/v12_x2", "4way/v12_x2", "4way/v12_moves_x2", "4way/v20_x2", "4way/v32_x2"):
    d = json.loads((R/(f+".json")).read_text()); e = json.load(open(H/"draws"/(f.replace("/", "_")+".json"))); k, v = d["group"], d["players"]
    # groups shuffled in the controls so the answer isn't handed over
    sh = [[p for j in range(0, v, k) for p in random.sample(w[j:j+k], k)] for w in e["weeks"][len(e["weeks"])//2:]]
    n = len(d["weeks"])//2; bad = sum(len({miss[p][0] for p in g}) < k for miss in [missing(d["weeks"][:n], k, v)] for g in [d["weeks"][n][j:j+k] for j in range(0, v, k)])
    print(f, "| current groups, gap 1:", ask(d["weeks"], k, v, 1), f"({bad} of {v//k} groups in week {n+1} have two bowlers owed the same position) | gap 2:", ask(d["weeks"], k, v, 2), "| new draw's groups, gap 1:", ask(e["weeks"][:n]+sh, k, v, 1), flush=True)
