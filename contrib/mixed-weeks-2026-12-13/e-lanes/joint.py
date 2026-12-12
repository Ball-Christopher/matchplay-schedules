"""Re-resolve the groups of an existing season into weeks AND lane pairs together (CP-SAT).
usage: joint.py in.json out.json G TIME WORKERS SEED [--exact] [--atmost K]
Minimises bowlers off lane balance (or forces exact / at most K off); hints from in.json's own weeks if it has G lanes."""
import sys, json
from collections import Counter
from ortools.sat.python import cp_model
src, out, G, tl, nw, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
exact = '--exact' in sys.argv; K = int(sys.argv[sys.argv.index('--atmost') + 1]) if '--atmost' in sys.argv else None
d = json.load(open(src)); v = d['players']; R = len(d['weeks']); lo, hi = R // G, -(-R // G)
B = []; where = {}
for wi, w in enumerate(d['weeks']):
    for li, e in enumerate(w):
        for g in ([] if not e else e['wrapped'] if isinstance(e, dict) else [e]): where[len(B)] = (wi, li); B.append(list(g))
m = cp_model.CpModel(); n = len(B)
x = [[m.NewBoolVar('') for _ in range(R)] for _ in B]; l = [[m.NewBoolVar('') for _ in range(G)] for _ in B]
z = {(i, w, L): m.NewBoolVar('') for i in range(n) for w in range(R) for L in range(G)}
for i in range(n):
    m.AddExactlyOne(z[i, w, L] for w in range(R) for L in range(G))
    for w in range(R): m.Add(sum(z[i, w, L] for L in range(G)) == x[i][w])
    for L in range(G): m.Add(sum(z[i, w, L] for w in range(R)) == l[i][L])
at = {p: [i for i, b in enumerate(B) if p in b] for p in range(1, v + 1)}
for p in at:
    for w in range(R): m.AddExactlyOne(x[i][w] for i in at[p])
    for j, i in enumerate(at[p] if p == 1 else []): m.Add(x[i][j] == 1)
two = [i for i, b in enumerate(B) if len(b) == 2]
for w in range(R):
    for L in range(G):
        if two: m.Add(sum((1 if len(B[i]) == 2 else 2) * z[i, w, L] for i in range(n)) <= 2)
        else: m.AddAtMostOne(z[i, w, L] for i in range(n))
off = []
for p in at:
    b = m.NewBoolVar(''); off.append(b)
    for L in range(G):
        s = sum(l[i][L] for i in at[p]); m.Add(s >= lo).OnlyEnforceIf(b.Not()); m.Add(s <= hi).OnlyEnforceIf(b.Not())
if exact: m.Add(sum(off) == 0)
elif K is not None: m.Add(sum(off) <= K)
else:
    m.Minimize(sum(off))
if d.get('lane_pairs') == G or '--hint' in sys.argv:
    # permute weeks so bowler 1's groups keep their pinned order
    order = {where[i][0]: j for j, i in enumerate(at[1])}
    for (i, w, L), b in z.items(): m.AddHint(b, int((order[where[i][0]], where[i][1]) == (w, L)))
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = nw; s.parameters.random_seed = seed
class CB(cp_model.CpSolverSolutionCallback):
    def on_solution_callback(self): print('  off', sum(self.Value(b) for b in off), f'{self.WallTime():.0f}s', flush=True)
st = s.Solve(m, CB()); print(src, 'G', G, s.StatusName(st), f'{s.WallTime():.0f}s', 'bound', s.BestObjectiveBound(), flush=True)
if st in (2, 4):
    W = [[None] * G for _ in range(R)]
    for (i, w, L), b in z.items():
        if s.Value(b): W[w][L] = B[i] if W[w][L] is None else {'wrapped': [W[w][L], B[i]]}
    k = sum(s.Value(b) for b in off); json.dump({'players': v, 'lane_pairs': G, 'weeks': W, 'lane_bowlers_off': k}, open(out, 'w')); print('wrote', out, 'off', k)
