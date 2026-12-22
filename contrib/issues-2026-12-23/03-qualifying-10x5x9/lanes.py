"""All lane layouts for the groups of a draw: choose, for each lane pair, one group per block with nobody twice.
Reads one SOL line, prints every layout as a SOL line (lane numbers arbitrary)."""
import sys
v = list(map(int, next(l for l in sys.stdin if l.startswith('SOL')).split()[2:])); B = 9
L = [v[50*b:50*b+50] for b in range(B)]
G = [[sum(1 << p for p in range(50) if L[b][p] == l) for l in range(10)] for b in range(B)]
cls = []                                  # lane classes: nine disjoint groups, one per block
def rec(b, used, pick):
    if b == B: cls.append((used, tuple(pick))); return
    for l in range(10):
        if not used & G[b][l]: rec(b+1, used | G[b][l], pick+[l])
rec(0, 0, [])
print(len(cls), 'possible lane classes', file=sys.stderr)
by = [[c for c in cls if c[1][0] == l] for l in range(10)]
sols = []
def cover(l, left, pick):                 # left: per block, groups not yet placed
    if l == 10: sols.append(list(pick)); return
    for c in by[l]:
        if all(left[b] >> c[1][b] & 1 for b in range(B)):
            cover(l+1, [left[b] & ~(1 << c[1][b]) for b in range(B)], pick+[c])
cover(0, [1023]*B, [])
print(len(sols), 'layouts', file=sys.stderr)
for i, s in enumerate(sols):
    lane = [[None]*50 for _ in range(B)]
    for l, c in enumerate(s):
        for b in range(B):
            for p in range(50):
                if G[b][c[1][b]] >> p & 1: lane[b][p] = l
    print('SOL', 'layout%d' % i, *[x for r in lane for x in r])
