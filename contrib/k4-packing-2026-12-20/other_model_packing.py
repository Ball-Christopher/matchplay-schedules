"""Check the other model's explicit 43-foursome packing (pasted 20 December)."""
from itertools import combinations
from collections import Counter
W = [
 [[1,6,13,14],[2,4,8,18],[3,5,9,19],[12,17,24,25],[15,20,22,23]],
 [[3,8,11,15],[2,5,6,16],[1,4,10,20],[7,9,13,23],[14,19,21,22]],
 [[1,11,22,25],[2,7,14,15],[5,10,12,13],[3,4,16,21],[9,18,20,24]],
 [[9,14,16,17],[7,10,11,21],[1,5,18,23],[4,13,15,19],[2,3,20,25]],
 [[13,18,21,25],[1,12,15,16],[5,11,14,20],[8,17,19,23],[4,6,7,24]],
 [[3,13,22,24],[4,14,23,25],[7,12,19,20],[10,15,17,18],[1,8,9,21]],
 [[11,16,23,24],[3,12,14,18],[6,17,20,21],[2,9,10,22],[5,7,8,25]],
 [[4,9,11,12],[1,2,19,24],[7,16,18,22],[3,6,10,23]],
 [[5,15,21,24],[6,8,12,22],[2,11,13,17],[10,16,19,25]],
]
e = Counter(c for wk in W for b in wk for c in combinations(sorted(b), 2))
assert max(e.values()) == 1
for wk in W:
    p = [v for b in wk for v in b]; assert len(p) == len(set(p))
deg = Counter(v for wk in W for b in wk for v in b)
six = sorted(v for v in deg if deg[v] == 6)
print("blocks", sum(map(len, W)), "weeks", [len(w) for w in W], "counts", sorted(Counter(deg.values()).items()), "in six:", six)
print("six-bowlers meet in foursomes:", [(a, b) for a, b in combinations(six, 2) if e[(a, b)]])
print("weeks each six-bowler sits out:", {v: [t + 1 for t, wk in enumerate(W) if not any(v in b for b in wk)] for v in six})
