"""37 bowlers: as extra_week.py, over many exact 40-bowler seasons (match3 output lines for the 40-bowler season). Only choices where no bowler has more than one 2-way
night over the three full rounds are tried (needed for the mix 1/10/29).   usage: extra37.py MATCHED OUTDIR first last seconds [v]"""
import sys, json, extra_week as X, run3
from itertools import combinations
from collections import Counter
f, out, a, b, sec = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]); v = int(sys.argv[6]) if len(sys.argv) > 6 else 37; V = -(-v // 4) * 4; U = (V - 1) // 3
src = json.load(open(X.ROOT + '/hybrid/seasons/' + {28: 'v28_27w_0-0-27', 40: 'v40_39w_0-0-39', 16: 'v16_15w_0-0-15'}[V] + '.json')); _, items = run3.text(src); why = Counter()
for k, line in enumerate(open(f)):
    if not a <= k < b: continue
    d = run3.apply(src, items, line); R = [{} for _ in range(3)]
    for t, w in enumerate(d['weeks']):
        for g in w:
            for q in combinations(sorted(g), 2): R[t // U][q] = frozenset(g)
    n = 0
    for D in combinations(range(1, V + 1), V - v):
        G = [[r[q] for q in combinations(D, 2)] for r in R]
        if any(len(set(g)) < len(g) for g in G): why['three in one foursome'] += 1; continue
        A = [p for g in G for q in g for p in q if p not in D]
        if len(set(A)) < len(A): why['two 2-way nights'] += 1; continue
        for l in range(3):
            n += 1; r = X.build(d, v, list(D), l, sec, 1)
            if isinstance(r, str): why[r] += 1; continue
            X.dump(r[0], f'{out}/x{v}_s{k}_{"-".join(map(str, D))}_{l + 1}.json'); why['solved'] += 1; print('solved', k, D, l + 1, r[1:], flush=True)
    print(k, n, dict(why), flush=True)
