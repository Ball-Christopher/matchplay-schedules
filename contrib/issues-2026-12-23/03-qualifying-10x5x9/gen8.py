import sys                       # check eight-block controls expanded by expand.py
from itertools import combinations
from collections import Counter
K, B = int(sys.argv[1]), int(sys.argv[2]); N = 10*K; good = bad = 0
for l in sys.stdin:
    if not l.startswith('SOL'): continue
    v = list(map(int, l.split()[2:])); assert len(v) == N*B; L = [v[N*b:N*b+N] for b in range(B)]
    ok = all(len({L[b][p] for b in range(B)}) == B for p in range(N)) and all(set(Counter(r).values()) == {K} for r in L)
    m = Counter((p, q) for r in L for p, q in combinations(range(N), 2) if r[p] == r[q]); ok &= max(m.values()) == 1
    good += ok; bad += not ok
print('valid', good, 'invalid', bad)
