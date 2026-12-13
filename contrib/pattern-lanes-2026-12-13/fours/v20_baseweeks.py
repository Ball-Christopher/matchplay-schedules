"""Enumerate every base week on Z_5 x 4 layers whose Z_5-orbit is a clash-free 5-week
pattern containing every same-layer couple (8 pure difference classes, each once, and
22 different mixed differences).  Base weeks are listed up to translation of the whole
week (the block is the same) - first group always contains point (0,0).
Output: one JSON list per line."""
import sys, itertools, json
N = 5
def slot(p, q):
    i, b, j, c = p // N, p % N, q // N, q % N
    if i == j:
        d = (b - c) % N; return (i, i, min(d, N - d))
    return (i, j, (c - b) % N)
res = []
def rec(free, used, groups):
    if not free:
        res.append([list(g) for g in groups]); return
    p = free[0]
    for trip in itertools.combinations(free[1:], 3):
        g = (p,) + trip
        ss = [slot(a, b) for a, b in itertools.combinations(g, 2)]
        if len(set(ss)) < 6 or any(s in used for s in ss): continue
        npure = sum(1 for s in used | set(ss) if s[0] == s[1])
        left = len(free) // 4 - 1
        if npure + 6 * left < 8 and False: continue
        rec([q for q in free if q not in g], used | set(ss), groups + [g])
rec(list(range(20)), frozenset(), [])
full = [w for w in res if sum(1 for g in w for a, b in itertools.combinations(g, 2) if a // N == b // N) == 8]
print(len(res), len(full), file=sys.stderr)
# translation classes: keep those where shifting gives lexicographically smallest
seen = set(); outl = []
for w in full:
    forms = []
    for h in range(N):
        forms.append(tuple(sorted(tuple(sorted((p // N) * N + (p % N + h) % N for p in g)) for g in w)))
    c = min(forms)
    if c not in seen:
        seen.add(c); outl.append(c)
print(len(outl), file=sys.stderr)
json.dump(outl, open(sys.argv[1], "w"))
