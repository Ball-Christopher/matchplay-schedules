"""Stage 2 and 3 for an annealed physical season.

1. Choose which shared night scores each couple so every bowler gets the mix
   (a1 nights with one opponent, a2 with two, a3 with three).
2. Put each week's groups on lane pairs so every bowler visits each pair
   floor or ceil(R/G) times (minimising bowlers off when exact is impossible).
3. Order each group (de Werra) so positions are even within each group size.

usage: finish.py cover.txt a1 a2 a3 out.json [--time S]
"""
import json, sys
from collections import defaultdict
from itertools import combinations
from ortools.sat.python import cp_model
sys.path.insert(0, __file__.rsplit('/', 3)[0] + '/tools')
from positions import assign

path, mix, out = sys.argv[1], list(map(int, sys.argv[2:5])), sys.argv[5]
tl = float(sys.argv[sys.argv.index('--time') + 1]) if '--time' in sys.argv else 300
weeks = [[list(map(int, g.split())) for g in line.strip().split('|')] for line in open(path) if line.strip()]
R = len(weeks); v = sum(len(g) for g in weeks[0]); G = len(weeks[0])
assert mix[0] + 2 * mix[1] + 3 * mix[2] == v - 1 and sum(mix) == R

# --- 1. scoring
m = cp_model.CpModel()
occ = defaultdict(list); s = {}
for w, wk in enumerate(weeks):
    for gi, g in enumerate(wk):
        for p, q in combinations(sorted(g), 2):
            s[w, p, q] = m.NewBoolVar(''); occ[p, q].append(s[w, p, q])
assert len(occ) == v * (v - 1) // 2, 'not a covering'
for vs in occ.values():
    m.AddExactlyOne(vs)
for p in range(1, v + 1):
    cnt = [[], [], []]
    for w, wk in enumerate(weeks):
        g = next(g for g in wk if p in g)
        deg = sum(s[w, min(p, q), max(p, q)] for q in g if q != p)
        b = [m.NewBoolVar('') for _ in range(3)]
        m.AddExactlyOne(b); m.Add(deg == b[0] + 2 * b[1] + 3 * b[2])
        for k in range(3): cnt[k].append(b[k])
    for k in range(3): m.Add(sum(cnt[k]) == mix[k])
sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = 8
st = sv.Solve(m)
print('scoring:', sv.StatusName(st))
if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): sys.exit(1)
scored = {(w, p, q) for (w, p, q), x in s.items() if sv.Value(x)}

# --- 2. lanes
lo, hi = R // G, -(-R // G)
m = cp_model.CpModel()
y = {(w, g, L): m.NewBoolVar('') for w in range(R) for g in range(G) for L in range(G)}
for w in range(R):
    for g in range(G): m.AddExactlyOne(y[w, g, L] for L in range(G))
    for L in range(G): m.AddExactlyOne(y[w, g, L] for g in range(G))
    if w == 0:
        for g in range(G): m.Add(y[0, g, g] == 1)
off = []
for p in range(1, v + 1):
    bad = m.NewBoolVar(''); off.append(bad)
    for L in range(G):
        n = sum(y[w, g, L] for w in range(R) for g in range(G) if p in weeks[w][g])
        m.Add(n >= lo).OnlyEnforceIf(bad.Not()); m.Add(n <= hi).OnlyEnforceIf(bad.Not())
m.Minimize(sum(off))
sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = 8
st = sv.Solve(m)
nbad = int(sv.ObjectiveValue()); print('lanes:', sv.StatusName(st), 'bowlers off', nbad)
laned = [[None] * G for _ in range(R)]
for (w, g, L), x in y.items():
    if sv.Value(x): laned[w][L] = weeks[w][g]

# --- 3. positions within each group size
for k in sorted({len(g) for wk in laned for g in wk}):
    idx = [[(w, L) for L in range(G) if len(laned[w][L]) == k] for w in range(R)]
    ordered = assign([[laned[w][L] for (w, L) in row] for row in idx], k)
    for row, orow in zip(idx, ordered):
        for (w, L), g in zip(row, orow): laned[w][L] = g

res = {'players': v, 'weeks_count': R, 'lane_pairs': G, 'mix_1_2_3': mix, 'lane_bowlers_off': nbad,
       'weeks': [[{'lane': L + 1, 'group': g,
                   'scored': sorted([p, q] for (ww, p, q) in scored if ww == w and p in g and q in g)}
                  for L, g in enumerate(wk)] for w, wk in enumerate(laned)]}
json.dump(res, open(out, 'w'), indent=1)
print('wrote', out)
