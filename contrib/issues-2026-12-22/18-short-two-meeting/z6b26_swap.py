"""26 bowlers, 10 weeks, symmetry g of order 6 that swaps X and Y (cycles 6,6,6,6,2; weeks 6,3,1), exactly, split by the groups of X and Y.
Fixed week: {X,Y}. In base week 1 (kept by g^3) Y's group is g^3 of X's. X meets every 6-cycle twice, at residues of both parities; Y with residue r
is the same couple orbit as X with r+1. A case = for every 6-cycle its contacts (week, X or Y, residue), up to turning each cycle, permuting the
cycles, and choosing other representatives of the two week orbits. python3 z6b26_swap.py seconds_each start step"""
import sys, itertools, collections
from orbit_cp import solve
X, Y = 24, 25; mx = [(2, 1, 7)] * 4 + [(1, 3, 6)]
def norm(sig): return min(tuple(sorted((w, q, (r + s) % 6) for w, q, r in sig)) for s in range(6))
roles = [(1, 0), (0, 0), (0, 1)]; S = set()
for A in roles:
    for B in roles:
        for r in (0, 2, 4):
            for s in (1, 3, 5): S.add(norm([(A[0], A[1], (r + A[1]) % 6), (B[0], B[1], (s + B[1]) % 6)]))
cases = {}
for st in itertools.combinations_with_replacement(sorted(S), 4):
    c = collections.Counter((w, q) for sig in st for w, q, r in sig)
    t = (c[1, 0], c[0, 0], c[0, 1])
    if sum(c.values()) != 8 or t not in ((2, 3, 3), (3, 2, 3), (3, 3, 2)): continue
    # week 1's contacts are written for X only, so choosing g^b there must leave X as X: use b even (g^3 keeps the week)
    k = min(tuple(sorted(norm([(w, (q + (a if w == 0 else 0)) % 2, (r + (a if w == 0 else b)) % 6) for w, q, r in sig]) for sig in st)) for a in range(6) for b in (0, 2, 4))
    cases[k] = 1
J = []
for st in sorted(cases):
    g = collections.defaultdict(list)
    for i, sig in enumerate(st):
        for w, q, r in sig: g[w, q].append(6 * i + r)
    fx = [(2, [X, Y])] + [(w, [X + q] + p) for (w, q), p in g.items()]
    if any(len(set(b)) < len(b) for _, b in fx) or set(g[0, 0]) & set(g[0, 1]) or any((p + 3) % 6 + p // 6 * 6 in g[1, 0] for p in g[1, 0]): continue
    J.append(fx)
if __name__ == '__main__':
    secs, a, b = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); n = collections.Counter(); print(len(S), 'signatures,', len(J), 'cases', flush=True)
    for i, fx in enumerate(J):
        if i % b != a: continue
        try: s = solve(26, [6] * 4 + [2], [6, 3, 1], secs, mx, out='tmp/z6swap.json', workers=1, fix=fx)
        except KeyError: s = ('INFEASIBLE', 0, 0, 'group not allowed')
        n[s[0]] += 1; print(i, s[0], f'{s[2]:.0f}s', s[3], dict(n), flush=True)
        if s[0] in ('OPTIMAL', 'FEASIBLE'): print('FOUND', fx); break
    print('done', dict(n))
