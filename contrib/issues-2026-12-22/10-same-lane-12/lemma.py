"""Lemma: two weeks of three foursomes, groups matched one to one (same lane pair): bowlers who stay + couples who meet both weeks >= 6
(5 with one empty slot). Row by row it needs only 4 = a+b+c, but the whole table is enumerated here too."""
from itertools import product, permutations
c2 = lambda x: x*(x-1)//2
for rows in ((4,4,4), (4,4,3)):
    low = 99; m0 = 99
    R = [[(a,b,s-a-b) for a in range(s+1) for b in range(s+1-a)] for s in rows]
    for cols in set(permutations(rows)):
        for M in product(*R):
            if tuple(map(sum, zip(*M))) != cols: continue
            opp = sum(c2(x) for r in M for x in r); m0 = min(m0, opp)
            low = min(low, opp + min(sum(M[i][p[i]] for i in range(3)) for p in permutations(range(3))))
    print(rows, "fewest stays + repeat meetings between two weeks:", low, "| fewest repeat meetings:", m0)
