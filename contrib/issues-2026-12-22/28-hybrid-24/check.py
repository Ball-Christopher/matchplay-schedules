"""Separate check of 24-bowler nine-week files; shares no code with the searches or hybrid/verify.py. usage: check.py file..."""
import json, sys
for f in sys.argv[1:]:
    d = json.load(open(f)); n = d['lane_pairs']; W = d['weeks']; P = range(1, 25); met = [[0] * 25 for _ in range(25)]; size = {p: [0] * 5 for p in P}; lane = {p: [] for p in P}; seat = {}; err = []; shared = 0
    for t, w in enumerate(W):
        if len(w) != n: err.append(f'week {t+1} entries')
        here = []
        for L, e in enumerate(w):
            gs = [] if e is None else e['wrapped'] if isinstance(e, dict) else [e]
            if isinstance(e, dict): shared += 1; assert len(gs) == 2 and all(len(g) == 2 for g in gs), 'shared pair must be two doubles'
            for g in gs:
                for i, p in enumerate(g):
                    here.append(p); lane[p].append(L); size[p][len(g)] += 1; seat.setdefault((p, len(g)), [0] * len(g))[i] += 1
                    for q in g: met[p][q] += p != q
        if sorted(here) != list(P): err.append(f'week {t+1} bowlers')
    bad = sum(met[p][q] != 1 for p in P for q in P if q > p); R = len(W); lo, hi = R // n, -(-R // n)
    vis = {p: [lane[p].count(L) for L in range(n)] for p in P}; off = {p: v for p, v in vis.items() if not all(lo <= x <= hi for x in v)}
    print(f.split('/')[-1], 'OK' if not err and not bad else 'FAIL', '| weeks', R, 'lane pairs', n, '| couples wrong', bad, *err, '| mixes', {tuple(s[2:]) for s in size.values()}, '| off lanes', off or 0, '| shared pair-weeks', shared,
          '| same-lane moves', sum(a == b for v in lane.values() for a, b in zip(v, v[1:])), 'of', 24 * (R - 1), '| worst seat spread', max(max(s) - min(s) for s in seat.values()))
