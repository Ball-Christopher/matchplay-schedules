"""Necessary subproblem: 43 edge-disjoint foursomes on 25 bowlers in 9 weeks.

An exact asymmetric-25 draw contains 43 fully scored foursomes. They are
edge-disjoint (each couple scored once), at most one per bowler per week, and
the weekly counts are 5,5,5,5,5,5,5,5,3 (diamond and star/paw in one week) or
5,5,5,5,5,5,5,4,4 (different weeks). Each bowler is in 7 of them, except the
diamond's two high corners and the star/paw centre, who are in 6 (or one in 5
and one in 6 if the centre is also a high corner). All eight known 294 draws
reuse two couples between full foursomes, so it is not known whether this
packing exists at all. If it doesn't, no exact draw exists.

Week 1 is fixed as five disjoint foursomes on 1-20 (a full week exists).
Run: uv run --with ortools python pack43.py [type I|II] [seconds]
"""
import sys
from itertools import combinations
from ortools.sat.python import cp_model

kind = sys.argv[1] if len(sys.argv) > 1 else "II"
limit = float(sys.argv[2]) if len(sys.argv) > 2 else 600
counts = [5] * 8 + [3] if kind == "I" else [5] * 7 + [4, 4]
V = range(25)
Q = list(combinations(V, 4))
m = cp_model.CpModel()
x = {(q, w): m.NewBoolVar("") for q in Q for w in range(9)}
fixed = [tuple(range(4 * i, 4 * i + 4)) for i in range(5)]
for q in Q:
    m.Add(x[q, 0] == (1 if q in fixed else 0))
for w in range(9):
    m.Add(sum(x[q, w] for q in Q) == counts[w])
    for v in V:
        m.Add(sum(x[q, w] for q in Q if v in q) <= 1)
by_edge = {e: [] for e in combinations(V, 2)}
for q in Q:
    for e in combinations(q, 2):
        by_edge[e].append(q)
for e, qs in by_edge.items():
    m.Add(sum(x[q, w] for q in qs for w in range(9)) <= 1)
deg = {}
for v in V:
    d = sum(x[q, w] for q in Q if v in q for w in range(9))
    m.Add(d >= 5); m.Add(d <= 7)
    deg[v] = d
# exactly three bowlers short by one, or one short by two and one by one
short = [m.NewIntVar(0, 2, "") for v in V]
for v in V:
    m.Add(short[v] == 7 - deg[v])
m.Add(sum(short) == 3)
s = cp_model.CpSolver()
s.parameters.max_time_in_seconds = limit
s.parameters.num_workers = 8
st = s.Solve(m)
print(kind, s.StatusName(st), round(s.WallTime(), 1))
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    weeks = [[q for q in Q if s.Value(x[q, w])] for w in range(9)]
    for w in weeks: print(w)
    import json; json.dump(weeks, open(f"pack43_{kind}.json", "w"))
