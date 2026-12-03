"""35 bowlers in 12 weeks: the 36-in-12 draw (a36_12_0111.json) without bowler 36.
Lanes are unchanged, so every survivor keeps exact lane balance. CP-SAT rescoring
gives mix 0/2/10; positions are re-balanced with tools/positions.py.
usage: make35.py out.json   (needs OR-tools)"""
import json, os, sys
from collections import defaultdict
from itertools import combinations
from ortools.sat.python import cp_model
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from positions import assign
d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'a36_12_0111.json')))
DROP, v, mix = 36, 35, (0, 2, 10)
laned = [[[x for x in g['group'] if x != DROP] for g in sorted(wk, key=lambda g: g['lane'])] for wk in d['weeks']]
R, G = len(laned), len(laned[0])
m = cp_model.CpModel(); occ = defaultdict(list); s = {}
for w, wk in enumerate(laned):
    for g in wk:
        for p, q in combinations(sorted(g), 2):
            s[w, p, q] = m.NewBoolVar(''); occ[p, q].append(s[w, p, q])
assert len(occ) == v * (v - 1) // 2
for vs in occ.values(): m.AddExactlyOne(vs)
for p in range(1, v + 1):
    cnt = [[], [], []]
    for w, wk in enumerate(laned):
        g = next(g for g in wk if p in g)
        deg = sum(s[w, min(p, q), max(p, q)] for q in g if q != p)
        b = [m.NewBoolVar('') for _ in range(3)]; m.AddExactlyOne(b); m.Add(deg == b[0] + 2 * b[1] + 3 * b[2])
        for i in range(3): cnt[i].append(b[i])
    for i in range(3): m.Add(sum(cnt[i]) == mix[i])
sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = 300; sv.parameters.num_workers = 8
st = sv.Solve(m); print('scoring:', sv.StatusName(st)); assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE)
scored = {k for k, x in s.items() if sv.Value(x)}
for k in sorted({len(g) for wk in laned for g in wk}):
    idx = [[(w, L) for L in range(G) if len(laned[w][L]) == k] for w in range(R)]
    ordered = assign([[laned[w][L] for (w, L) in row] for row in idx], k)
    for row, orow in zip(idx, ordered):
        for (w, L), g in zip(row, orow): laned[w][L] = g
out = {'players': v, 'weeks_count': R, 'lane_pairs': G, 'mix_1_2_3': list(mix), 'lane_bowlers_off': 0,
       'weeks': [[{'lane': L + 1, 'group': g, 'scored': sorted([p, q] for (ww, p, q) in scored if ww == w and p in g and q in g)}
                  for L, g in enumerate(wk)] for w, wk in enumerate(laned)],
       'method': 'The 36-in-12 Lamken-Mills-Rees draw without bowler 36; same groups and lanes (so lanes stay exact); scoring nights re-chosen by CP-SAT for mix 0/2/10 (Claude).'}
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('wrote', sys.argv[1])
