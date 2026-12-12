"""Set up and run qanneal. usage: qanneal.py binary v m f a2 a3 a4 out T0 T1 N secs seed mw week...
week = 1:blocks (a week developed into m copies) or m:blocks (a week fixed by the symmetry).
blocks: e.g. 3*7+4*1. In a fixed week: s = one block orbit of m blocks of size s; Fk = one fixed block holding k moving orbits and
j fixed points, written F<size>_<j>; e.g. F4_1 = {fixed point + orbit of 3}, F3_0 = an orbit of 3."""
import sys, json, itertools, random, subprocess
a = sys.argv; B = a[1]; v, m, f, a2, a3, a4 = map(int, a[2:8]); out = a[8]; par = a[9:15]; wk = a[15:]; rng = random.Random(int(par[4]))
c = (v - f) // m; assert c * m + f == v
g = lambda p: p if p >= c * m else p // m * m + (p + 1) % m
gp = lambda p, i: p if p >= c * m else p // m * m + (p % m + i) % m
pid = [[0] * v for _ in range(v)]; sz = []; done = set()
for x, y in itertools.combinations(range(v), 2):
    if (x, y) in done: continue
    O = {tuple(sorted((gp(x, i), gp(y, i)))) for i in range(m)}; done |= O
    for p, q in O: pid[p][q] = pid[q][p] = len(sz)
    sz.append(len(O))
po = [p // m if p < c * m else c + p - c * m for p in range(v)]; no = c + f
L = [f'{v} {m} {len(sz)} {no} {len(wk)}'] + [' '.join(map(str, r)) for r in pid] + [' '.join(map(str, sz)), ' '.join(map(str, po))]
for o in range(no):
    k = m if o < c else 1; L.append(f'{a2*k} {a3*k} {a4*k}')
H = []
for s in wk:
    d, b = s.split(':'); d = int(d); items = [x for t in b.split('+') for x in ([t.split('*')[0]] * int(t.split('*')[1]) if '*' in t else [t])]
    blk = [None] * v; n = 0
    if d == 1:
        ps = list(range(v)); rng.shuffle(ps)
        for s_ in items:
            for _ in range(int(s_)): blk[ps.pop()] = n
            n += 1
    else:
        orb = list(range(c)); rng.shuffle(orb); fx = list(range(c * m, v)); rng.shuffle(fx)
        for s_ in items:
            if s_[0] == 'F':
                z, j = map(int, s_[1:].split('_'))
                for _ in range(j): blk[fx.pop()] = n
                for _ in range((z - j) // m):
                    o = orb.pop()
                    for i in range(m): blk[o * m + i] = n
                n += 1
            else:
                for _ in range(int(s_)):
                    o = orb.pop(); r = rng.randrange(m)
                    for i in range(m): blk[o * m + (i + r) % m] = n + i
                n += m
    assert None not in blk, (s, blk)
    H.append(d); L.append(f'{m//d} {d} {n}'); L.append(' '.join(str(g(p) if d > 1 else p) for p in range(v))); L.append(' '.join(map(str, blk)))
r = subprocess.run([B] + par, input='\n'.join(L), stdout=subprocess.PIPE, text=True)
if r.returncode == 0:
    W = []
    for d, l in zip(H, r.stdout.strip().split('\n')):
        b = list(map(int, l.split())); G = [[p for p in range(v) if b[p] == k] for k in sorted(set(b))]
        for i in range(m // d): W.append([sorted(gp(p, i) + 1 for p in x) for x in G])
    C = {}
    for w in W:
        for x in w:
            for q in itertools.combinations(x, 2): C[q] = C.get(q, 0) + 1
    assert len(C) == v * (v - 1) // 2 and set(C.values()) == {1}; json.dump({'weeks': W}, open(out, 'w')); print('FOUND', out)
