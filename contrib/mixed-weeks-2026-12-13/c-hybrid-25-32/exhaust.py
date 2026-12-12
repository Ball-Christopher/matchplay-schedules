"""Every design developed from full base-block orbits over an abelian group acting regularly (v=|G|), up to Aut(G),
then SAT for weeks on each. usage: exhaust.py v group a2 a3 a4 out [sat_timeout]   (group Z31, Z25, Z5xZ5)"""
import sys, itertools, json, time
argv = sys.argv; v = int(argv[1]); gs = [int(x) for x in argv[2].replace('Z', '').split('x')]; a3, a4 = int(argv[4]), int(argv[5]); out = argv[6]; tl = argv[7] if len(argv) > 7 else '60'
sys.argv = ['cyc.py', argv[1], argv[2], *argv[3:6], '0', '1', out, tl]; import multiprocessing as mp; mp.set_start_method("fork"); import cyc
els = cyc.els; ix = cyc.ix; n = v; assert len(els) == v
neg = lambda x: ix[tuple(-a % q for a, q in zip(els[x], gs))]
add = cyc.add; sub = lambda a, b: add[a][neg(b)]
D = [min(x, neg(x)) for x in range(v)]; reps = sorted(set(D) - {0}); bit = {r: 1 << i for i, r in enumerate(reps)}; full = (1 << len(reps)) - 1
def blocks(s):
    seen = set(); r = []
    for c in itertools.combinations(range(1, v), s - 1):
        b = (0,) + c; m = 0; ok = True
        for x, y in itertools.combinations(b, 2):
            k = bit[D[sub(x, y)]]
            if m & k: ok = False; break
            m |= k
        if not ok: continue
        cn = min(tuple(sorted(sub(x, y) for x in b)) for y in b)
        if cn not in seen: seen.add(cn); r.append((m, cn))
    return r
B = {3: blocks(3), 4: blocks(4)}; print({k: len(x) for k, x in B.items()})
by = {s: {} for s in B}
for s in B:
    for m, b in B[s]: by[s].setdefault(m & -m, []).append((m, b))
# automorphisms
if len(gs) == 1: auts = [[u * x % v for x in range(v)] for u in range(1, v) if __import__('math').gcd(u, v) == 1]
else:
    p = gs[0]; auts = [[ix[((a*x+b*y) % p, (c*x+d*y) % p)] for x, y in els] for a, b, c, d in itertools.product(range(p), repeat=4) if (a*d-b*c) % p]
canon = lambda b: min(tuple(sorted(sub(x, y) for x in b)) for y in b)
des = []
def rec(m, c3, c4, ch):
    if m == full: des.append(tuple(sorted(ch))); return
    low = ~m & full; low &= -low
    for s, c in ((3, c3), (4, c4)):
        if c:
            for k, b in by[s].get(low, []):
                if not k & m: rec(m | k, c3 - (s == 3), c4 - (s == 4), ch + [b])
rec(0, a3 // 3, a4 // 4, []); S = set(des); print('designs', len(S), flush=True); cls = []; rest = set(S)
while rest:
    d = min(rest); orb = {tuple(sorted(canon([f[x] for x in b]) for b in d)) for f in auts}; rest -= orb; cls.append(d)
print('classes', len(cls), flush=True); tally = {}; t0 = time.time()
for i, d in enumerate(cls):
    bl = [tuple(sorted(add[p][t] for p in b)) for b in d for t in range(v)]
    cl, x = cyc.resolve(bl); r = cyc.solve(cl); k = r if isinstance(r, (str, bool)) else 'SAT'; tally[k] = tally.get(k, 0) + 1
    if k == 'SAT':
        Q = set(r); R = a3 + a4; json.dump({'weeks': [[[p + 1 for p in bl[b]] for b in range(len(bl)) if x(b, w) in Q] for w in range(R)], 'base': d}, open(out, 'w')); print('FOUND', d); break
    if i % 20 == 0: print(i, tally, f'{time.time()-t0:.0f}s', flush=True)
print('end', tally)
