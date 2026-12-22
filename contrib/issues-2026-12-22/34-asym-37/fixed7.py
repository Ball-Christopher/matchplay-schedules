"""Order three: the seven fixed bowlers must split K7 into three pairs, a paw, a diamond, a full four and a triangle, each bowler scoring
1, 2 and 3 once each (plus one night with a moving cycle). Lists every split up to renaming, then every way to place the pieces in the
four fixed weeks: the first three hold one of the pairs each, the odd week none; each bowler is in at most one piece a week."""
import itertools
from collections import Counter
V = range(7); E = set(itertools.combinations(V, 2)); K = set(itertools.combinations((0, 1, 2, 3), 2)); out = []; allp = []
def ok(deg): return all(sorted(deg[v]) == [1, 2, 3] for v in V)
norm = lambda es: {tuple(sorted(e)) for e in es}
for d1, d2 in itertools.combinations(V, 2):
    for u, w in itertools.combinations([x for x in V if x not in (d1, d2)], 2):
        D = norm([(d1, d2), (d1, u), (d1, w), (d2, u), (d2, w)])
        if D & K: continue
        for t in V:
            for y, z in itertools.combinations([x for x in V if x != t], 2):
                for l in V:
                    if l in (t, y, z): continue
                    Pw = norm([(t, y), (t, z), (y, z), (t, l)])
                    if Pw & (K | D): continue
                    for T in itertools.combinations(V, 3):
                        Tr = set(itertools.combinations(T, 2))
                        if Tr & (K | D | Pw): continue
                        rest = E - K - D - Pw - Tr
                        if len(rest) != 3: continue
                        deg = [[] for _ in V]
                        for part in (K, D, Pw, Tr, *[{e} for e in rest]):
                            c = Counter(x for e in part for x in e)
                            for x in c: deg[x].append(c[x])
                        if not ok(deg): continue
                        pieces = {'full': (0, 1, 2, 3), 'diamond': (d1, d2, u, w), 'paw': (t, y, z, l), 'triangle': T}
                        n = 0; pat = Counter()
                        for pr in itertools.permutations(sorted(rest)):
                            for wk in itertools.product(range(4), repeat=4):
                                cells = [list(p) for p in pr] + [[]]
                                for i, name in zip(wk, pieces): cells[i] += pieces[name]
                                if all(len(set(c)) == len(c) for c in cells): n += 1; pat[tuple(len(c) for c in cells)] += 1
                        out.append((sorted(rest), pieces, n, dict(pat)))
print('splits', len(out)); print('with a placement', sum(o[2] > 0 for o in out)); [print(o) for o in out[:3]]
