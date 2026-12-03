"""RC(24, 4) from Lamken, Mills and Rees (1998), Section 3, v = 24.
Points (i, j), i mod 3, j mod 8; roster number 3*j + i + 1.
Two classes developed mod 3 give 6 weeks; two pairs of blocks developed mod 3 give 2 more.
Writes the cover in finish.py's format after checking it."""
import sys
from collections import Counter
from itertools import combinations
C1 = [((0,0),(1,0),(1,1),(0,2)), ((2,0),(2,3),(0,4),(0,6)), ((0,1),(1,2),(0,3),(1,3)),
      ((2,1),(2,2),(0,5),(0,7)), ((1,4),(1,5),(2,6),(2,7)), ((2,4),(2,5),(1,6),(1,7))]
C2 = [((0,0),(2,1),(0,4),(2,4)), ((1,0),(2,3),(1,5),(2,5)), ((2,0),(1,3),(1,7),(2,7)),
      ((0,1),(1,1),(1,6),(0,7)), ((0,2),(1,2),(1,4),(0,5)), ((2,2),(0,3),(0,6),(2,6))]
S7 = [((0,0),(0,1),(2,5),(2,6)), ((0,2),(0,3),(2,4),(2,7))]
S8 = [((0,0),(1,2),(0,6),(1,7)), ((0,1),(2,3),(2,4),(0,5))]
num = lambda i, j: 3 * j + i % 3 + 1
weeks = [[[num(i + t, j) for i, j in b] for b in C] for C in (C1, C2) for t in range(3)]
weeks += [[[num(i + t, j) for i, j in b] for b in S for t in range(3)] for S in (S7, S8)]
for w in weeks: assert sorted(x for g in w for x in g) == list(range(1, 25))
c = Counter(tuple(sorted(p)) for w in weeks for g in w for p in combinations(g, 2))
rep = [p for p, n in c.items() if n > 1]
assert len(c) == 276 and all(c[p] == 2 for p in rep) and sorted(x for p in rep for x in p) == list(range(1, 25))
print('RC(24,4): 8 weeks, all 276 couples, 12 repeated couples forming a perfect matching')
open(sys.argv[1], 'w').write(''.join('|'.join(' '.join(map(str, g)) for g in w) + '\n' for w in weeks))
