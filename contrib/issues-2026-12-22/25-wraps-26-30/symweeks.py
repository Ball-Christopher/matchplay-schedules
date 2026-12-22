"""Sort a one-meeting design into weeks that a symmetry of prime order q maps to each other, ready for symlanes.
usage: symweeks.py design.json q count secs seed out.in cap lanes EX [v]   a 32-bowler design has each matched pair deleted in turn
Fixed weeks never hold more than `cap` groups; EX = total weeks allowed one group more, taken in whole orbits of q weeks."""
import json, sys, random, time, collections, multiprocessing as mp
from pysat.solvers import Solver
from pysat.card import CardEnc
from pynauty import Graph, autgrp
from res32 import flat, delete
def autos(bl, v, q, lim=4000):
    n = v + len(bl); g = Graph(n, adjacency_dict={v + i: [p - 1 for p in b] for i, b in enumerate(bl)}, vertex_coloring=[set(range(v)), set(range(v, n))])
    gens = [tuple(h[:v]) for h in autgrp(g)[0]]; e = tuple(range(v)); S = {e}; st = [e]
    while st and len(S) < lim:
        a = st.pop()
        for h in gens:
            b = tuple(h[x] for x in a)
            if b not in S: S.add(b); st.append(b)
    def order(h):
        k = 1; x = h
        while x != e: x = tuple(h[y] for y in x); k += 1
        return k
    return [h for h in S if h != e and order(h) == q], len(S)
def solve(bl, v, R, n, cap, EX, sg, q, fw, fl, T, rng):
    nb = len(bl); ix = {tuple(sorted(b)): i for i, b in enumerate(bl)}; im = [ix[tuple(sorted(sg[p - 1] + 1 for p in b))] for b in bl]
    pw = list(range(R))
    for i in range(fw, R, q):
        for k in range(q): pw[i + k] = i + (k + 1) % q
    var = {}; top = 0; c = []
    for b in range(nb):
        for w in range(R):
            if (b, w) in var: continue
            top += 1; i, j = b, w
            while (i, j) not in var: var[i, j] = top; i, j = im[i], pw[j]
    def am(l, k=1):
        nonlocal top
        cc = collections.Counter(l); l2 = []
        for x, m in cc.items():
            if m == 1: l2.append(x)
            elif k == 1: c.append([-x])
            else:
                l2.append(x)
                for _ in range(m - 1): top += 1; c.append([-x, top]); c.append([x, -top]); l2.append(top)
        if len(l2) > k: e = CardEnc.atmost(l2, k, top_id=top, encoding=1); top = max(top, e.nv); c.extend(e.clauses)
    x = lambda b, w: var[b, w]
    for b in range(nb):
        if im[b] >= b: l = [x(b, w) for w in range(R)]; c.append(l); am(l)
    for p in range(1, v + 1):
        th = [b for b in range(nb) if p in bl[b]]
        for w in range(R): l = [x(b, w) for b in th]; c.append(l); am(l)
    ex = []; dbl = [b for b in range(nb) if len(bl[b]) == 2]
    for w in range(fw): am([x(b, w) for b in range(nb) if im[b] == b], fl); am([x(b, w) for b in range(nb) if im[b] != b], n - fl); am([x(b, w) for b in range(nb)], cap)
    for w in range(fw, R, q):
        if EX < q: am([x(b, w) for b in range(nb)], cap); continue
        top += 1; ex.append(top); y = top; am([x(b, w) for b in range(nb)] + [-y], cap + 1)
        for i in range(len(dbl)): c.append([-y] + [x(b, w) for b in dbl[:i] + dbl[i + 1:]])
    if EX >= q: am(ex, EX // q)
    M = list(range(1, top + 1)); rng.shuffle(M); M = [0] + M; sgn = [rng.choice((1, 1, 1, -1)) for _ in M]; c2 = [[(1 if l > 0 else -1) * sgn[abs(l)] * M[abs(l)] for l in k] for k in c]; rng.shuffle(c2)
    Q = mp.get_context('fork').Queue()
    def f(): s = Solver('cadical195', bootstrap_with=c2); z = s.solve(); Q.put(s.get_model() if z else False)
    p = mp.get_context('fork').Process(target=f); p.start()
    try: z = Q.get(timeout=T)
    except Exception: z = None
    p.kill(); p.join()
    if not z: return z
    z = set(z); return [[bl[b] for b in range(nb) if M[x(b, w)] * sgn[x(b, w)] in z] for w in range(R)], pw
if __name__ == '__main__':
    src, q, N, T, seed, out, cap, n, EX = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), sys.argv[6], int(sys.argv[7]), int(sys.argv[8]), int(sys.argv[9])
    rng = random.Random(seed); W0 = flat(json.load(open(src))); R = len(W0); base = [g for w in W0 for g in w]; v0 = max(map(max, base)); P = []
    for b in ([delete(base, g) for g in base if len(g) == 2] if v0 == 32 else [base]):
        v = max(map(max, b)); A, o = autos(b, v, q); P += [(b, v, h) for h in A]; print('group order', o, 'elements of order', q, len(A), 'fixing', sorted({sum(h[i] == i for i in range(v)) for h in A}), flush=True)
    t0 = time.time(); f = open(out, 'w'); k = 0; H = collections.defaultdict(collections.Counter)
    while P and k < N and time.time() - t0 < T:
        i = rng.randrange(len(P)); b, v, h = P[i]; fw = rng.choice([x for x in range(R % q, R + 1, q) if x < R]); fl = rng.choice([x for x in range(n % q, n + 1, q) if x < n]); r = solve(b, v, R, n, cap, EX, h, q, fw, fl, 10, rng)
        H[i, fw, fl]['timeout' if r is None else 'SAT' if r else 'UNSAT'] += 1
        if not r: continue
        k += 1; W, pw = r; f.write(f'{v} {R} {n} {q} {fl}\n' + ' '.join(map(str, h)) + '\n' + ' '.join(map(str, pw)) + '\n' + ''.join(f'{len(w)} ' + ' '.join(f'{len(g)} ' + ' '.join(map(str, g)) for g in w) + '\n' for w in W)); f.flush()
    t = collections.Counter()
    for (i, fw, fl), c in H.items():
        for s, m in c.items(): t[fw, fl, s] += m
    print(sorted(t.items())); print(k, 'sorted', f'{time.time()-t0:.0f}s')
