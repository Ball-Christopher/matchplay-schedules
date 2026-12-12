"""Re-resolve the groups of an existing season into weeks with at most G lane pairs in use (CP-SAT).
usage: reres.py in.json out.json G TIME WORKERS SEED [--maxwrap K per week]"""
import sys, json
from collections import Counter
from ortools.sat.python import cp_model
src, out, G, tl, nw, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
d = json.load(open(src)); v = d['players']; R = len(d['weeks'])
B = [sorted(g) for w in d['weeks'] for e in w if e for g in (e['wrapped'] if isinstance(e, dict) else [e])]
mw = int(sys.argv[sys.argv.index('--maxwrap') + 1]) if '--maxwrap' in sys.argv else 9
m = cp_model.CpModel(); x = [[m.NewBoolVar('') for _ in range(R)] for _ in B]
for r in x: m.AddExactlyOne(r)
at = {p: [i for i, b in enumerate(B) if p in b] for p in range(1, v + 1)}
for p in at:
    for w in range(R): m.AddExactlyOne(x[i][w] for i in at[p])
for j, i in enumerate(at[1]): m.Add(x[i][j] == 1)
for w in range(R):
    big = sum(x[i][w] for i, b in enumerate(B) if len(b) > 2); two = [x[i][w] for i, b in enumerate(B) if len(b) == 2]
    m.Add(big + sum(two) <= G + mw)
    if two: m.Add(2 * big + sum(two) <= 2 * G)
    else: m.Add(big <= G)
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = nw; s.parameters.random_seed = seed
st = s.Solve(m); print(src, 'G', G, s.StatusName(st), f'{s.WallTime():.0f}s', flush=True)
if st in (2, 4):
    W = [[b for i, b in enumerate(B) if s.Value(x[i][w])] for w in range(R)]
    print(Counter(tuple(sum(len(b) == k for b in w) for k in (2, 3, 4)) for w in W))
    json.dump({'players': v, 'weeks': W}, open(out, 'w')); print('wrote', out)
