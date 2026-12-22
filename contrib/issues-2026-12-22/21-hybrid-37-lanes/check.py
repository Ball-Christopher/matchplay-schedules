"""Separate check and comparison; shares no code with the searches or the library's checkers. usage: check.py file.json..."""
import json, sys
def measure(f):
    d = json.load(open(f)); W = d['weeks']; n = d['lane_pairs']; v = d['players']; R = len(W); lam = R // 14; P = range(1, v + 1)
    met = [[[] for _ in range(v + 1)] for _ in range(v + 1)]; at = []; size = {p: [] for p in P}; seat = {}; groups = {}
    for t, w in enumerate(W):
        assert len(w) == n and sorted(p for g in w if g for p in g) == list(P), 'everyone once a week, one group a lane pair'
        a = {}; at.append(a)
        for l, g in enumerate(w):
            if not g: continue
            groups[frozenset(g)] = groups.get(frozenset(g), 0) + 1
            for i, p in enumerate(g):
                a[p] = l; size[p].append(len(g)); seat.setdefault((p, len(g)), [0] * len(g))[i] += 1
                for q in g:
                    if q != p: met[p][q].append(t)
    assert all(len(met[p][q]) == lam * (p != q) for p in P for q in P), 'couples'
    assert all(sorted(s) == [3] * 6 * lam + [4] * 8 * lam for s in size.values()), 'mix'
    def off(ts):
        k = len(ts); lo, hi = k // n, -(-k // n); e = [sum(max(0, lo - c, c - hi) for c in ([at[t][p] for t in ts].count(l) for l in range(n))) for p in P]
        return sum(x > 0 for x in e), sum(e)
    return {'weeks': R, 'bowlers off lanes, visits off': off(range(R)), 'per round': [off(range(i, i + 14)) for i in range(0, R, 14)] if lam > 1 else '-',
            'same lane pair next week': sum(at[t][p] == at[t - 1][p] for t in range(1, R) for p in P),
            'mean lane change': round(sum(abs(at[t][p] - at[t - 1][p]) for t in range(1, R) for p in P) / v / (R - 1), 2),
            'worst position spread': max(max(s) - min(s) for s in seat.values()), 'repeated groups': sum(c - 1 for c in groups.values()),
            'couples meeting two weeks running': sum(b - a == 1 for p in P for q in range(1, p) for a, b in zip(met[p][q], met[p][q][1:])),
            'fewest weeks between meetings': min((b - a for p in P for q in range(1, p) for a, b in zip(met[p][q], met[p][q][1:])), default='-')}
for f in sys.argv[1:]: print(f, *(f'  {k}: {x}' for k, x in measure(f).items()), sep='\n')
