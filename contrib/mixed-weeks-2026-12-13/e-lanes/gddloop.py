"""Random 4-GDDs of type 3^(v/3) with a cyclic automorphism, then weeks + lanes sharing a symmetry (symj-style).
usage: gddloop.py OUTSTEM v CYCLES G R SECONDS SEED TARGET TIME_EACH "q|weekcycles|lanecycles;..."   e.g. "3|3,3,1,1|3,3,1"
For each design: every automorphism class of order q found by nauty is tried with the given cycle types."""
import sys, json, random, time, subprocess, os
from itertools import combinations
from math import lcm
from collections import defaultdict, Counter
from ortools.sat.python import cp_model
stem, v, G, R, tot, seed, target, te, jobs = sys.argv[1], int(sys.argv[2]), int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8]), sys.argv[9], sys.argv[10]
cyc = []
for t in sys.argv[3].split(','): s, k = map(int, t.split('x')); cyc += [s] * k
st = []; orb = []
for i, s in enumerate(cyc): st.append(len(orb)); orb += [i] * s
g = lambda p, i: st[orb[p]] + (p - st[orb[p]] + i) % cyc[orb[p]]
m = lcm(*cyc); porb = {}; po = []
for pq in combinations(range(v), 2):
    if pq in porb: continue
    O = {tuple(sorted((g(pq[0], i), g(pq[1], i)))) for i in range(m)}
    for q in O: porb[q] = len(po)
    po.append(len(O))
BO = []
for k in (3, 4):
    seen = set()
    for B in combinations(range(v), k):
        if B in seen: continue
        O = {tuple(sorted(g(p, i) for p in B)) for i in range(m)}; seen |= O; c = Counter(porb[q] for b in O for q in combinations(b, 2))
        if all(c[x] == po[x] for x in c): BO.append((O, list(c), k))
print(stem, 'block orbits', len(BO), flush=True)
M = cp_model.CpModel(); x = [M.NewBoolVar('') for _ in BO]; cov = defaultdict(list)
for X, (O, c, k) in zip(x, BO):
    for a in c: cov[a].append(X)
for a in range(len(po)): M.AddExactlyOne(cov[a])
tri = [(X, O) for X, (O, c, k) in zip(x, BO) if k == 3]
for p in range(v): M.Add(sum(X for X, O in tri for b in O if p in b) == 1)
rng = random.Random(seed); t0 = time.time(); n = 0; seen = set(); H = os.path.dirname(os.path.abspath(__file__))
while time.time() - t0 < tot:
    M.ClearObjective(); M.Maximize(sum(rng.randint(0, 9) * X for X in x))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 25; s.parameters.num_workers = 2; s.parameters.random_seed = rng.randrange(10**6)
    class CB(cp_model.CpSolverSolutionCallback):
        c = 0
        def on_solution_callback(self):
            self.c += 1
            if self.c >= 1: self.StopSearch()
    if s.Solve(M, CB()) not in (2, 4): print('no design'); continue
    bl = [[p + 1 for p in b] for X, (O, c, k) in zip(x, BO) if s.Value(X) for b in O]; key = tuple(sorted(map(tuple, bl)))
    if key in seen: continue
    seen.add(key); n += 1; f = f'{stem}_d{seed}.json'; json.dump({'players': v, 'weeks': [bl]}, open(f, 'w'))
    if os.environ.get('LSA'):     # no symmetry on weeks and lanes: random resolutions + annealing (loop.py)
        json.dump({'players': v, 'weeks': [bl] + [[]] * (R - 1)}, open(f, 'w')); o = f'{stem}_l{seed}.json'
        r = subprocess.run([sys.executable, H + '/loop.py', os.environ['LSA'], f, o, str(G), te, str(n), os.environ.get('LSECS', '4'), '0.6'], capture_output=True, text=True)
        print(n, r.stdout.strip().split('\n')[-1], r.stderr[-200:], flush=True)
        if os.path.exists(o):
            k = json.load(open(o))['lane_bowlers_off']
            if k <= target: target = k - 1; os.replace(o, f'{stem}_off{k}_s{seed}.json'); print('*** off', k, flush=True)
            else: os.remove(o)
        continue
    r = subprocess.run([sys.executable, H + '/symj.py', f, f'{stem}_best{seed}.json', str(G), str(R), te, '2', '1', '--samples', '300', '--target', str(target), '--jobs', jobs], capture_output=True, text=True)
    for l in r.stdout.split('\n'):
        if 'OPTIMAL' in l or 'FEASIBLE' in l or 'UNKNOWN' in l or 'group order' in l: print(n, l, flush=True)
    if r.returncode: print(r.stderr[-300:], flush=True)
    b = f'{stem}_best{seed}.json'
    if os.path.exists(b):
        k = json.load(open(b))['lane_bowlers_off']; target = min(target, k - 1)
        os.replace(b, f'{stem}_off{k}_s{seed}.json'); print('*** off', k, flush=True)
        if k == 0: break
print(stem, 'designs', n)
