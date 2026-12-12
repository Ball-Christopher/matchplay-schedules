"""Score a season of all-foursome weeks with lanes as an asymmetric draw (every couple once, same mix).
usage: asym.py in.json out.json a1 a2 a3 TIME METHOD [--drop P]   (--drop removes bowler P and renumbers)"""
import json, sys
from collections import defaultdict
from itertools import combinations
from ortools.sat.python import cp_model
from lanes_util import positions
src, out, mix, tl, method = sys.argv[1], sys.argv[2], list(map(int, sys.argv[3:6])), float(sys.argv[6]), sys.argv[7]
d = json.load(open(src)); v = d['players']; W = [[list(e) if e else None for e in w] for w in d['weeks']]; G = d['lane_pairs']; R = len(W)
if '--drop' in sys.argv:
    P = int(sys.argv[sys.argv.index('--drop') + 1]); v -= 1
    W = [[[q - (q > P) for q in e if q != P] if e else None for e in w] for w in W]
assert mix[0] + 2 * mix[1] + 3 * mix[2] == v - 1 and sum(mix) == R
m = cp_model.CpModel(); s = {}; occ = defaultdict(list)
for w, wk in enumerate(W):
    for e in wk:
        for q in combinations(sorted(e or []), 2): s[w, q] = m.NewBoolVar(''); occ[q].append(s[w, q])
assert len(occ) == v * (v - 1) // 2
for x in occ.values(): m.AddExactlyOne(x)
for p in range(1, v + 1):
    c = []
    for w, wk in enumerate(W):
        e = next(e for e in wk if e and p in e); b = [m.NewBoolVar('') for _ in range(3)]; c.append(b); m.AddExactlyOne(b)
        m.Add(sum(s[w, tuple(sorted((p, q)))] for q in e if q != p) == b[0] + 2 * b[1] + 3 * b[2])
    for k in range(3): m.Add(sum(b[k] for b in c) == mix[k])
S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 4; st = S.Solve(m); print('scoring', mix, S.StatusName(st))
if st not in (2, 4): sys.exit(1)
W = positions(W); lo, hi = R // G, -(-R // G)
off = sum(any(not lo <= sum(bool(w[L]) and p in w[L] for w in W) <= hi for L in range(G)) for p in range(1, v + 1))
json.dump({'players': v, 'weeks_count': R, 'lane_pairs': G, 'mix_1_2_3': mix, 'lane_bowlers_off': off, 'method': method,
 'weeks': [[{'lane': L + 1, 'group': e, 'scored': [list(q) for q in combinations(sorted(e), 2) if S.Value(s[w, q])]} for L, e in enumerate(wk) if e] for w, wk in enumerate(W)]}, open(out, 'w'), indent=1); print('wrote', out, 'off', off)
