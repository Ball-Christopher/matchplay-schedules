"""Separate check of a 25- or 31-bowler hybrid file; shares no code with the searches or hybrid/verify.py. usage: check.py file.json trios fours weeks"""
import json, sys
d = json.load(open(sys.argv[1])); t, f, R = map(int, sys.argv[2:5]); v = d['players']; n = d['lane_pairs']; P = range(1, v + 1)
met = [[0] * (v + 1) for _ in range(v + 1)]; size = {p: [] for p in P}; lane = {p: [0] * n for p in P}; seat = {}
assert len(d['weeks']) == R and all(len(w) == n for w in d['weeks']), 'shape'
for w in d['weeks']:
    assert sorted(p for g in w if g for p in g) == list(P), 'everyone once a week'
    for L, g in enumerate(w):
        for i, p in enumerate(g or []):
            size[p].append(len(g)); lane[p][L] += 1; seat.setdefault((p, len(g)), [0] * len(g))[i] += 1
            for q in g:
                if q != p: met[p][q] += 1
assert all(met[p][q] == (p != q) for p in P for q in P), 'couples'
assert all(sorted(s) == [3] * t + [4] * f for s in size.values()), 'mix'
off = sum(not {R // n, -(-R // n)} >= set(r) for r in lane.values())
print(f'ok: {v*(v-1)//2} couples once each, mix 0/{t}/{f}, {R} weeks, {n} lane pairs, bowlers off lanes {off}, worst position spread {max(max(s)-min(s) for s in seat.values())}, groups per week', [sum(g is not None for g in w) for w in d['weeks']])
