"""Stand-alone check of the draws in draws/ (no library code) beside the published ones. python3 check.py [ID...]"""
import json, sys
from collections import Counter
from itertools import combinations
from pathlib import Path
H = Path(__file__).resolve().parent
LIB = {s['id']: s['draw'] for s in json.load(open(H.parents[2]/'qualifying/schemes.json'))['schemes']}
def measure(D):
    B, M, K = len(D), len(D[0]), len(D[0][0]); n = M*K; P = range(1, n+1)
    assert all(len(w) == M and all(len(g) == K for g in w) and sorted(p for g in w for p in g) == list(P) for w in D)
    lane = [{p: l for l, g in enumerate(w) for p in g} for w in D]
    seat = [{p: i for g in w for i, p in enumerate(g)} for w in D]
    vis = [sum(x[p] == l for x in lane) for p in P for l in range(M)]
    meet = [sum(x[a] == x[b] for x in lane) for a, b in combinations(P, 2)]
    ring = list(range(0, K, 2))+list(range(1, K, 2))
    fol = Counter((g[ring[i]], g[ring[i-1]]) for w in D for g in w for i in range(K)); uf = Counter(frozenset(e) for e in fol.elements())
    pos = [sum(s[p] == q for s in seat) for p in P for q in range(K)]
    left = [sum(s[p] % 2 == 0 for s in seat) for p in P]
    gap, share = [], []
    for a, b in combinations(P, 2):
        x = sum(lane[u][a] == lane[t][b] for u in range(B) for t in range(u)); y = sum(lane[u][b] == lane[t][a] for u in range(B) for t in range(u))
        gap.append(abs(x-y)); share.append(x+y)
    even = -(-sum(share)//len(share))
    link = [sum(any(x[p] == i for x in lane) and any(x[p] == j for x in lane) for p in P) for i, j in combinations(range(M), 2)]
    step = [[abs(lane[t][p]-lane[t-1][p]) for t in range(1, B)] for p in P]
    return {'visits to a lane pair': (min(vis), max(vis)), 'meetings of a couple': (min(meet), max(meet)), 'repeated meetings': sum(max(0, m-1) for m in meet),
      'ordered follows: most, repeats': (max(fol.values()), sum(v-1 for v in fol.values())), 'follows either way: most, repeats': (max(uf.values()), sum(v-1 for v in uf.values())),
      'side spread, position spread': (max(left)-min(left), max(max(pos[i*K:i*K+K])-min(pos[i*K:i*K+K]) for i in range(n))),
      'bowlers linking two pairs': (min(link), max(link)), 'takeover gap: worst, total': (max(gap), sum(gap)),
      'sharing: most, over even share': (max(share), sum(max(0, s-even) for s in share)),
      'walk: worst, longest, total': (max(map(sum, step)), max(map(max, step)), sum(map(sum, step))),
      'stays, quick returns': (sum(s.count(0) for s in step), sum(lane[t][p] == lane[t-2][p] for t in range(2, B) for p in P))}
for f in sorted((H/'draws').glob('*.json')):
    if sys.argv[1:] and f.stem not in sys.argv[1:]: continue
    new, old = measure(json.load(open(f))['draw']), measure(LIB[f.stem]); print(f.stem)
    for k in new: print(f'  {k:36} published {str(old[k]):16} new {new[k]}{"" if old[k] != new[k] else "   same"}')
