"""RC(36, 4) from Lamken, Mills and Rees (1998), Section 3, v = 36.

Points (i, j), i mod 9, j mod 4; roster number 9*j + i + 1.
One base class developed mod 9 gives 9 classes; three short-orbit
blocks developed mod 9 give 3 more. Writes the cover in finish.py's format
and checks: 12 weeks x 9 foursomes, every couple covered, the repeated
couples form a perfect matching.
"""
import sys
from collections import Counter
from itertools import combinations

BASE = [((0,0),(1,0),(3,0),(1,1)), ((2,0),(6,0),(0,2),(5,3)), ((4,0),(6,1),(7,1),(3,2)),
        ((5,0),(4,1),(2,2),(7,2)), ((8,0),(3,1),(4,2),(3,3)), ((7,0),(0,3),(4,3),(7,3)),
        ((0,1),(2,1),(5,1),(6,3)), ((8,1),(1,2),(1,3),(2,3)), ((5,2),(6,2),(8,2),(8,3))]
SHORT = [((0,0),(0,1),(0,2),(7,3)), ((0,0),(5,1),(4,2),(1,3)), ((0,0),(6,1),(1,2),(5,3))]
num = lambda i, j: 9 * j + i % 9 + 1
weeks = [[[num(i + t, j) for i, j in b] for b in BASE] for t in range(9)]
weeks += [[[num(i + t, j) for i, j in b] for t in range(9)] for b in SHORT]

for w in weeks:
    assert sorted(x for g in w for x in g) == list(range(1, 37)), 'week is not a partition'
c = Counter(tuple(sorted(p)) for w in weeks for g in w for p in combinations(g, 2))
assert len(c) == 630, f'{630 - len(c)} couples uncovered'
rep = [p for p, n in c.items() if n > 1]
assert all(c[p] == 2 for p in rep) and sorted(x for p in rep for x in p) == list(range(1, 37))
print(f'RC(36,4): 12 weeks, 108 blocks, all 630 couples, {len(rep)} repeated couples forming a perfect matching')
with open(sys.argv[1] if len(sys.argv) > 1 else 'lmr36_cover.txt', 'w') as f:
    for w in weeks: f.write('|'.join(' '.join(map(str, g)) for g in w) + '\n')
