"""12 bowlers: search the whole design and its lanes at once (CP-SAT).
Weeks 0-3 and 4-7 are the two 4-week patterns, weeks 8-10 the 3-week pattern.
usage: v12_sat.py mode seconds workers [out.json]
  mode 'zero'   : demand zero excess in every pattern (feasibility)
  mode 'min'    : minimise total excess
  mode 'none'   : groups only, no lane conditions (env SEED varies the design found)
  mode 'zero4'  : zero excess in ONE 4-week pattern only + design constraints (feasibility)
  options via env: NOREP=0 allows repeated trios; MAXEX=n adds 'excess <= n' in mode min"""
import sys, os, json
from itertools import combinations
from ortools.sat.python import cp_model
mode, tl, workers = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
v, L = 12, 4
B = [[0, 1, 2, 3], [4, 5, 6, 7], [8, 9, 10]]
T = list(combinations(range(v), 3)); W = 11
m = cp_model.CpModel()
y = [[[m.NewBoolVar('') for t in T] for l in range(L)] for w in range(W)]
for w in range(W):
    for l in range(L): m.AddExactlyOne(y[w][l])
    for x in range(v): m.AddExactlyOne(y[w][l][i] for l in range(L) for i, t in enumerate(T) if x in t)
for p in combinations(range(v), 2):
    idx = [i for i, t in enumerate(T) if p[0] in t and p[1] in t]
    m.Add(sum(y[w][l][i] for w in range(W) for l in range(L) for i in idx) == 2)
    for b in B: m.AddAtMostOne(y[w][l][i] for w in b for l in range(L) for i in idx)
if os.environ.get('NOREP', '1') == '1':
    for i in range(len(T)): m.AddAtMostOne(y[w][l][i] for w in range(W) for l in range(L))
ex = []
for bi, b in enumerate(B):
    for x in range(v):
        idx = [i for i, t in enumerate(T) if x in t]
        for l in range(L):
            s = sum(y[w][l][i] for w in b for i in idx)
            if mode == 'zero' or (mode == 'zero4' and bi == 0):
                if len(b) == 4: m.Add(s == 1)
                else: m.Add(s <= 1)
            elif mode == 'min':
                e = m.NewIntVar(0, 4, ''); m.Add(e >= s - 1); ex.append(e)
                if len(b) == 4: f = m.NewIntVar(0, 1, ''); m.Add(f >= 1 - s); ex.append(f)
# symmetry: first week fixed
for l in range(L): m.Add(y[0][l][T.index((3 * l, 3 * l + 1, 3 * l + 2))] == 1)
if ex:
    m.Minimize(sum(ex))
    if os.environ.get('MAXEX'): m.Add(sum(ex) <= int(os.environ['MAXEX']))
s = cp_model.CpSolver(); s.parameters.num_workers = workers; s.parameters.max_time_in_seconds = tl
s.parameters.random_seed = int(os.environ.get('SEED', '1')); s.parameters.randomize_search = True
s.parameters.log_search_progress = bool(os.environ.get('LOG'))
r = s.Solve(m)
print(mode, s.StatusName(r), 'objective', s.ObjectiveValue() if ex else '-', 'bound', s.BestObjectiveBound() if ex else '-', 'time %.1f' % s.WallTime(), flush=True)
if r in (cp_model.OPTIMAL, cp_model.FEASIBLE) and len(sys.argv) > 4:
    weeks = [[[x + 1 for x in T[next(i for i in range(len(T)) if s.Value(y[w][l][i]))]] for l in range(L)] for w in range(W)]
    order = B[0] + B[2] + B[1]
    json.dump({"players": 12, "group": 3, "lambda": 2, "blocks": [4, 3, 4],
               "weeks": [[x for t in weeks[w] for x in t] for w in order], "method": "raw CP-SAT (v12_sat.py %s)" % mode}, open(sys.argv[4], 'w'))
