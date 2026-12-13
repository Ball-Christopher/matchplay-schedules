"""12 bowlers, patterns 4+4+3 (weeks 0-3, 4-7, 8-10): least total excess over ALL designs.

Fact used (proof in README): a 4-week pattern with zero excess is, up to renaming,
the 4x4 array of three mutually orthogonal Latin squares of order 4, and two such
patterns cannot both be in one round.  So either
  case A: weeks 0-3 are that array (fixed here without loss of generality), or
  case B: neither 4-week pattern has zero excess (each then has excess >= 4).
usage: v12_min.py A|B seconds workers [maxexcess] [out.json]"""
import sys, os, json
from itertools import combinations
from ortools.sat.python import cp_model
case, tl, workers = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
maxex = int(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[4] != '-' else None
v, L, W = 12, 4, 11
B = [[0, 1, 2, 3], [4, 5, 6, 7], [8, 9, 10]]
T = list(combinations(range(v), 3))
def mul(a, b):
    if a == 0 or b == 0: return 0
    return [1, 2, 3][([0, 0, 1, 2][a] + [0, 0, 1, 2][b]) % 3]
ARR = [[tuple(sorted(4 * (k - 1) + (mul(k, i) ^ j) for k in (1, 2, 3))) for j in range(4)] for i in range(4)]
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
ex = [[], [], []]
for x in range(v):                                   # season balance: each lane pair 2 or 3 times
    idx = [i for i, t in enumerate(T) if x in t]
    for l in range(L):
        s_ = sum(y[w][l][i] for w in range(W) for i in idx); m.Add(s_ >= 2); m.Add(s_ <= 3)
for bi, b in enumerate(B):
    for x in range(v):
        idx = [i for i, t in enumerate(T) if x in t]
        for l in range(L):
            s = sum(y[w][l][i] for w in b for i in idx)
            e = m.NewIntVar(0, 3, ''); m.AddMaxEquality(e, [s - 1, 0]); ex[bi].append(e)
            if len(b) == 4: f = m.NewIntVar(0, 1, ''); m.AddMaxEquality(f, [1 - s, 0]); ex[bi].append(f)
if case == 'A':
    for w in range(4):
        for l in range(4): m.Add(y[w][l][T.index(ARR[w][l])] == 1)
else:
    if os.environ.get('HINT'):                       # start from a known schedule (blocks 4+3+4 as in the files here)
        hw = json.load(open(os.environ['HINT']))['weeks']; hw = hw[0:4] + hw[7:11] + hw[4:7]
        for w in range(W):
            for l in range(L):
                ti = T.index(tuple(sorted(x - 1 for x in hw[w][3 * l:3 * l + 3])))
                for i in range(len(T)): m.AddHint(y[w][l][i], int(i == ti))
    else:
        for l in range(L): m.Add(y[0][l][T.index((3 * l, 3 * l + 1, 3 * l + 2))] == 1)
    m.Add(sum(ex[0]) >= 4); m.Add(sum(ex[1]) >= 4)
tot = sum(ex[0]) + sum(ex[1]) + sum(ex[2])
if maxex is not None: m.Add(tot <= maxex)
m.Minimize(tot)
s = cp_model.CpSolver(); s.parameters.num_workers = workers; s.parameters.max_time_in_seconds = tl
s.parameters.log_search_progress = bool(os.environ.get('LOG'))
r = s.Solve(m)
print('case', case, 'maxex', maxex, s.StatusName(r), end=' ')
if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    print('excess', int(s.ObjectiveValue()), 'bound', s.BestObjectiveBound(), 'per block', [sum(s.Value(e) for e in b) for b in ex], 'time %.1f' % s.WallTime(), flush=True)
    if len(sys.argv) > 5:
        weeks = [[[x + 1 for x in T[next(i for i in range(len(T)) if s.Value(y[w][l][i]))]] for l in range(L)] for w in range(W)]
        order = B[0] + B[2] + B[1]
        json.dump({"players": 12, "group": 3, "lambda": 2, "blocks": [4, 3, 4],
                   "weeks": [[x for t in weeks[w] for x in t] for w in order], "method": "raw CP-SAT (v12_min.py case %s)" % case}, open(sys.argv[5], 'w'))
else: print('time %.1f' % s.WallTime(), flush=True)
