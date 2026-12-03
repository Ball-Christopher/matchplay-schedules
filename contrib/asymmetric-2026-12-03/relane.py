"""Re-lane a draw with exact lane balance (every bowler visits each lane pair
floor or ceil(R/G) times), keeping weekly groups and scored couples, then
re-order positions with tools/positions.py.

usage: relane.py in.json out.json [time_limit_s]   (needs OR-tools)
"""
import json, os, sys
from ortools.sat.python import cp_model
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from positions import assign

d = json.load(open(sys.argv[1])); tl = float(sys.argv[3]) if len(sys.argv) > 3 else 3600
W = [[g['group'] for g in wk] for wk in d['weeks']]
S = [[g['scored'] for g in wk] for wk in d['weeks']]
v = d['players']; R = len(W); G = d['lane_pairs']; lo, hi = R // G, -(-R // G)
m = cp_model.CpModel()
y = {(w, g, L): m.NewBoolVar('') for w in range(R) for g in range(len(W[w])) for L in range(G)}
for w in range(R):
    for g in range(len(W[w])): m.AddExactlyOne(y[w, g, L] for L in range(G))
    for L in range(G): m.AddAtMostOne(y[w, g, L] for g in range(len(W[w])))
for g in range(len(W[0])): m.Add(y[0, g, g] == 1)
for p in range(1, v + 1):
    for L in range(G):
        n = sum(y[w, g, L] for w in range(R) for g in range(len(W[w])) if p in W[w][g])
        m.Add(n >= lo); m.Add(n <= hi)
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 16
st = s.Solve(m); print('exact lanes:', s.StatusName(st), f'{s.WallTime():.0f}s')
if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): sys.exit(1)
laned = [[None] * G for _ in range(R)]; sc = [[[] for _ in range(G)] for _ in range(R)]
for (w, g, L), x in y.items():
    if s.Value(x): laned[w][L] = W[w][g]; sc[w][L] = S[w][g]
for k in sorted({len(g) for wk in laned for g in wk if g}):
    idx = [[(w, L) for L in range(G) if laned[w][L] and len(laned[w][L]) == k] for w in range(R)]
    ordered = assign([[laned[w][L] for (w, L) in row] for row in idx], k)
    for row, orow in zip(idx, ordered):
        for (w, L), g in zip(row, orow): laned[w][L] = g
d['lane_bowlers_off'] = 0
d['weeks'] = [[{'lane': L + 1, 'group': laned[w][L], 'scored': sc[w][L]} for L in range(G) if laned[w][L]]
              for w in range(R)]
json.dump(d, open(sys.argv[2], 'w'), indent=1); print('wrote', sys.argv[2])
