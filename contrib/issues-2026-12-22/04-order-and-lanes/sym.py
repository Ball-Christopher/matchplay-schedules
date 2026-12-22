"""sym.py FILE.json OUTNAME [order] : write in/OUTNAME.txt (same groups, lanes re-laid to follow a symmetry unless they do already) and in/OUTNAME.sym"""
import sys, json, random, pynauty, itertools
from pathlib import Path
from collections import Counter
import prep, aut
from measure import measure
def comp(a, b): return tuple(a[x] for x in b)
def order(p):
    q = p; n = 1; e = tuple(range(len(p)))
    while q != e: q = comp(p, q); n += 1
    return n
def cycles(p):
    s = set(); o = []
    for x in range(len(p)):
        if x not in s:
            c = [x]; s.add(x); y = p[x]
            while y != x: c.append(y); s.add(y); y = p[y]
            o.append(c)
    return o
def main(path, name, want=None, seed=0, vacp=None):
    d = json.loads(Path(path).read_text()); v, k = d['players'], d['group']; n = v // k; W = [[tuple(x - 1 for x in w[l * k:l * k + k]) for l in range(n)] for w in d['weeks']]; r = len(W)
    full = dict(d); full.pop('vacant', None); g = pynauty.autgrp(aut.G(full))[0]; gens = [tuple(x[:v]) for x in g]; rng = random.Random(seed)
    # random elements of the group, powers of them with the wanted order
    pool = {}; cur = tuple(range(v))
    for _ in range(3000 if len(gens) > 1 else 60):
        cur = comp(rng.choice(gens), cur); m = order(cur)
        for dv in range(1, m):
            if m % dv == 0:
                q = tuple(range(v))
                for _ in range(dv): q = comp(cur, q)
                pool.setdefault((order(q), tuple(sorted(Counter(len(c) for c in cycles(q)).items()))), q)
    for key in sorted(pool): print('  available', key)
    out = []
    for key in sorted(pool, key=lambda z: -z[0]):
        m = key[0]; ph = pool[key]
        if want and m != want: continue
        sets = [frozenset(frozenset(q) for q in w) for w in W]; wp = [sets.index(frozenset(frozenset(ph[x] for x in q) for q in w)) for w in W]
        # lane rotation: cycle type must fit the group cycles of every week's stabiliser; try all cycle types with lengths dividing m
        def types(rem, mx):
            if rem == 0: yield (); return
            for c in range(min(mx, rem), 0, -1):
                if m % c == 0:
                    for t in types(rem - c, c): yield (c,) + t
        for ty in types(n, m):
            if len(set(ty)) == 1 and ty[0] == 1: continue
            ps = []; a = 0
            for c in ty: ps += [a + (i + 1) % c for i in range(c)]; a += c
            new = [None] * r; ok = True
            for cyc in cycles(wp):
                w = cyc[0]; s = len(cyc); fs = ph; ls = ps
                for _ in range(s - 1): fs = comp(ph, fs); ls = [ps[x] for x in ls]
                gi = {frozenset(q): i for i, q in enumerate(W[w])}; gp = [gi[frozenset(fs[x] for x in q)] for q in W[w]]
                cg, cl = sorted(cycles(gp), key=len), sorted(cycles(ls), key=len)
                if [len(c) for c in cg] != [len(c) for c in cl]: ok = False; break
                L = {}
                for A, B in zip(cg, cl):
                    for x, y in zip(A, B): L[x] = y
                rows = [None] * n
                for i, l in L.items(): rows[l] = W[w][i]
                for x in cyc:
                    new[x] = rows; nx = [None] * n
                    for l in range(n): nx[ps[l]] = tuple(ph[y] for y in rows[l])
                    rows = nx
            if ok:
                out.append((m, ty)); nm = f'{name}s{m}' + ('' if ty == (m,) * (n // m) + (1,) * (n % m) else '_' + '-'.join(map(str, ty)))
                nd = dict(d); nd['weeks'] = [[x + 1 for q in w for x in q] for w in new]; prep.prep(nd, f'in/{nm}.txt', measure(d))
                open(f'in/{nm}.sym', 'w').write(f"{m}\n{' '.join(map(str, ph))}\n{' '.join(map(str, ps))}\n"); print('  wrote', nm)
if __name__ == '__main__':
    for a in sys.argv[1:]: print(a); main(f'../../../{a}.json', a.replace('way/v', 'w'))
