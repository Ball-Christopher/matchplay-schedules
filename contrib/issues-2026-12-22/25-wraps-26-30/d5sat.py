"""Complete search attempt: 30 bowlers 1/2/8, 11 weeks, one 10-group week F and ten weeks of <= 9, D5 symmetry with three regular orbits of bowlers.
F is unique up to relabelling (README). Splits on how many fours tau keeps in A and B. usage: d5sat.py case secs seed   (case 0-5); 'control' relaxes nothing but
the couple count, see bottom"""
import sys, itertools, random, multiprocessing as mp, json, time
import ptwin
from pysat.card import CardEnc
CASES = [((0, 2, 6), (2, 2, 5), a, b) for a, b in ((0, 5), (2, 3), (4, 1))] + [((1, 0, 7), (1, 4, 4), a, b) for a, b in ((1, 4), (3, 2), (5, 0))]
# point = 10*orbit + element; D5 element r^i s^e -> i+5e, acting on the left
def gmul(a, b): i, e = a % 5, a // 5; j, f = b % 5, b // 5; return (i + (-j if e else j)) % 5 + 5 * (e ^ f)
L = lambda g: tuple(10 * (p // 10) + gmul(g, p % 10) for p in range(30))
rho, tau = L(1), L(5); gens = [rho, tau]; G = [L(g) for g in range(10)]
F0 = [(0, 5), (10, 15, 20, 25)]                      # {1,s} on orbit 0; {1,s} on orbits 1 and 2
F = {frozenset(g[p] for p in b) for b in F0 for g in G}; assert len(F) == 10
def run(cs, T, seed, extra=True):
    A, B, fa, fb = CASES[cs]; r = ptwin.build(30, {2: 1, 3: 2, 4: 8}, gens, [((tau,), A), ((tau,), B), (tuple(gens), (5, 0, 5))]); _, VV, cl = r
    n = max(abs(l) for c in cl for l in c); c = list(cl)
    for x, w, O in VV:
        if w == 2: c.append([x if all(frozenset(b) in F for b in O) else -x])
    for w, f in ((0, fa), (1, fb)):
        l = [x for x, wi, O in VV if wi == w and len(O) == 1 and len(next(iter(O))) == 4]
        e = CardEnc.equals(l, f, top_id=n, encoding=1); n = max(n, e.nv); c += e.clauses
    rng = random.Random(seed); pm = list(range(1, n + 1)); rng.shuffle(pm); M = [0] + pm; c = [[M[l] if l > 0 else -M[-l] for l in k] for k in c]; rng.shuffle(c)
    q = mp.get_context('fork').Queue(); p = mp.get_context('fork').Process(target=ptwin._run, args=(c, q)); t0 = time.time(); p.start()
    try: z = q.get(timeout=T)
    except Exception: z = None
    p.kill(); p.join(); print('case', CASES[cs], 'vars', len(VV), 'timeout' if z is None else 'UNSAT' if z is False else 'SAT', f'{time.time()-t0:.0f}s', flush=True)
    if z:
        z = set(z); W = []
        for wi in range(3):
            base = [b for x, w, O in VV if w == wi and M[x] in z for b in O]; W += sorted({tuple(sorted(tuple(sorted(g[p] + 1 for p in b)) for b in base)) for g in G})
        json.dump({'weeks': W, 'symmetry': 'D5'}, open(f'raw30_D5_{cs}.json', 'w'))
if __name__ == '__main__': run(int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]))
