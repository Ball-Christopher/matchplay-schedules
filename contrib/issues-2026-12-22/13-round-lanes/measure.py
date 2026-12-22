"""Independent checker and scorer for season files, plain and asymmetric (shares no code with rounds.cpp or check_multi.py).
python3 measure.py FILE...    one JSON line per file. `valid` needs every bowler once a week, every couple scored once per round, one season mix."""
import json, sys
from collections import Counter
from itertools import combinations
def entries(e):
    if e is None: return []
    if isinstance(e, dict):
        if 'wrapped' in e: return [(g, list(combinations(g, 2))) for g in e['wrapped']]
        return [(e['group'], e['scored'])]
    return [(e, list(combinations(e, 2)))]
def out(row, weeks, n):
    lo = weeks // n; hi = lo + (weeks % n > 0)
    return sum(lo - x if x < lo else x - hi if x > hi else 0 for x in row)
def measure(path):
    d = json.load(open(path)); v, n, B, W = d['players'], d['lane_pairs'], d['blocks'], d['weeks']; bad = []; where = []; wraps = 0
    if sum(B) != len(W): bad.append('blocks')
    rnd = [r for r, b in enumerate(B) for _ in range(b)]; per = [Counter() for _ in B]; nights = [Counter() for _ in range(v + 1)]
    seat = [[Counter() for _ in range(v + 1)] for _ in B]; whole = [Counter() for _ in B]; shared = [Counter() for _ in B]; rmix = [[Counter() for _ in range(v + 1)] for _ in B]
    for t, w in enumerate(W):
        if len(w) != n: bad.append('lanes')
        at = [None] * (v + 1); r = rnd[t]
        for l, e in enumerate(w):
            gs = entries(e); wraps += len(gs) > 1
            if len(gs) > 1 and [len(g) for g, _ in gs] != [2, 2]: bad.append('wrap')
            for g, sc in gs:
                if not 2 <= len(g) <= 4 or len(set(g)) != len(g): bad.append('group')
                whole[r][frozenset(g)] += 1; k = Counter()
                for c in combinations(sorted(g), 2): shared[r][c] += 1
                for a, b in sc:
                    if a not in g or b not in g: bad.append('scored')
                    per[r][min(a, b), max(a, b)] += 1; k[a] += 1; k[b] += 1
                for i, p in enumerate(g):
                    if at[p] is not None: bad.append('twice')
                    at[p] = l; nights[p][len(g), k[p]] += 1; rmix[r][p][k[p]] += 1; seat[r][p][len(g), i] += 1
        if None in at[1:]: bad.append('absent')
        where.append(at[1:])
    for c in per:
        if len(c) != v * (v - 1) // 2 or max(c.values()) != 1: bad.append('couples')
    mix = {tuple(sum(x for (s, o), x in nights[p].items() if o == k) for k in range(4)) for p in range(1, v + 1)}
    if len(mix) != 1 or list(mix)[0][0]: bad.append('mix')
    def table(ts):
        m = [[0] * n for _ in range(v)]
        for t in ts:
            for p, l in enumerate(where[t]): m[p][l] += 1
        return [out(x, len(ts), n) for x in m]
    S = table(range(len(W))); R = [table([t for t in range(len(W)) if rnd[t] == r]) for r in range(len(B))]
    stay = [sum(where[t][p] == where[t + 1][p] for t in range(len(W) - 1)) for p in range(v)]; run = 1
    for p in range(v):
        k = 1
        for t in range(1, len(W)): k = k + 1 if where[t][p] == where[t - 1][p] else 1; run = max(run, k)
    def spread(rs): return max(max(x) - min(x) for p in range(1, v + 1) for s in (2, 3, 4) for x in [[sum(seat[r][p][s, i] for r in rs) for i in range(s)]])
    tot = sum(whole, Counter()); walk = sum(abs(where[t][p] - where[t + 1][p]) for t in range(len(W) - 1) for p in range(v)) / v / (len(W) - 1)
    return {'file': path.split('/')[-1], 'valid': not bad, 'errors': sorted(set(bad)), 'mix': list(mix)[0][1:] if len(mix) == 1 else None, 'v': v, 'n': n, 'blocks': B,
            'season_off': sum(x > 0 for x in S), 'season_out': sum(S), 'round_off': [sum(x > 0 for x in r) for r in R], 'round_out': [sum(r) for r in R], 'out': sum(map(sum, R)),
            'wraps': wraps, 'rep': [sum(c - 1 for g, c in tot.items() if len(g) == k) for k in (2, 3, 4)], 'same': sum(stay), 'same_max': max(stay), 'run': run,
            'pos': spread(range(len(B))), 'pos_after': [spread(range(r + 1)) for r in range(len(B))],
            'shared_again': sum(x - 1 for c in shared for x in c.values()) , 'walk': round(walk, 2), 'fair': [len({tuple(sorted(m.items())) for m in r[1:]}) == 1 for r in rmix]}
if __name__ == '__main__':
    for f in sys.argv[1:]: print(json.dumps(measure(f)))
