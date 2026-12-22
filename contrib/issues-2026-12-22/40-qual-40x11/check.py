"""Stand-alone check of M10_K4_B11.json (no library code), beside the published draw. python3 check.py"""
import json, sys
from collections import Counter
from itertools import combinations
from pathlib import Path
H = Path(__file__).resolve().parent
F = sys.argv[1] if len(sys.argv) > 1 else 'M10_K4_B11.json'
def measure(D):
    n, M = 40, 10
    assert len(D) == 11 and all(len(w) == M and sorted(p for g in w for p in g) == list(range(1, 41)) and all(len(g) == 4 for g in w) for w in D)
    meet = Counter(frozenset(e) for w in D for g in w for e in combinations(g, 2))
    lane = [{p: l for l, g in enumerate(w) for p in g} for w in D]
    vis = {p: Counter(x[p] for x in lane) for p in lane[0]}
    pos = {p: Counter(g.index(p) for w in D for g in w if p in g) for p in lane[0]}
    left = [pos[p][0]+pos[p][2] for p in pos]
    # lane order 1,3,2,4 and round again
    fol = Counter((g[a], g[b]) for w in D for g in w for a, b in ((2, 0), (1, 2), (3, 1), (0, 3)))
    gap, share = [], []
    for a, b in combinations(range(1, 41), 2):
        x = sum(lane[u][a] == lane[t][b] for t in range(11) for u in range(t+1, 11))
        y = sum(lane[u][b] == lane[t][a] for t in range(11) for u in range(t+1, 11))
        gap.append(abs(x-y)); share.append(x+y)
    link = [sum(1 for p in vis if vis[p][i] and vis[p][j]) for i, j in combinations(range(M), 2)]
    step = {p: [abs(lane[i][p]-lane[i-1][p]) for i in range(1, 11)] for p in lane[0]}
    return {'repeated meetings': sum(c-1 for c in meet.values()), 'most meetings': max(meet.values()),
      'couples met': len(meet), 'opponents': sorted(set(sum(p in e for e in meet) for p in pos)),
      'visits per lane pair': sorted(Counter(tuple(sorted(vis[p][l] for l in range(M))) for p in vis).items()),
      'repeated follows': sum(c-1 for c in fol.values()), 'left starts': (min(left), max(left)),
      'each position': (min(pos[p][q] for p in pos for q in range(4)), max(pos[p][q] for p in pos for q in range(4))),
      'fewest/most linking two lane pairs': (min(link), max(link)),
      'takeover worst gap': max(gap), 'takeover total gap': sum(gap), 'sharing most': max(share), 'couples sharing over 12': sum(s > 12 for s in share),
      'walk worst/longest/total': (max(map(sum, step.values())), max(map(max, step.values())), sum(map(sum, step.values()))),
      'stays': sum(s.count(0) for s in step.values()),
      'quick returns': sum(lane[i][p] == lane[i-2][p] for i in range(2, 11) for p in lane[0])}
new = measure(json.load(open(H/F))['draw'])
old = measure(next(s for s in json.load(open(H.parents[2]/'qualifying/schemes.json'))['schemes'] if s['id'] == 'M10_K4_B11')['draw'])
assert new['repeated meetings'] == 0 and new['couples met'] == 660 and new['most meetings'] == 1
for k in new: print(f'{k:36} published {old[k]}   new {new[k]}')
