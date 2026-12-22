"""Checks a 38-bowler season file from scratch: check.py file.json (asymmetric or hybrid format)."""
import json, sys
from itertools import combinations
from collections import Counter, defaultdict
d = json.load(open(sys.argv[1])); v = d['players']; L = d['lane_pairs']; meet = Counter(); same = Counter(); lane = Counter(); mix = defaultdict(Counter); pos = Counter(); where = []; wraps = []
for w in d['weeks']:
    here = {}; wr = 0
    for l, e in enumerate(w):
        if e is None: continue
        if isinstance(e, dict) and 'group' in e: l = e['lane'] - 1; phys = [e['group']]; sc = {tuple(sorted(x)) for x in e['scored']}; assert len(sc) == len(e['scored'])
        else: phys = e['wrapped'] if isinstance(e, dict) else [e]; sc = {tuple(sorted(x)) for g in phys for x in combinations(g, 2)}
        mem = [p for g in phys for p in g]; assert len(mem) in (2, 4) and 0 <= l < L; wr += len(mem) == 4 and len(sc) == 2
        assert l not in here.values() and all(a in mem and b in mem and a != b for a, b in sc)
        deg = Counter(p for c in sc for p in c); same.update(tuple(sorted(c)) for c in combinations(mem, 2)); meet.update(sc)
        for g in phys:
            for i, p in enumerate(g): pos[p, len(g), i] += 1
        for p in mem: assert p not in here; here[p] = l; lane[p, l] += 1; mix[p][deg[p]] += 1
    assert set(here) == set(range(1, v + 1)); where.append(here); wraps.append(wr)
assert len(meet) == v * (v - 1) // 2 and set(meet.values()) == {1}, 'couples'
assert len({tuple(sorted(m.items())) for m in mix.values()}) == 1, 'mix'
R = len(where); lo, hi = R // L, -(-R // L)
off = [p for p in range(1, v + 1) if any(not lo <= lane[p, l] <= hi for l in range(L))]; assert len(off) == d['lane_bowlers_off']
sp = max(max(x) - min(x) for p in range(1, v + 1) for k in (2, 3, 4) for x in [[pos[p, k, i] for i in range(k)]])
print(sys.argv[1], 'OK weeks', R, 'mix', dict(mix[1]), 'lane pairs', L, 'off', len(off), 'position spread', sp, 'wraps', sum(wraps), wraps,
      'same lane twice running', sum(a[p] == b[p] for a, b in zip(where, where[1:]) for p in a), 'walk %.2f' % (sum(abs(a[p] - b[p]) for a, b in zip(where, where[1:]) for p in a) / v / (R - 1)), 'couples sharing a lane again', sum(x > 1 for x in same.values()))
