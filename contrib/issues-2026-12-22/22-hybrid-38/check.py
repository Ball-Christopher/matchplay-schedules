"""Separate check of a 38-bowler hybrid file; shares no code with the search or hybrid/verify.py. usage: check.py file.json"""
import json, sys, itertools, collections
d = json.load(open(sys.argv[1])); W = d['weeks']; R = len(W); mix = {15: (1, 6, 8), 14: (1, 3, 10), 16: (1, 9, 6)}[R]; P = range(1, 39)
rows = [[(L, g) for L, e in enumerate(w) if e for g in (e['wrapped'] if isinstance(e, dict) else [e])] for w in W]
for w in rows: assert sorted(p for _, g in w for p in g) == list(P), 'everyone once a week'
met = collections.Counter(frozenset(c) for w in rows for _, g in w for c in itertools.combinations(g, 2))
assert len(met) == 703 and set(met.values()) == {1}, 'couples'
size = collections.Counter((p, len(g)) for w in rows for _, g in w for p in g)
assert all(tuple(size[p, k] for k in (2, 3, 4)) == mix for p in P), 'mix'
print('ok: 703 couples once each, everyone', mix, 'groups per week', [len(w) for w in rows])
if 'lane_pairs' in d:
    n = d['lane_pairs']; lane = collections.Counter((p, L) for w in rows for L, g in w for p in g); lo, hi = R // n, -(-R // n)
    assert all(len(w) == n for w in W) and all(not isinstance(e, dict) or [len(g) for g in e['wrapped']] == [2, 2] for w in W for e in w)
    seat = collections.defaultdict(lambda: [0] * 4)
    for w in rows:
        for _, g in w:
            for i, p in enumerate(g): seat[p, len(g)][i] += 1
    print('lane pairs', n, 'bowlers off', sum(any(not lo <= lane[p, L] <= hi for L in range(n)) for p in P), 'visits', sorted({lane[p, L] for p in P for L in range(n)}),
          'wrapped', sum(isinstance(e, dict) for w in W for e in w), 'positions off', sum(max(s[:k]) - min(s[:k]) > 1 for (p, k), s in seat.items()))
