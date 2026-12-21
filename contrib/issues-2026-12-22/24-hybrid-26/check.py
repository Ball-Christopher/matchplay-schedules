"""Separate check of a 26-bowler hybrid file; shares no code with the search or hybrid/verify.py. usage: check.py file.json"""
import json, sys
d = json.load(open(sys.argv[1])); n = d['lane_pairs']; P = range(1, 27)
met = [[0] * 27 for _ in range(27)]; size = {p: [] for p in P}; lane = {p: [0] * n for p in P}; seat = {}
assert len(d['weeks']) == 12 and all(len(w) == n for w in d['weeks'])
for w in d['weeks']:
    assert sorted(p for g in w if g for p in g) == list(P)
    for L, g in enumerate(w):
        for i, p in enumerate(g or []):
            size[p].append(len(g)); lane[p][L] += 1; seat.setdefault((p, len(g)), [0] * len(g))[i] += 1
            for q in g:
                if q != p: met[p][q] += 1
assert all(met[p][q] == (p != q) for p in P for q in P), 'couples'
assert all(sorted(s) == [2] + [3] * 9 + [4] * 2 for s in size.values()), 'mix'
assert {x for r in lane.values() for x in r} == {1, 2}, 'lanes'
assert all(max(s) - min(s) <= 1 for s in seat.values()), 'positions'
rot = lambda p: p if p > 24 else (p - 1) // 3 * 3 + p % 3 + 1
W = {frozenset(frozenset(g) for g in w if g) for w in d['weeks']}
assert {frozenset(frozenset(map(rot, g)) for g in w) for w in W} == W, 'symmetry'
print('ok: 325 couples once each, mix 1/9/2, lanes 1 or 2 visits, positions within 1, order-three symmetry; groups per week', [sum(g is not None for g in w) for w in d['weeks']])
