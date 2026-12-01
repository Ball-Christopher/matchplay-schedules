"""Minimum bowlers off lane balance for fixed weekly groups (CP-SAT; groups may move between lanes within a week)."""
import json, sys
from ortools.sat.python import cp_model
d = json.load(open(sys.argv[1])); tl = float(sys.argv[2]) if len(sys.argv) > 2 else 600
W = [[g['group'] for g in wk] for wk in d['weeks']]; v = d['players']; R = len(W)
G = d.get('lane_pairs') or max(len(w) for w in W)
lo, hi = R // G, -(-R // G)
m = cp_model.CpModel()
y = {(w, g, L): m.NewBoolVar('') for w in range(R) for g in range(len(W[w])) for L in range(G)}
for w in range(R):
    for g in range(len(W[w])): m.AddExactlyOne(y[w, g, L] for L in range(G))
    for L in range(G): m.AddAtMostOne(y[w, g, L] for g in range(len(W[w])))
for g in range(len(W[0])): m.Add(y[0, g, g] == 1)        # lane names are arbitrary
off = []
for p in range(1, v + 1):
    b = m.NewBoolVar(''); off.append(b)
    for L in range(G):
        n = sum(y[w, g, L] for w in range(R) for g in range(len(W[w])) if p in W[w][g])
        m.Add(n >= lo).OnlyEnforceIf(b.Not()); m.Add(n <= hi).OnlyEnforceIf(b.Not())
m.Minimize(sum(off))
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 16
st = s.Solve(m)
print(sys.argv[1].split('/')[-1], s.StatusName(st), 'min off', s.ObjectiveValue(), 'bound', s.BestObjectiveBound(), f'{s.WallTime():.0f}s')
