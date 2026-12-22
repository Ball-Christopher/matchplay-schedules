"""Check SOL lines without the search's code. usage: quick.py M K B LAM FILE..."""
import sys
from itertools import combinations
from collections import Counter
M, K, B, lam = map(int, sys.argv[1:5]); N = M*K
for f in sys.argv[5:]:
    for line in open(f):
        if line[:3] != 'SOL': continue
        w = line.split(); v = list(map(int, w[2:])); assert len(v) == N*B
        L = [v[b*N:b*N+N] for b in range(B)]
        assert all(Counter(x) == {l: K for l in range(M)} for x in L)
        vis = {Counter(x[p] for x in L)[l] for p in range(N) for l in range(M)}
        met = [sum(x[a] == x[b] for x in L) for a, b in combinations(range(N), 2)]
        print(w[1], 'OK' if max(met) <= lam and vis <= {B//M, -(-B//M)} else 'BAD', 'visits', sorted(vis), 'meetings', dict(Counter(met)))
