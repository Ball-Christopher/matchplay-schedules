"""Control for pt.cpp's counts (density=1): 15 bowlers in five weeks on four lane pairs have 24^5 lane layouts, few enough to count by cost exactly. usage: brute.py ../../../hybrid/files/v15_0-1-4_mixed.json small.txt   -> prints ln(number) by cost and writes the season text"""
import sys, json, itertools, math, numpy as np
d = json.load(open(sys.argv[1])); W = [[[p - 1 for p in g] for g in w] for w in d['weeks']]; v = d['players']
with open(sys.argv[2], 'w') as f:
    print(v, 4, 5, file=f)
    for w in W: print(4, *[y for g in w for y in [len(g)] + g], file=f)
P = list(itertools.permutations(range(4))); pen = np.array([1, 0, 0, 1, 3, 6]); one = []
for w in W:
    a = np.zeros((24, v, 4), np.int8)
    for k, q in enumerate(P):
        for g, l in zip(w, q): a[k, g, l] = 1
    one.append(a)
from collections import Counter
C = Counter(); first = one[0][0]
for i in range(24):
    for j in range(24):
        s = (first + one[1][i] + one[2][j])[None, None] + one[3][:, None] + one[4][None, :]; e = pen[s].sum((2, 3))
        for x, k in zip(*np.unique(e, return_counts=True)): C[int(x)] += int(k) * 24
print('exact ln:', ' '.join(f'{x}:{math.log(k):.2f}' for x, k in sorted(C.items())[:15]), 'total', math.log(sum(C.values())))
