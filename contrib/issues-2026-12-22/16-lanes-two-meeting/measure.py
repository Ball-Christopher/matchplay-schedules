"""Independent checker and comparison (shares no code with the search or with check_multi.py).
python3 measure.py FILE...   file format: see f-multi-round/check_multi.py"""
import json, sys
from collections import Counter
from itertools import combinations
def measure(path):
    d = json.load(open(path)); v, n, B, W = d['players'], d['lane_pairs'], d['blocks'], d['weeks']; bad = []
    where, places, sizes = [], {}, {}; couples = [Counter() for _ in B]; whole = Counter(); wraps = 0; t = 0; prev = 0
    for b, wk in enumerate(B):
        for w in W[t:t + wk]:
            assert len(w) == n; at = {}
            for l, e in enumerate(w):
                gs = [] if e is None else e['wrapped'] if isinstance(e, dict) else [e]; wraps += isinstance(e, dict)
                if len(gs) == 2 and any(len(g) != 2 for g in gs): bad.append('wrap')
                for g in gs:
                    if len(g) not in (2, 3, 4): bad.append('size')
                    whole[tuple(sorted(g))] += 1
                    for c in combinations(sorted(g), 2): couples[b][c] += 1
                    for i, p in enumerate(g):
                        if p in at: bad.append(f'{p} twice')
                        at[p] = l; places.setdefault((p, len(g)), [0] * len(g))[i] += 1; sizes.setdefault(p, Counter())[len(g)] += 1
            if set(at) != set(range(1, v + 1)): bad.append('missing bowler')
            where.append(at)
        t += wk
    if t != len(W): bad.append('blocks')
    for c in couples:
        if len(c) != v * (v - 1) // 2 or set(c.values()) != {1}: bad.append('couples not once per round')
    if len({tuple(sorted(s.items())) for s in sizes.values()}) != 1: bad.append('mix differs')
    def miss(ws):
        lo, hi = len(ws) // n, -(-len(ws) // n); r = []
        for p in range(1, v + 1):
            c = Counter(a[p] for a in ws); r.append(sum(max(0, c[l] - hi) + max(0, lo - c[l]) for l in range(n)))
        return r
    S = miss(where); R = []; t = 0
    for wk in B: R.append(miss(where[t:t + wk])); t += wk
    stay = [sum(a[p] == b[p] for a, b in zip(where, where[1:])) for p in range(1, v + 1)]
    run = max(next((k for k in range(1, len(where) - i) if where[i + k][p] != where[i][p]), len(where) - i) for p in range(1, v + 1) for i in range(len(where)))
    return {'file': path.split('/')[-1], 'valid': not bad, 'errors': bad[:4], 'bowlers_off': sum(x > 0 for x in S), 'visits_out': sum(S),
            'round_bowlers_off': [sum(x > 0 for x in r) for r in R], 'round_visits_out': [sum(r) for r in R], 'same_lane_moves': sum(stay),
            'most_same_lane_one_bowler': max(stay), 'longest_run': run, 'repeated_groups': {k: sum(c - 1 for g, c in whole.items() if len(g) == k) for k in (2, 3, 4)},
            'wraps': wraps, 'position_spread': max(max(c) - min(c) for c in places.values()), 'walk': round(sum(abs(a[p] - b[p]) for a, b in zip(where, where[1:]) for p in a) / v / (len(where) - 1), 2)}
if __name__ == '__main__':
    for f in sys.argv[1:]: print(json.dumps(measure(f)))
