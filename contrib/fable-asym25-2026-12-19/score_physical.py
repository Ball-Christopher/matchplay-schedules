"""Best scoring of a fixed physical draw.

Input: JSON list of 9 weeks, each a list of groups (lists of players 1..25).
Chooses which couples score in every group (any graph with no isolated player)
to maximise distinct couples under the 1/1/7 mix.  Writes llm-tests format.

uv run --with ortools python score_physical.py physical.json out.json
"""
import itertools, sys, json
from ortools.sat.python import cp_model
E = lambda a, b: (min(a, b), max(a, b))
def graphs(g):
    es = [E(a, b) for a, b in itertools.combinations(g, 2)]
    for k in range(1, len(es) + 1):
        for sub in itertools.combinations(es, k):
            if {p for e in sub for p in e} == set(g): yield sub
wk = json.load(open(sys.argv[1]))
M = cp_model.CpModel(); cover = {}; deg = {(p, d): [] for p in range(1, 26) for d in (1, 2)}; info = []
for w, week in enumerate(wk):
    assert sorted(p for g in week for p in g) == list(range(1, 26)), w
    assert sorted(len(g) for g in week) == [2, 3, 4, 4, 4, 4, 4], w
    for g in week:
        opts = []
        for sub in graphs(g):
            v = M.NewBoolVar(""); opts.append(v); info.append((v, w, g, sub))
            d = dict.fromkeys(g, 0)
            for a, b in sub: d[a] += 1; d[b] += 1; cover.setdefault((a, b), []).append(v)
            for p, k in d.items():
                if k < 3: deg[p, k].append(v)
        M.AddExactlyOne(opts)
for k, vs in deg.items(): M.Add(sum(vs) == 1)
ys = []
for e, vs in cover.items():
    y = M.NewBoolVar(""); M.AddBoolOr(vs).OnlyEnforceIf(y); ys.append(y)
M.Maximize(sum(ys))
S = cp_model.CpSolver(); S.parameters.num_workers = 8; S.parameters.max_time_in_seconds = 300
st = S.Solve(M)
print(S.StatusName(st), "physical couples", len(cover), "scored distinct", int(S.ObjectiveValue()) if st in (2, 4) else None)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    out = [[] for _ in wk]
    for v, w, g, sub in info:
        if S.Value(v): out[w].append({"group": list(g), "scored": [list(e) for e in sub]})
    json.dump(out, open(sys.argv[2], "w"))
