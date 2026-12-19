"""43 edge-disjoint foursomes plus the conditions the diamond and star/paw impose.

Necessary for an exact draw (both star and paw cases), with the three high
bowlers labelled u1 = 0, u2 and w:
- weekly full-foursome counts 5x7,4,4 (type II: diamond in week 8, star or paw
  in week 9) or 5x8,3 (type I: both in week 9);
- u1 and u2 are in 6 full foursomes, w in 6, everyone else in 7;
- u1 and u2 sit out the diamond week's foursomes and never share one (their
  couple scores in the diamond); two more bowlers x1, x2 sit out that week too,
  and the four couples u_i x_j are not in any full foursome;
- w sits out the star/paw week, with three bowlers y1..y3 who also sit out,
  and the couples w y_k are not in any full foursome (star and paw both score
  all three from the centre).
Week 1 is a full week in which all three high bowlers play in foursomes (one
exists: each high bowler has only three weeks outside foursomes, at least one
of them the diamond or star week). Case A: u1, u2, w in three different
foursomes of week 1; case B: w shares u1's foursome (u1, u2 never share one).
Case C (type IIb): the star/paw centre is also a diamond corner, w = u1. Then
u1 is in 5 full foursomes and sits out weeks 8 and 9, u2 is in 6 and sits out
week 8, and everyone else is in 7.
Run: uv run --with ortools python pack43_strong.py II|I A|B|C [seconds]
"""
import sys, json
from itertools import combinations
from ortools.sat.python import cp_model

kind, case = sys.argv[1], sys.argv[2]
limit = float(sys.argv[3]) if len(sys.argv) > 3 else 900
V = range(25)
u1, u2 = 0, 4
w_ = {"A": 8, "B": 1, "C": 0}[case]
D, S = (7, 8) if kind == "II" else (8, 8)       # week indices 0..8
counts = [5] * 7 + [4, 4] if kind == "II" else [5] * 8 + [3]
Q = list(combinations(V, 4))
m = cp_model.CpModel()
x = {(q, t): m.NewBoolVar("") for q in Q for t in range(9)}
fixed = [tuple(range(4 * i, 4 * i + 4)) for i in range(5)]
for q in Q:
    m.Add(x[q, 0] == int(q in fixed))
for t in range(9):
    m.Add(sum(x[q, t] for q in Q) == counts[t])
in_w = {}
for v in V:
    for t in range(9):
        s = sum(x[q, t] for q in Q if v in q)
        m.Add(s <= 1)
        in_w[v, t] = s
cov = {}
for e in combinations(V, 2):
    cov[e] = sum(x[q, t] for q in Q if e[0] in q and e[1] in q for t in range(9))
    m.Add(cov[e] <= 1)
for v in V:
    d = sum(in_w[v, t] for t in range(9))
    if case == "C":
        m.Add(d == (5 if v == u1 else 6 if v == u2 else 7))
    else:
        m.Add(d == (6 if v in (u1, u2, w_) else 7))
E = lambda a, b: (min(a, b), max(a, b))
m.Add(cov[E(u1, u2)] == 0)
m.Add(in_w[u1, D] == 0); m.Add(in_w[u2, D] == 0); m.Add(in_w[w_, S] == 0)
# diamond lows x1, x2 and star/paw partners y1..y3, chosen among the rest
xs = {v: m.NewBoolVar("") for v in V}
ys = {v: m.NewBoolVar("") for v in V}
m.Add(sum(xs.values()) == 2); m.Add(sum(ys.values()) == 3)
for v in V:
    if v in (u1, u2):
        m.Add(xs[v] == 0)
    if v == w_ or (case == "C" and v == u2 and kind == "I"):
        m.Add(ys[v] == 0)
    m.Add(in_w[v, D] == 0).OnlyEnforceIf(xs[v])
    m.Add(in_w[v, S] == 0).OnlyEnforceIf(ys[v])
    if v not in (u1, u2):
        m.Add(cov[E(u1, v)] == 0).OnlyEnforceIf(xs[v])
        m.Add(cov[E(u2, v)] == 0).OnlyEnforceIf(xs[v])
    if v != w_:
        m.Add(cov[E(w_, v)] == 0).OnlyEnforceIf(ys[v])
    if kind == "I":
        m.AddBoolOr([xs[v].Not(), ys[v].Not()])     # same week: different groups
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = limit; s.parameters.num_workers = 5
st = s.Solve(m)
print(kind, case, s.StatusName(st), round(s.WallTime(), 1), flush=True)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    weeks = [[q for q in Q if s.Value(x[q, t])] for t in range(9)]
    json.dump({"weeks": weeks, "u1": u1, "u2": u2, "w": w_,
               "x": [v for v in V if s.Value(xs[v])], "y": [v for v in V if s.Value(ys[v])]},
              open(f"strong_{kind}_{case}.json", "w"))
