"""Many random resolutions of fixed groups into weeks, each annealed for lanes; keeps the best.
usage: loop.py LSA in.json out.json G SECONDS_TOTAL SEED0 LSA_SECONDS [W]   (in.json only supplies the groups)"""
import json, sys, time, random
from collections import Counter
sys.argv = sys.argv + ['1.5'] if len(sys.argv) == 8 else sys.argv
LB, src, out, G, tot, s0, ls, W = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), sys.argv[7], sys.argv[8]
sys.argv = ['lsa.py', LB, src, out, str(G), '1', ls, '1000000', W]
from lsa import run, positions
from lanes_util import flat
from ortools.sat.python import cp_model
d = json.load(open(src)); v = d['players']; R = len(d['weeks']); B = [sorted(g) for w in d['weeks'] for g in flat(w)]
t0 = time.time(); best = 99; n = 0; hist = Counter(); rng = random.Random(s0)
while time.time() - t0 < tot and best:
    n += 1; rng.shuffle(B); m = cp_model.CpModel(); x = [[m.NewBoolVar('') for _ in range(R)] for _ in B]
    for r in x: m.AddExactlyOne(r)
    for p in range(1, v + 1):
        at = [i for i, b in enumerate(B) if p in b]
        for w in range(R): m.AddExactlyOne(x[i][w] for i in at)
        if p == 1:
            for j, i in enumerate(at): m.Add(x[i][j] == 1)
    for w in range(R):
        big = sum(x[i][w] for i, b in enumerate(B) if len(b) > 2); two = [x[i][w] for i, b in enumerate(B) if len(b) == 2]
        m.Add(2 * big + sum(two) <= 2 * G) if two else m.Add(big <= G)
    m.Maximize(sum(rng.randint(0, 3) * x[i][w] for i in range(len(B)) for w in range(R)))   # random direction, stopped early
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 5; s.parameters.num_workers = 2; s.parameters.random_seed = rng.randrange(10**6)
    st = s.Solve(m)
    if st not in (2, 4): continue
    weeks = [[b for i, b in enumerate(B) if s.Value(x[i][w])] for w in range(R)]
    k, W2 = run({'players': v, 'weeks': weeks}, G, rng.randrange(10**9), ls, 1000000, W); hist[k] += 1
    if k < best:
        best = k; json.dump({'players': v, 'lane_pairs': G, 'weeks': positions(W2), 'lane_bowlers_off': k}, open(out, 'w')); print(src, G, 'off', k, f'n={n} {time.time()-t0:.0f}s', flush=True)
print(src, G, 'done', best, dict(hist), flush=True)
