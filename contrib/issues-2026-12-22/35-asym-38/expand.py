"""base weeks -> all 13 weeks, with a separate check. usage: expand.py cfg-name base out.json"""
import json, sys, layout
from itertools import combinations
from collections import Counter
W = layout.expand(sys.argv[1], sys.argv[2])
c = Counter(p for w in W for b in w for p in combinations(sorted(b), 2))
assert len(W) == 13 and all(sorted(x for b in w for x in b) == list(range(1, 39)) for w in W)
assert len(c) == 703 and set(c.values()) == {1}
for p in range(1, 39): assert Counter(len(b) for w in W for b in w if p in b) == {2: 1, 4: 12}
print('valid; doubles per week', [sum(len(b) == 2 for b in w) for w in W]); json.dump(W, open(sys.argv[3], 'w'))
