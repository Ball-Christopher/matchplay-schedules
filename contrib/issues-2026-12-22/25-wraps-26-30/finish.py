"""Balance positions (tools/positions.py) and put the weeks in the order with fewest same-lane moves (exact path search over all orders).
usage: finish.py in.json out.json "method" """
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../../../tools')
from positions import assign
d = json.load(open(sys.argv[1])); n = d['lane_pairs']; W = d['weeks']; v = d['players']; gr = lambda e: [] if not e else e['wrapped'] if isinstance(e, dict) else [e]
lane = [{p: L for L, e in enumerate(w) for g in gr(e) for p in g} for w in W]; R = len(W); c = [[sum(a[p] == b[p] for p in a) for b in lane] for a in lane]
D = {(1 << i, i): (0, None) for i in range(R)}
for m in range(1, 1 << R):
    for i in range(R):
        if (m, i) in D:
            for j in range(R):
                if not m >> j & 1:
                    k = (m | 1 << j, j); x = D[m, i][0] + c[i][j]
                    if k not in D or x < D[k][0]: D[k] = (x, i)
F = (1 << R) - 1; i = min(range(R), key=lambda i: D[F, i][0]); best = D[F, i][0]; o = []; m = F
while i is not None: o.append(i); j = D[m, i][1]; m ^= 1 << i; i = j
W = [W[i] for i in o]
for k in (2, 3, 4):
    it = [g for w in W for e in w for g in gr(e) if len(g) == k]; r = assign([[g for e in w for g in gr(e) if len(g) == k] for w in W], k)
    for g, h in zip(it, [x for y in r for x in y]): assert sorted(g) == sorted(h); g[:] = h
cnt = {}
for w in W:
    for L, e in enumerate(w):
        for g in gr(e):
            for p in g: cnt[p, L] = cnt.get((p, L), 0) + 1
off = sum(any(not R // n <= cnt.get((p, L), 0) <= -(-R // n) for L in range(n)) for p in range(1, v + 1)); mix = [sum(len(g) == k for w in W for e in w for g in gr(e) if 1 in g) for k in (2, 3, 4)]
json.dump({'players': v, 'lane_pairs': n, 'mix_2_3_4': mix, 'lane_bowlers_off': off, 'wrapped_lanes': sum(isinstance(e, dict) for w in W for e in w), 'method': sys.argv[3], 'weeks': W}, open(sys.argv[2], 'w'), indent=1); print('same lane', best, 'off', off)
