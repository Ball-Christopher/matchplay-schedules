# Copy of ../../mixed-weeks-2026-12-13/c-hybrid-25-32/ptwin.py with its own weighted-sum encoding.
"""Quotient SAT for any permutation group. ptwin.solve(v, A, gens, specs, T, seed): specs = [(H_gens, (n2,n3,n4))], one base week per
orbit of weeks, invariant under H. Returns (status, weeks)."""
import itertools, random, time, multiprocessing as mp
from pysat.solvers import Solver
from pysat.card import CardEnc
def pbeq(L, k, tp):
    """clauses for sum(w*l) == k (own running-total encoding; pysat's PBEnc is broken in the current release)"""
    out = []; prev = {0: None}; rest = sum(w for _, w in L)      # prev: reachable total -> variable (None = always true)
    for l, w in L:
        rest -= w; cur = {}
        def var(t):
            nonlocal tp
            if t not in cur: tp += 1; cur[t] = tp
            return cur[t]
        for t, x in prev.items():
            px = [] if x is None else [-x]
            out.append(px + [l, var(t)] if t + rest >= k else px + [l])
            out.append(px + [-l, var(t + w)] if t + w <= k and t + w + rest >= k else px + [-l])
        prev = cur
    return out, tp
def close(gens, v):
    e = tuple(range(v)); S = {e}; st = [e]
    while st:
        a = st.pop()
        for g in gens:
            b = tuple(g[x] for x in a)
            if b not in S: S.add(b); st.append(b)
    return sorted(S)
def build(v, A, gens, specs):
    G = close(gens, v); pid = [[None] * v for _ in range(v)]; sz = []; po = [None] * v; ps = []
    for p in range(v):
        if po[p] is None:
            O = {g[p] for g in G}; ps.append(len(O))
            for q in O: po[q] = len(ps) - 1
    for a, b in itertools.combinations(range(v), 2):
        if pid[a][b] is None:
            O = {tuple(sorted((g[a], g[b]))) for g in G}
            for x, y in O: pid[x][y] = pid[y][x] = len(sz)
            sz.append(len(O))
    top = 0; cons = []; cover = [[] for _ in sz]; deg = {}; VV = []
    for wi, (Hg, t) in enumerate(specs):
        H = close(Hg, v); cop = len(G) // len(H); inc = [[] for _ in range(v)]; psz = {}
        rp = {}
        for p in range(v): rp.setdefault(min(h[p] for h in H), []).append(p)
        for s in (2, 3, 4):
            if not t[s - 2]: continue
            seen = set()
            for bl in itertools.combinations(range(v), s):
                if bl in seen: continue
                O = {tuple(sorted(h[p] for p in bl)) for h in H}
                if len(O) > 1: seen |= O
                pts = [p for b in O for p in b]
                if len(set(pts)) != len(pts): continue
                pc = {}
                for b in O:
                    for x, y in itertools.combinations(b, 2): k = pid[x][y]; pc[k] = pc.get(k, 0) + cop
                if any(n > sz[k] for k, n in pc.items()): continue
                top += 1; VV.append((top, wi, O))
                for p in pts:
                    if p in rp: inc[p].append(top); psz.setdefault((p, s), []).append(top)
                for k, n in pc.items(): cover[k].append((top, n))
        zz = {2: [], 3: [], 4: []}
        for p, orb in rp.items():
            cons.append(('pb', [(l, 1) for l in inc[p]], 1))
            for s in (2, 3, 4):
                if (p, s) in psz:
                    top += 1; cons.append(('or', top, psz[p, s])); zz[s].append((top, len(orb)))
                    # points of one H-orbit lie in one G-orbit
                    deg.setdefault((po[p], s), []).append((top, len(orb) * cop))
        for s in (2, 3, 4): cons.append(('pb', zz[s], s * t[s - 2]))
    for k in range(len(sz)): cons.append(('pb', cover[k], sz[k]))
    for o in range(len(ps)):
        for s in (2, 3, 4): cons.append(('pb', deg.get((o, s), []), A[s] * ps[o]))
    out = []; tp = top
    for x in cons:
        if x[0] == 'or': out += [[-x[1]] + x[2]] + [[x[1], -l] for l in x[2]]; continue
        L, k = x[1], x[2]
        if not L:
            if k: return None
            continue
        w = {n for _, n in L}
        if len(w) > 1:
            # units only matter up to gcd
            import math; q = math.gcd(*w)
            if k % q: return None
            c, tp = pbeq([(l, n // q) for l, n in L], k // q, tp); out += c; continue
        q = w.pop()
        if k % q: return None
        k //= q; L = [l for l, _ in L]
        if len(L) < k: return None
        if k == 0: out += [[-l] for l in L]; continue
        if k == 1 :
            out.append(L)
            if len(L) < 6: out += [[-a, -b] for a, b in itertools.combinations(L, 2)]; continue
            e = CardEnc.atmost(L, 1, top_id=tp, encoding=1)
        else: e = CardEnc.equals(L, k, top_id=tp, encoding=1)
        tp = max(tp, e.nv); out += e.clauses
    return G, VV, out
def _run(cl, q):
    s = Solver('cadical195', bootstrap_with=cl); z = s.solve(); q.put([l for l in s.get_model() if l > 0] if z else False)
def solve(v, A, gens, specs, T=60, seed=0):
    r = build(v, A, gens, specs)
    if r is None: return 'COUNT', None
    G, VV, cl = r; n = max(abs(l) for c in cl for l in c); pm = list(range(1, n + 1)); rng = random.Random(seed)
    if seed: rng.shuffle(pm)
    M = [0] + pm; cl = [[M[l] if l > 0 else -M[-l] for l in c] for c in cl]
    if seed: rng.shuffle(cl)
    c = mp.get_context('fork'); q = c.Queue(); p = c.Process(target=_run, args=(cl, q)); t0 = time.time(); p.start()
    try: z = q.get(timeout=T)
    except Exception: z = None
    p.kill(); p.join()
    if z is None: return 'timeout', None
    if z is False: return f'UNSAT {time.time()-t0:.0f}s', None
    z = set(z); W = []
    for wi in range(len(specs)):
        base = [b for x, w, O in VV if w == wi and M[x] in z for b in O]
        W += sorted({tuple(sorted(tuple(sorted(g[p] + 1 for p in b)) for b in base)) for g in G})
    return 'SAT', [[list(b) for b in w] for w in W]
