"""Symmetry groups acting regularly on the M lane pairs (cyclic or not) and on K layers of M bowlers; block orbits are cosets of
subgroups (up to conjugacy). usage: cay.py K B GROUP   GROUP: d5 z10 s3 z6 z4z2 q8 d4 z222 z33 z9"""
import sys
from itertools import product, combinations, combinations_with_replacement
K, B, name = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
def prod(ns): E = list(product(*map(range, ns))); return E, lambda a, b: tuple((x+y) % n for x, y, n in zip(a, b, ns))
def dih(n): return [(r, s) for r in range(n) for s in range(2)], lambda a, b: ((a[0]+(-b[0] if a[1] else b[0])) % n, a[1]^b[1])
def quat():   # x^a y^b, x^4=1, y^2=x^2, yx=x^-1 y
    return [(a, b) for a in range(4) for b in range(2)], lambda p, q: ((p[0]+(-q[0] if p[1] else q[0])+(2 if p[1] and q[1] else 0)) % 4, p[1]^q[1])
E, mul = {'d5': dih(5), 's3': dih(3), 'd4': dih(4), 'q8': quat(), 'z10': prod([10]), 'z6': prod([6]), 'z4z2': prod([4, 2]), 'z222': prod([2, 2, 2]), 'z33': prod([3, 3]), 'z9': prod([9]), 'z8': prod([8])}[name]
ix = {e: i for i, e in enumerate(E)}; M = len(E); T = [[ix[mul(a, b)] for b in E] for a in E]; e0 = next(i for i in range(M) if all(T[i][j] == j for j in range(M)))
inv = [next(j for j in range(M) if T[i][j] == e0) for i in range(M)]
def gen(S):
    H = {e0}|set(S)
    while True:
        N = H|{T[a][b] for a in H for b in H}
        if N == H: return frozenset(H)
        H = N
subs = {gen(c) for r in range(4) for c in combinations(range(M), r)}
reps = []
for H in sorted(subs, key=lambda h: (len(h), sorted(h))):
    if not any(frozenset(T[T[g][h]][inv[g]] for h in H) in reps for g in range(M)): reps.append(H)
act = []
for H in reps:
    cos = []; 
    for g in range(M):
        c = frozenset(T[g][h] for h in H)
        if c not in cos: cos.append(c)
    act.append([[cos.index(frozenset(T[g][x] for x in c)) for c in cos] for g in range(M)])
def multisets(i, left):
    if left == 0: yield (); return
    if i == len(reps): return
    d = M//len(reps[i])
    for a in range(left//d, -1, -1):
        for r in multisets(i+1, left-a*d): yield ((i, a),)*(a > 0)+r
gens = [g for g in range(M) if g != e0]
g1 = next((c for r in range(1, 4) for c in combinations(gens, r) if len(gen(c)) == M))
for ms in multisets(0, B):
    print('case', name+':'+'+'.join(f'{a}x{M//len(reps[i])}h{i}' for i, a in ms), len(g1))
    for g in g1:
        print(*[l*M+T[g][x] for l in range(K) for x in range(M)]); print(*T[g])
        o, at = [], 0
        for i, a in ms:
            for _ in range(a): o += [at+y for y in act[i][g]]; at += M//len(reps[i])
        print(*o)
