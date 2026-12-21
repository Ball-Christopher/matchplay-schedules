"""Other way out: keep every group, lane and week, and change only the order within some groups of round 1's last k-1 weeks.
CP-SAT: fewest round-1 groups touched so that weeks n-k+2 .. n+1 use every position once per bowler. Then the rest as finish.py."""
import sys
from rename import *; from finish import colour
for f in sys.argv[1:]:
    d, A, B, k, v, miss = load(f); n = len(A); W = [list(w) for w in A+B]; a = n-k+1; m = cp_model.CpModel(); z = {}; ch = []
    for t in range(a, n+1):
        for l, g in enumerate(W[t]):
            for p in g:
                for q in range(k): z[t, p, q] = m.NewBoolVar("")
                m.AddExactlyOne(z[t, p, q] for q in range(k))
            for q in range(k): m.AddExactlyOne(z[t, p, q] for p in g)
            if t < n:
                b = m.NewBoolVar(""); ch.append(b)
                for q, p in enumerate(g): m.AddImplication(b.Not(), z[t, p, q])
    for p in range(1, v+1):
        for q in range(k): m.AddExactlyOne(z[t, p, q] for t in range(a, n+1))
    m.Minimize(sum(ch)); s = cp_model.CpSolver(); s.parameters.num_workers = 2; s.parameters.max_time_in_seconds = 60; st = s.StatusName(s.Solve(m))
    for t in range(a, n+1): W[t] = [[next(p for p in g if s.Value(z[t, p, q])) for q in range(k)] for g in W[t]]
    L = len(A[0])
    for t in range(n+1, len(W), k):
        rows = colour([g for w in W[t:t+k] for g in w], k); W[t:t+k] = [rows[i:i+L] for i in range(0, len(rows), L)]
    print(f, st, "round-1 groups re-ordered:", int(s.ObjectiveValue()), "of", len(ch), "in weeks", a+1, "-", n, "(proved at least", int(s.BestObjectiveBound()), ")")
    e = {"players": v, "group": k, "lambda": d["lambda"], "weeks": [[p for g in w for p in g] for w in W]}
    if d.get("blocks"): e["blocks"] = d["blocks"]
    (H/"draws").mkdir(exist_ok=True); json.dump(e, open(H/"draws"/(f.replace("/", "_")+"_round1order.json"), "w"))
