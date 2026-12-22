"""Order two with seven fixed bowlers and three fixed weeks: each fixed bowler meets nobody else in those weeks, so the seven play among
themselves: a connected foursome and a trio each week. Lists all ways to score the 21 couples once with nights of 1, 2 and 3 each."""
import itertools
from collections import Counter
V = range(7)
def conn(b, h):
    r = {b[0]}
    for _ in range(3): r |= {x for e in h if set(e) & r for x in e}
    return r == set(b)
wk = []; idx = {e: i for i, e in enumerate(itertools.combinations(V, 2))}
def shapes(b):
    al = list(itertools.combinations(b, 2))
    for k in range(len(b) - 1, len(al) + 1):
        for h in itertools.combinations(al, k):
            if conn(b, h): yield sum(1 << idx[e] for e in h), Counter(x for e in h for x in e)
def parts(left):   # every split of the seven into connected components of 2-4
    if not left: yield []; return
    for k in (2, 3, 4):
        for r in itertools.combinations(left[1:], k - 1):
            b = (left[0],) + r; rest = tuple(x for x in left if x not in b)
            if len(rest) == 1: continue
            for p in parts(rest): yield [b] + p
for p in parts(tuple(V)):
    for c in itertools.product(*[list(shapes(b)) for b in p]):
        wk.append((sum(x[0] for x in c), tuple(sum((x[1] for x in c), Counter())[v] for v in V), sorted(map(len, p))))
full = (1 << 21) - 1; by = {}
for m, d, p in wk: by.setdefault((m, d), p)
n = ctl = 0; al = [(m, d) for m, d in by]; al = [x for x in al if bin(x[0]).count('1') >= 3]; print('week types', len(al)); top = max(bin(m).count('1') for m, _ in al)
from collections import defaultdict
first = [x for x in al if bin(x[0]).count('1') >= 7]
S = set(al); M = {m for m, _ in al}
for i, (a, da) in enumerate(first):
    if da != tuple(sorted(da)): continue      # rename the bowlers so that the first week's nights increase
    for b, db in al:
        if a & b: continue
        if full ^ a ^ b in M: ctl += 1
        if any(x == y for x, y in zip(da, db)): continue
        dc = tuple(6 - x - y for x, y in zip(da, db)); 
        if (full ^ a ^ b, dc) in S: n += 1
print('solutions', n, 'control: ignoring the low nights', ctl)
