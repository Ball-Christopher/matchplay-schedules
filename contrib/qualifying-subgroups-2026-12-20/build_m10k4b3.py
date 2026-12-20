"""Rebuild 10 pairs x 4 for 3 blocks with no separate subgroups.

Keeps the published ten fields (no repeat meeting, every bowler on distinct
pairs and distinct positions), adds every two pairs sharing 2 or 3 bowlers
(the even split of 120 links over 45 pair couples), and minimises walking
(worst walk + longest move, then total). Distance and lambda2 are measured after.
Run: uv run --with ortools --with numpy python build_m10k4b3.py [seconds] [min_link max_link out.json]
"""
import json, sys, os
from itertools import combinations
from ortools.sat.python import cp_model
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../qualifying"))
import model
from connect import connect

M, K, B = 10, 4, 3
n = M * K
LIM = float(sys.argv[1]) if len(sys.argv) > 1 else 120
CMIN, CMAX = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (2, 3)
OUT = sys.argv[4] if len(sys.argv) > 4 else "m10k4b3_connected.json"
m = cp_model.CpModel()
x = {(b, t, p): m.NewBoolVar("") for b in range(n) for t in range(B) for p in range(M)}
y = {(b, t, q): m.NewBoolVar("") for b in range(n) for t in range(B) for q in range(K)}
for b in range(n):
    for p in range(M):
        m.Add(x[b, 0, p] == int(b // K == p))
    for q in range(K):
        m.Add(y[b, 0, q] == int(b % K == q))
        m.Add(sum(y[b, t, q] for t in range(B)) <= 1)   # distinct positions
    for t in range(B):
        m.AddExactlyOne(x[b, t, p] for p in range(M))
        m.AddExactlyOne(y[b, t, q] for q in range(K))
    for p in range(M):
        m.Add(sum(x[b, t, p] for t in range(B)) <= 1)   # distinct pairs
for t in range(B):
    for p in range(M):
        m.Add(sum(x[b, t, p] for b in range(n)) == K)
        for q in range(K):   # one bowler per seat
            z = [m.NewBoolVar("") for b in range(n)]
            for b in range(n):
                m.AddBoolAnd([x[b, t, p], y[b, t, q]]).OnlyEnforceIf(z[b])
                m.AddBoolOr([x[b, t, p].Not(), y[b, t, q].Not(), z[b]])
            m.Add(sum(z) == 1)
for a, b in combinations(range(n), 2):   # no repeat meeting
    s = []
    for t in range(B):
        for p in range(M):
            if t == 0 and not (a // K == p == b // K):
                continue
            w = m.NewBoolVar(""); m.AddImplication(w, x[a, t, p]); m.AddImplication(w, x[b, t, p])
            m.AddBoolOr([x[a, t, p].Not(), x[b, t, p].Not(), w]); s.append(w)
    m.Add(sum(s) <= 1)
v = {(b, p): sum(x[b, t, p] for t in range(B)) for b in range(n) for p in range(M)}
for p, q in combinations(range(M), 2):
    c = []
    for b in range(n):
        w = m.NewBoolVar(""); m.Add(v[b, p] + v[b, q] == 2).OnlyEnforceIf(w); m.Add(v[b, p] + v[b, q] <= 1).OnlyEnforceIf(w.Not()); c.append(w)
    m.Add(sum(c) >= CMIN); m.Add(sum(c) <= CMAX)
pos = {(b, t): sum(p * x[b, t, p] for p in range(M)) for b in range(n) for t in range(B)}
steps, per = [], []
for b in range(n):
    sb = []
    for t in range(1, B):
        d = m.NewIntVar(0, M - 1, ""); m.AddAbsEquality(d, pos[b, t] - pos[b, t - 1]); sb.append(d)
    steps += sb; per.append(sum(sb))
worst = m.NewIntVar(0, 2 * M, ""); longest = m.NewIntVar(0, M, "")
for e in per: m.Add(worst >= e)
for d in steps: m.Add(longest >= d)
m.Minimize(1000 * (worst + longest) + 10 * worst + sum(steps))
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = LIM; s.parameters.num_workers = 12
st = s.Solve(m)
print(s.StatusName(st), s.ObjectiveValue(), s.BestObjectiveBound())
draw = [[[next(b for b in range(n) if s.Value(x[b, t, p]) and s.Value(y[b, t, q])) for q in range(K)] for p in range(M)] for t in range(B)]
json.dump(draw, open(OUT, "w"))
