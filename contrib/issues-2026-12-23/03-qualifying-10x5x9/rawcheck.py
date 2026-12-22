"""Check raw 'SOL name v1 v2 ...' lines (lane of each bowler, block by block). Standard library only."""
import sys
from itertools import combinations
from collections import Counter
for line in sys.stdin:
    if not line.startswith('SOL'): continue
    v = list(map(int, line.split()[2:]))
    assert len(v) == 450, len(v)
    L = [v[50*b:50*b+50] for b in range(9)]
    ok_groups = all(Counter(r) == Counter({l: 5 for l in range(10)}) for r in L)
    ok_lanes = all(len({L[b][p] for b in range(9)}) == 9 for p in range(50))
    meet = Counter((p, q) for b in range(9) for p, q in combinations(range(50), 2) if L[b][p] == L[b][q])
    print(line.split()[1], 'fives', ok_groups, 'lanes distinct', ok_lanes, 'meetings', sum(meet.values()),
          'couples', len(meet), 'most', max(meet.values()))
