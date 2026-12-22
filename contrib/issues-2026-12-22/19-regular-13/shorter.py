"""Can a regular 13-bowler season with every couple meeting three times and one season mix be shorter than 19 weeks?
Counts only: no rounds assumed. For each length, every mix with whole groups, and every set of week shapes that adds up to it."""
from itertools import combinations_with_replacement as cwr
S = [(a, b, c) for a in range(7) for b in range(5) for c in range(4) if 2*a + 3*b + 4*c == 13]
for W in range(12, 20):
    res = []
    for a4 in range(W + 1):
        for a3 in range(W + 1 - a4):
            a2 = W - a3 - a4
            if a2 + 2*a3 + 3*a4 != 36 or 13*a2 % 2 or 13*a3 % 3 or 13*a4 % 4: continue
            want = (13*a2 // 2, 13*a3 // 3, 13*a4 // 4)
            res.append(((a2, a3, a4), sum(tuple(map(sum, zip(*m))) == want for m in cwr(S, W))))
    print(W, 'weeks: mix -> sets of week shapes', res or 'no mix gives whole groups')
