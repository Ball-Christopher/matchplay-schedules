"""Symmetries for 9 pairs x K: Z3xZ3 or Z9 moving bowlers (K layers) and lane pairs together, blocks = f fixed + orbits,
optionally with an involution x -> -x or x -> x that permutes layers. usage: ab.py K B"""
import sys
from itertools import product
K, B = int(sys.argv[1]), int(sys.argv[2])
Z33 = [(a, b) for a in range(3) for b in range(3)]
def z33(i, d): a, b = Z33[i]; return ((a+d[0]) % 3)*3+(b+d[1]) % 3
neg33 = [((-a) % 3)*3+(-b) % 3 for a, b in Z33]; neg9 = [(-x) % 9 for x in range(9)]
trip = [lambda x, d: (x+d[0]) % 3, lambda x, d: (x+d[1]) % 3, lambda x, d: (x+d[0]+d[1]) % 3, lambda x, d: (x+d[0]-d[1]) % 3]
def out(nm, gens):
    print('case', nm, len(gens))
    for g in gens:
        for r in g: print(*r)
def perms():
    yield 'n', None
    for k in range(K//2+1):
        p = list(range(K))
        for i in range(k): p[2*i], p[2*i+1] = 2*i+1, 2*i
        yield 's%d' % k, p
# Z3xZ3: nine-orbits, and three-orbits with each of the four kernels
for n9 in range(B//9+1):
    for n3 in range((B-9*n9)//3+1):
        f = B-9*n9-3*n3
        for ks in ([()] if n3 == 0 else [t for t in product(range(4), repeat=n3) if list(t) == sorted(t) and t[0] == 0 and (len(set(t)) < 2 or 1 in t)]):
            base = []
            for d in ((1, 0), (0, 1)):
                w = [9*o+z33(i, d) for o in range(n9) for i in range(9)] + [9*n9+3*j+trip[k](x, d) for j, k in enumerate(ks) for x in range(3)] + list(range(9*n9+3*n3, B))
                base.append(([9*l+z33(i, d) for l in range(K) for i in range(9)], [z33(i, d) for i in range(9)], w))
            nb = [9*o+neg33[i] for o in range(n9) for i in range(9)] + [9*n9+3*j+(-x) % 3 for j in range(n3) for x in range(3)]
            for nm, p in perms():
                for sw in ([0] if p is None else range(f//2+1)):
                    fx = list(range(B-f, B))
                    for i in range(sw): fx[2*i], fx[2*i+1] = fx[2*i+1], fx[2*i]
                    ex = [] if p is None else [([9*p[l]+neg33[i] for l in range(K) for i in range(9)], neg33, nb+fx)]
                    out(f'z33:{n9}x9+{n3}x3{"".join(map(str,ks))}+{f}/{nm}/{sw}', base+ex)
for n9 in range(B//9+1):
    for n3 in range((B-9*n9)//3+1):
        f = B-9*n9-3*n3
        w = [9*o+(x+1) % 9 for o in range(n9) for x in range(9)]+[9*n9+3*j+(x+1) % 3 for j in range(n3) for x in range(3)]+list(range(B-f, B))
        base = ([9*l+(x+1) % 9 for l in range(K) for x in range(9)], [(x+1) % 9 for x in range(9)], w)
        nb = [9*o+(-x) % 9 for o in range(n9) for x in range(9)]+[9*n9+3*j+(-x) % 3 for j in range(n3) for x in range(3)]
        for nm, p in perms():
            if p is None: continue
            for sw in range(f//2+1):
                fx = list(range(B-f, B))
                for i in range(sw): fx[2*i], fx[2*i+1] = fx[2*i+1], fx[2*i]
                out(f'd9:{n9}x9+{n3}x3+{f}/{nm}/{sw}', [base, ([9*p[l]+(-x) % 9 for l in range(K) for x in range(9)], neg9, nb+fx)])
