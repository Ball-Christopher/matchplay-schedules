"""Quotient SAT. Group Z_m acts on bowlers (semiregular + f fixed points) and on weeks. One base week per week orbit;
a base week may be invariant under a subgroup of order d (then it has m/d copies). Every pair orbit covered once, every point-orbit gets the mix.
usage: twin.py v m f a2 a3 a4 seconds seed out spec...    spec d:g2,g3,g4 (shape of the week)"""
import sys, itertools, json, time, random, multiprocessing as mp
from pysat.solvers import Solver
from pysat.card import CardEnc
from pysat.pb import PBEnc
def build(v, m, f, A, specs, rng):
    c = (v - f) // m; assert c * m + f == v
    g = lambda p, i: p if p >= c * m else p // m * m + (p % m + i) % m
    orbp = lambda p: p // m if p < c * m else c + p - c * m
    porb = {}; sz = []
    for a, b in itertools.combinations(range(v), 2):
        if (a, b) in porb: continue
        S = {tuple(sorted((g(a, i), g(b, i)))) for i in range(m)}
        for q in S: porb[q] = len(sz)
        sz.append(len(S))
    K = len(sz); pid = [[porb.get((min(a, b), max(a, b))) for b in range(v)] for a in range(v)]
    top = 0; cl = []; cover = [[] for _ in sz]; deg = {}; VV = []
    for wi, (d, t) in enumerate(specs):
        step = m // d; cop = m // d; inc = [[] for _ in range(v)]; psz = {(p, s): [] for p in range(v) for s in (2, 3, 4)}; by = {2: [], 3: [], 4: []}
        for s in (2, 3, 4):
            if not t[s - 2]: continue
            seen = set()
            for bl in itertools.combinations(range(v), s):
                if bl in seen: continue
                O = {tuple(sorted(g(p, step * i) for p in bl)) for i in range(d)}; seen |= O
                pts = [p for b in O for p in b]
                if len(set(pts)) != len(pts): continue
                pc = {}
                for b in O:
                    for x, y in itertools.combinations(b, 2): k = pid[x][y]; pc[k] = pc.get(k, 0) + cop
                if any(n > sz[k] for k, n in pc.items()): continue
                if any(n != sz[k] for k, n in pc.items()): pass   # partial cover of an orbit, rest elsewhere
                top += 1; VV.append((top, wi, O)); by[s].append((top, len(O)))
                for p in pts: inc[p].append(top)
                for k, n in pc.items(): cover[k].append((top, n))
                for p in pts: psz[p, s].append(top)
        for p in range(v): cl.append(('eo', inc[p]))
        zz = {2: [], 3: [], 4: []}
        for p in range(v):
            o = orbp(p); n0 = p // m * m
            if p < c * m and p - n0 >= step: continue        # same size as its image under the week's own symmetry
            mult = (d if p < c * m else 1) * cop
            for s in (2, 3, 4):
                if not psz[p, s]: continue
                top += 1; cl.append(('or', top, psz[p, s])); deg.setdefault((o, s), []).append((top, mult)); zz[s].append((top, mult // cop))
        for s in (2, 3, 4): cl.append(('pb', zz[s], s * t[s - 2]))
    for k in range(K): cl.append(('pb', cover[k], sz[k]))
    for o in range(c + f):
        for s in (2, 3, 4): cl.append(('pb', deg.get((o, s), []), A[s] * (m if o < c else 1)))
    out = []; tp = top
    for x in cl:
        if x[0] == 'or': out += [[-x[1]] + x[2]] + [[x[1], -l] for l in x[2]]; continue
        L = x[1]; k = 1 if x[0] == 'eo' else x[2]
        if x[0] == 'pb':
            if not L:
                if k: return None
                continue
            w = {n for _, n in L}
            if len(w) == 1 and k % min(w) == 0: L = [l for l, _ in L]; k //= min(w)
            else:
                e = PBEnc.equals([l for l, _ in L], weights=[n for _, n in L], bound=k, top_id=tp); tp = max(tp, e.nv); out += e.clauses; continue
        if len(L) < k: return None
        if k == 0: out += [[-l] for l in L]; continue
        if k == 1:
            out.append(L)
            if len(L) < 6: out += [[-a, -b] for a, b in itertools.combinations(L, 2)]; continue
            e = CardEnc.atmost(L, 1, top_id=tp, encoding=1)
        else: e = CardEnc.equals(L, k, top_id=tp, encoding=1)
        tp = max(tp, e.nv); out += e.clauses
    return VV, out, g
def main():
    v, m, f, a2, a3, a4 = map(int, sys.argv[1:7]); T = float(sys.argv[7]); seed = int(sys.argv[8]); of = sys.argv[9]
    specs = [(int(s.split(':')[0]), tuple(map(int, s.split(':')[1].split(',')))) for s in sys.argv[10:]]
    for d, t in specs: assert 2*t[0]+3*t[1]+4*t[2] == v
    r = build(v, m, f, {2: a2, 3: a3, 4: a4}, specs, None)
    if r is None: print('INFEASIBLE by counting'); return
    VV, cl, g = r; rng = random.Random(seed); n = max(abs(l) for c in cl for l in c)
    pm = list(range(1, n + 1)); rng.shuffle(pm); mpv = [0] + pm
    cl = [[(1 if l > 0 else -1) * mpv[abs(l)] for l in c] for c in cl]; rng.shuffle(cl)
    print('vars', len(VV), 'clauses', len(cl), flush=True); q = mp.Queue(); t0 = time.time()
    def run():
        s = Solver('cadical195', bootstrap_with=cl); z = s.solve(); q.put(set(l for l in s.get_model() if l > 0) if z else False)
    p = mp.Process(target=run); p.start()
    try: z = q.get(timeout=T)
    except Exception: z = None
    p.kill(); p.join()
    if not z: print('UNSAT (exhaustive)' if z is False else 'timeout', f'{time.time()-t0:.0f}s'); return
    W = []
    for wi, (d, t) in enumerate(specs):
        base = [b for x, w, O in VV if w == wi and mpv[x] in z for b in O]
        for i in range(m // d): W.append([sorted(g(p_, i) + 1 for p_ in b) for b in base])
    json.dump({'weeks': W}, open(of, 'w')); print('FOUND', of, f'{time.time()-t0:.0f}s')
if __name__ == '__main__': mp.set_start_method('fork'); main()
