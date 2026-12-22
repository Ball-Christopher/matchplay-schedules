"""usage: finish.py season lane_pairs lanefile out.json   Takes the lane solutions of lanecover for a season, finds for each the week order with the
fewest bowlers staying on a lane pair two weeks running (exact, over subsets of weeks), keeps the best, balances positions, writes the library format."""
import sys, json, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../../../tools'); from positions import assign
s, n, lf, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]; W = json.load(open(f'seasons/{s}.json'))['weeks']; R = len(W); best = None; tab = collections.Counter()
for line in open(lf):
    L = [{} for _ in W]; X = [collections.defaultdict(list) for _ in W]
    for w, part in enumerate(line.split('|')):
        for t in part.split():
            l, g = map(int, t.split(':')); X[w][l].append(W[w][g])
            for p in W[w][g]: L[w][p] = l
    v = [[sum(L[w][p] == l for w in range(R)) for l in range(n)] for p in range(1, 25)]; lo, hi = R // n, -(-R // n)
    off = sum(any(not lo <= x <= hi for x in r) for r in v); dev = sum(max(0, lo - x, x - hi) for r in v for x in r); wr = sum(len(g) == 2 for x in X for g in x.values())
    c = [[sum(L[a][p] == L[b][p] for p in L[a]) for b in range(R)] for a in range(R)]
    D = {(1 << i, i): (0, (i,)) for i in range(R)}
    for m in range(1, 1 << R):
        for i in range(R):
            if (m, i) in D:
                d, path = D[m, i]
                for j in range(R):
                    if not m >> j & 1:
                        k = (m | 1 << j, j); e = d + c[i][j]
                        if k not in D or e < D[k][0]: D[k] = (e, path + (j,))
    d, path = min(D[(1 << R) - 1, i] for i in range(R)); q = (off, dev, wr, d); tab[q] += 1
    if best is None or q < best[0]: best = (q, path, X)
print('(bowlers off, visits off, shared lane pairs, same-lane moves): solutions', sorted(tab.items()))
q, path, X = best; X = [X[w] for w in path]; flat = [[(l, i) for l in sorted(x) for i in range(len(x[l]))] for x in X]; P = [{l: [list(g) for g in x[l]] for l in x} for x in X]
for k in (2, 3, 4):
    ix = [[(l, i) for l, i in f if len(x[l][i]) == k] for f, x in zip(flat, X)]
    for r, o, y in zip(ix, assign([[x[l][i] for l, i in r] for r, x in zip(ix, X)], k), P):
        for (l, i), g in zip(r, o): y[l][i] = list(g)
wk = [[None if l not in y else y[l][0] if len(y[l]) == 1 else {'wrapped': y[l]} for l in range(n)] for y in P]
mix = [sum(len(g) == k and 1 in g for w in W for g in w) for k in (2, 3, 4)]
json.dump({'players': 24, 'lane_pairs': n, 'mix_2_3_4': mix, 'lane_bowlers_off': q[0], 'wrapped': q[2], 'method': 'Symmetry group on bowlers and weeks together, complete orbit search; every lane solution listed; week order by exact search', 'weeks': wk}, open(out, 'w'))
