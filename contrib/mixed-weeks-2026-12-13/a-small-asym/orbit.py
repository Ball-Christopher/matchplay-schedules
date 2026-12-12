"""Asymmetric season with an automorphism of prime order p acting on bowlers and weeks; CP-SAT picks groups and scoring.
usage: orbit.py v p fixed_bowlers a1-a2-a3 'rep week shapes' 'fixed week shapes' out.txt time [seed]
Each rep week stands for p weeks (its images). Fixed weeks map to themselves. Orbits are consecutive; fixed bowlers come last.
Writes the weekly groups (cover.txt format) for finish with search/asymlib."""
import sys
from itertools import combinations
from ortools.sat.python import cp_model
from asymlib import write, lanes
v, p, f = map(int, sys.argv[1:4]); mix = tuple(map(int, sys.argv[4].split('-'))); reps, fixd = sys.argv[5].split(), sys.argv[6].split()
out, tl = sys.argv[7], float(sys.argv[8]); seed = int(sys.argv[9]) if len(sys.argv) > 9 else 1
assert (v - f) % p == 0 and p * len(reps) + len(fixd) == sum(mix)
sig = [(i // p * p + (i + 1) % p) if i < v - f else i for i in range(v)]
def im(x, k):
    for _ in range(k): x = sig[x]
    return x
E = list(combinations(range(v), 2)); m = cp_model.CpModel(); wk = reps + fixd; Z, Y, X = [], [], []
for w, shape in enumerate(wk):
    x = [[m.NewBoolVar('') for _ in shape] for _ in range(v)]
    for i in range(v): m.AddExactlyOne(x[i])
    for g, s in enumerate(shape): m.Add(sum(x[i][g] for i in range(v)) == int(s))
    z = {}; y = {}
    for a, b in E:
        t = []
        for g in range(len(shape)):
            q = m.NewBoolVar(''); m.AddImplication(q, x[a][g]); m.AddImplication(q, x[b][g]); m.AddBoolOr(q, x[a][g].Not(), x[b][g].Not()); t.append(q)
        z[a, b] = m.NewBoolVar(''); m.Add(sum(t) == z[a, b]); y[a, b] = m.NewBoolVar(''); m.AddImplication(y[a, b], z[a, b])
    if w >= len(reps):
        for a, b in E:
            c = tuple(sorted((sig[a], sig[b]))); m.Add(z[a, b] == z[c]); m.Add(y[a, b] == y[c])
    # groups of equal size: ordered by first member
    for g in range(len(shape) - 1):
        if shape[g] == shape[g + 1]:
            for i in range(v): m.Add(sum(x[j][g + 1] for j in range(i + 1)) <= sum(x[j][g] for j in range(i + 1)) * 4)
    Z.append(z); Y.append(y); X.append(x)
    d = {}
    for i in range(v):
        dg = sum(y[min(i, j), max(i, j)] for j in range(v) if j != i); b = [m.NewBoolVar('') for _ in range(3)]
        m.AddExactlyOne(b); m.Add(dg == b[0] + 2 * b[1] + 3 * b[2]); d[i] = b
    X[-1] = (x, d)
done = set()
for e in E:
    orb = [tuple(sorted((im(e[0], k), im(e[1], k)))) for k in range(p)]
    if orb[0] != min(orb): continue
    m.AddExactlyOne([Y[w][c] for w in range(len(reps)) for c in orb] + [Y[w][e] for w in range(len(reps), len(wk))])
    # orb has repeats only for couples of fixed bowlers; they would score p times, so they need a fixed week
for i in range(v):
    for k in range(3):
        m.Add(sum(X[w][1][im(i, t)][k] for w in range(len(reps)) for t in range(p)) + sum(X[w][1][i][k] for w in range(len(reps), len(wk))) == mix[k])
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 8; s.parameters.random_seed = seed
st = s.Solve(m); print(sys.argv[1:7], s.StatusName(st), f'{s.WallTime():.0f}s', flush=True)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    W = []
    for w, shape in enumerate(wk):
        G = [[i for i in range(v) if s.Value(X[w][0][i][g])] for g in range(len(shape))]
        for k in range(p if w < len(reps) else 1): W.append([[im(i, k) + 1 for i in g] for g in G])
    open(out, 'w').write('\n'.join('|'.join(' '.join(map(str, g)) for g in k) for k in W) + '\n'); print(open(out).read())
