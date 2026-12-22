"""Starting cases for inv.cpp: every way to begin a foursome set with a symmetry of order two, one from each class under
relabelling. usage: seeds.py bowlers fixed q target > file
Bowlers: swapped couples 0..n-1 are points (a,0),(a,1) numbered 2a, 2a+1; fixed bowlers 2n.. . q = foursomes aa'bb'."""
import sys, random
from pynauty import Graph, certificate
V, F, q, target = map(int, sys.argv[1:5]); rnd = random.Random(int(sys.argv[5]) if len(sys.argv) > 5 else 0); n = (V - F) // 2
sw = lambda p: p ^ 1 if p < 2 * n else p
img = lambda b: tuple(sorted(map(sw, b)))
items = {}
def orb(a, b):
    c = tuple(sorted((a, b))); return items.setdefault(min(c, img(c)), len(items))
for a in range(V):
    for b in range(a): orb(a, b)
def mask(b):
    m = 0
    for i, x in enumerate(b):
        for y in b[:i]:
            k = 1 << orb(x, y)
            m |= k
    return m
def cert(quads, dbl):
    B = [b for x in quads for b in {x, img(x)}]; D = [b for x in dbl for b in {x, img(x)}]
    N = V + n + len(B) + len(D); adj = {V + a: [2 * a, 2 * a + 1] for a in range(n)}
    for i, b in enumerate(B + D): adj[V + n + i] = list(b)
    col = [set(range(2 * n)), set(range(2 * n, V)), set(range(V, V + n)), set(range(V + n, V + n + len(B))), set(range(V + n + len(B), N))]
    return certificate(Graph(N, adjacency_dict=adj, vertex_coloring=[c for c in col if c]))
def matchings(p):
    if not p: yield []; return
    for i in range(1, len(p)):
        for r in matchings(p[1:i] + p[i + 1:]): yield [(p[0], p[i])] + r
# fixed structure: doubles among fixed bowlers, foursomes FFaa', foursomes aa'bb', doubles aa', moving doubles
f0 = 2 * n; Q = []; D = []; used = 0
if F >= 2: D.append((f0, f0 + 1))
if F == 4:
    D.append((f0 + 2, f0 + 3)); used = 4
    for a, (x, y) in enumerate([(0, 2), (1, 3), (0, 3), (1, 2)]): Q.append((2 * a, 2 * a + 1, f0 + x, f0 + y))
for i in range(q): a = used + 2 * i; Q.append((2 * a, 2 * a + 1, 2 * a + 2, 2 * a + 3))
m = used + 2 * q; assert m <= n and F in (0, 2, 4)
D += [(2 * a, 2 * a + 1) for a in range(m, n)]
starts = {}
for M in matchings(list(range(m))):
    d = D + [(2 * a, 2 * b) for a, b in M]; u = 0; ok = True   # moving doubles are (a,0)(b,0) after swapping names inside couples
    for b in Q + d:
        k = mask(b)
        if k & u: ok = False; break
        u |= k
    if ok: starts.setdefault(cert(Q, d), (Q, d, u))
S = list(starts.values()); print('starts', len(S), file=sys.stderr); ALL = (1 << len(items)) - 1
# free foursome orbits: four different couples, or one fixed bowler and three different couples
import itertools
opts = {}
for s in itertools.combinations(range(n), 4):
    for t in itertools.product((0, 1), repeat=3):
        b = tuple(2 * a + x for a, x in zip(s, (0,) + t)); opts[b] = mask(b)
for s in itertools.combinations(range(n), 3):
    for t in itertools.product((0, 1), repeat=2):
        for x in range(F): b = tuple(2 * a + y for a, y in zip(s, (0,) + t)) + (f0 + x,); opts[b] = mask(b)
S = [(Q, d, u, [(b, k) for b, k in opts.items() if not k & u]) for Q, d, u in S]; depth = 0
while S and len(S) < target:
    T = {}
    for Q, d, u, L in S:
        cnt = [0] * len(items)
        for b, k in L:
            for i, x in enumerate(b):
                for y in b[:i]: cnt[orb(x, y)] += 1
        free = [i for i in range(len(items)) if not u >> i & 1]
        if not free: T.setdefault(cert(Q, d), (Q, d, u, [])); continue
        lo = min(cnt[i] for i in free); it = rnd.choice([i for i in free if cnt[i] == lo]) if len(sys.argv) > 5 else min(i for i in free if cnt[i] == lo)
        for b, k in L:
            if k >> it & 1:
                c = cert(Q + [b], d)
                if c not in T: T[c] = (Q + [b], d, u | k, L)
    if all(x[2] == ALL for x in T.values()) and T: S = list(T.values()); break
    S = [(Q, d, u, [(b, k) for b, k in L if not k & u]) for Q, d, u, L in T.values()]; depth += 1
    print('depth', depth, 'cases', len(S), file=sys.stderr)
print(V, F, len(S))
for Q, d, u, L in S: print(len(Q), *[x for b in Q for x in b], len(d), *[x for b in d for x in b])
