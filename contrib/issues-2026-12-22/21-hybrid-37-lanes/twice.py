"""usage: twice.py round.json out.json seconds
The round played twice: round 2 renames bowlers and lane pairs so that every bowler is on every lane pair 2 or 3 times over 28 weeks,
nobody stays on a lane pair across the join, no group repeats, and as few couples as possible meet in both the last week of round 1 and the first of round 2."""
import sys, json, time, random
import numpy as np
from itertools import combinations
from scipy.optimize import linear_sum_assignment
d = json.load(open(sys.argv[1])); W = d['weeks']; n = d['lane_pairs']; v = d['players']; T = time.time() + float(sys.argv[3]); rng = random.Random(1)
c = np.zeros((v, n), int)
for w in W:
    for l, g in enumerate(w):
        for p in g or []: c[p - 1, l] += 1
last = {p: l for l, g in enumerate(W[-1]) if g for p in g}; first = {p: l for l, g in enumerate(W[0]) if g for p in g}
old = {frozenset(g) for w in W for g in w if g}; end = {frozenset(e) for g in W[-1] if g for e in combinations(g, 2)}; best = None; tries = 0
while time.time() < T and (best is None or best[0] > (0, 0)):
    tries += 1; t = list(range(n)); rng.shuffle(t)           # lane l of the round becomes lane t[l] in round 2
    u = np.zeros((v, n), int)
    for l in range(n): u[:, t[l]] = c[:, l]
    tot = u[:, None, :] + c[None, :, :]; M = 1000 * ((tot < 2) | (tot > 3)).sum(2) + np.array([[500 * (t[first[p + 1]] == last[q + 1]) + rng.random() for q in range(v)] for p in range(v)])
    a, b = linear_sum_assignment(M)
    if M[a, b].sum() >= 100: continue
    s = {p + 1: int(q) + 1 for p, q in zip(a, b)}; X = []
    for w in W:
        r = [None] * n
        for l, g in enumerate(w):
            if g: r[t[l]] = [s[p] for p in g]
        X.append(r)
    rep = sum(frozenset(g) in old for w in X for g in w if g); again = sum(frozenset(e) in end for g in X[0] if g for e in combinations(g, 2))
    if best is None or (rep, again) < best[0]: best = ((rep, again), X)
print(tries, 'renamings; repeated groups, couples meeting twice running at the join:', best and best[0])
json.dump({'players': v, 'lane_pairs': n, 'lambda': 2, 'blocks': [14, 14], 'method': f'The one-meeting round {sys.argv[1]} twice; round 2 has its bowlers and lane pairs renamed (contrib/issues-2026-12-22/21-hybrid-37-lanes/twice.py), then lane pairs renamed over the season for less walking (rename.py).', 'weeks': W + best[1]}, open(sys.argv[2], 'w'), indent=1)
