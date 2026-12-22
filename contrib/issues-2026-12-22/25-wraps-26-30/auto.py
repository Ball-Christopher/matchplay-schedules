"""Copy of ../../mixed-weeks-2026-12-13/c-hybrid-25-32/auto.py with env CAP (groups per week), EXTRA (wraps allowed) and more groups.
Sweep symmetry assumptions: every action of a small group on bowlers (sum of coset actions) and on weeks, filtered by
fixed-point rules for elements of order 3, each settled by quotient SAT (UNSAT = exhaustive, COUNT = ruled out by counting).
usage: auto.py v a2 a3 a4 group timeout out [order3 rule: f1,f2..:fixedweeks1,..]"""
import sys, os, json, itertools, collections, time
from ptwin import solve, close, build
from pysat.solvers import Solver
mul = lambda a, b: tuple(a[x] for x in b)
def inv(a):
    r = [0] * len(a)
    for i, x in enumerate(a): r[x] = i
    return tuple(r)
def cyc(n, *cs):
    p = list(range(n))
    for c in cs:
        for i, x in enumerate(c): p[x] = c[(i + 1) % len(c)]
    return tuple(p)
GR = {'Z2': [cyc(2, (0, 1))], 'Z3': [cyc(3, (0, 1, 2))], 'Z4': [cyc(4, (0, 1, 2, 3))], 'V4': [cyc(4, (0, 1)), cyc(4, (2, 3))],
      'Z6': [cyc(5, (0, 1, 2), (3, 4))], 'S3': [cyc(3, (0, 1, 2)), cyc(3, (0, 1))], 'Z8': [cyc(8, tuple(range(8)))],
      'Z4xZ2': [cyc(6, (0, 1, 2, 3)), cyc(6, (4, 5))], 'Z2^3': [cyc(6, (0, 1)), cyc(6, (2, 3)), cyc(6, (4, 5))],
      'D4': [cyc(4, (0, 1, 2, 3)), cyc(4, (0, 2))], 'Q8': [cyc(8, (0, 1, 2, 3), (4, 5, 6, 7)), cyc(8, (0, 4, 2, 6), (1, 7, 3, 5))],
      'A4': [cyc(4, (0, 1, 2)), cyc(4, (0, 1), (2, 3))], 'Z12': [cyc(7, (0, 1, 2), (3, 4, 5, 6))], 'D6': [cyc(5, (0, 1, 2)), cyc(5, (0, 1)), cyc(5, (3, 4))],
      'Z6xZ2': [cyc(7, (0, 1, 2)), cyc(7, (3, 4)), cyc(7, (5, 6))], 'Dic3': [cyc(7, (0, 1, 2)), cyc(7, (0, 1), (3, 4, 5, 6))],
      'S4': [cyc(4, (0, 1, 2, 3)), cyc(4, (0, 1))], 'Z3^2': [cyc(6, (0, 1, 2)), cyc(6, (3, 4, 5))], 'Z5': [cyc(5, (0, 1, 2, 3, 4))],
      'D5': [cyc(5, (0, 1, 2, 3, 4)), cyc(5, (1, 4), (2, 3))], 'Z10': [cyc(7, (0, 1, 2, 3, 4), (5, 6))], 'F20': [cyc(5, (0, 1, 2, 3, 4)), cyc(5, (1, 2, 4, 3))],
      'Z9': [cyc(9, tuple(range(9)))], 'Z15': [cyc(8, (0, 1, 2, 3, 4), (5, 6, 7))]}
CAP = int(os.environ.get('CAP', 99))        # most groups in a week
EXTRA = int(os.environ.get('EXTRA', 0))     # total number of groups over CAP allowed in the season (wrapped lanes)
def week_ok(v, G, H, t):
    """is there one H-invariant week of shape t with no pair orbit over-used?"""
    cop = len(G) // len(H); osz = {}; rp = sorted({min(h[p] for h in H) for p in range(v)}); ol = {p: len({h[p] for h in H}) for p in rp}
    def so(x, y):
        k = (x, y)
        if k not in osz:
            O = {tuple(sorted((g[x], g[y]))) for g in G}
            for q in O: osz[q] = (min(O), len(O))
        return osz[k]
    inc = {p: {2: [], 3: [], 4: []} for p in rp}; n = 0; rs = set(rp)
    for s in (2, 3, 4):
        if not t[s - 2]: continue
        seen = set()
        for bl in itertools.combinations(range(v), s):
            if bl in seen: continue
            O = {tuple(sorted(h[p] for p in bl)) for h in H}
            if len(O) > 1: seen |= O
            if len({p for b in O for p in b}) != s * len(O): continue
            pc = collections.Counter()
            for b in O:
                for q in itertools.combinations(b, 2): pc[so(*q)] += cop
            if any(c > k[1] for k, c in pc.items()): continue
            n += 1
            for b in O:
                for p in b:
                    if p in rs: inc[p][s].append(n)
    # sizes per point orbit: can the invariant week seat everyone? (relaxed: size totals by orbit only, then SAT)
    if any(not any(inc[p].values()) for p in rp): return False
    S = {(0, 0)}
    for p in rp:
        S = {(a + ol[p] * (s == 3), b + ol[p] * (s == 4)) for a, b in S for s in (2, 3, 4) if inc[p][s]}
    if (3 * t[1], 4 * t[2]) not in S: return False
    sv = Solver('cadical195')
    for p in rp:
        l = inc[p][2] + inc[p][3] + inc[p][4]; sv.add_clause(l)
        if len(l) < 400:
            for a, b in itertools.combinations(l, 2): sv.add_clause([-a, -b])
    return bool(sv.solve())
def run(v, A, name, T, out, rule):
    gens = GR[name]; G = close(gens, len(gens[0])); R = sum(A.values()); e = G[0] if G[0] == tuple(range(len(G[0]))) else tuple(range(len(G[0])))
    subs = {frozenset([e])}
    for k in (1, 2, 3):
        if k == 3 and name not in ('Z2^3', 'D6', 'Z6xZ2'): continue
        for c in itertools.combinations(G, k): subs.add(frozenset(close(list(c), len(e))))
    cls = []; seen = set()
    for H in sorted(subs, key=lambda H: (len(H), sorted(H))):
        if H in seen: continue
        for g in G: gi = inv(g); seen.add(frozenset(mul(mul(g, h), gi) for h in H))
        cls.append(H)
    def coset(H):
        cs = []; idx = {}
        for g in G:
            if g in idx: continue
            c = [mul(g, h) for h in H]
            for x in c: idx[x] = len(cs)
            cs.append(g)
        return lambda g: [idx[mul(g, r)] for r in cs], len(cs)
    act = [coset(H) for H in cls]; order = lambda g: next(k for k in range(1, 99) if pw(g, k) == e)
    def pw(g, k):
        r = e
        for _ in range(k): r = mul(r, g)
        return r
    fix = lambda g: [sum(x == i for i, x in enumerate(a(g))) for a, n in act]
    th = [fix(g) for g in G if order(g) == int(os.environ.get('ORD', 3))]
    shapes = [(a, b, c) for a in range(v // 2 + 1) for b in range(v // 3 + 1) for c in range(v // 4 + 1) if 2 * a + 3 * b + 4 * c == v and all(A[s] or not n for s, n in zip((2, 3, 4), (a, b, c))) and a + b + c - CAP <= min(EXTRA, a // 2)]
    if os.environ.get('SHAPES'): shapes = [t for t in shapes if ' '.join(map(str, t)) in os.environ['SHAPES'].split(',')]
    tot = tuple(v * A[s] // s for s in (2, 3, 4))
    def parts(total, sizes):
        def rec(i, left):
            if i == len(sizes):
                if left == 0: yield ()
                return
            for k in range(left // sizes[i] + 1):
                for r in rec(i + 1, left - k * sizes[i]): yield (k,) + r
        return rec(0, total)
    sz = [n for _, n in act]; stab_core = lambda ks: len({tuple(tuple(act[i][0](g)) for i, k in enumerate(ks) if k) for g in G}) == len(G)
    PT = [k for k in parts(v, sz) if stab_core(k) and all((not rule) or sum(a * b for a, b in zip(k, f)) in rule for f in th)]
    WK = []
    for k in parts(R, sz):
        items = [(i) for i, n in enumerate(k) for _ in range(n)]
        opts = [list(itertools.combinations_with_replacement(shapes, n)) for n in k]
        for ch in itertools.product(*opts):
            t = [0, 0, 0]
            for i, c in enumerate(ch):
                for s in c:
                    for j in range(3): t[j] += s[j] * sz[i]
            if tuple(t) == tot and sum(max(0, sum(s) - CAP) * sz[i] for i, c in enumerate(ch) for s in c) <= EXTRA: WK.append((k, [(i, s) for i, c in enumerate(ch) for s in c]))
    cfg = [(p, w) for p in PT for w in WK if all((not rule) or sum(a * b for a, b in zip(w[0], f)) in rule[sum(a * b for a, b in zip(p, f))] for f in th)]
    cfg.sort(key=lambda c: -sum(c[0][i] * (len(G) // 1 == sz[i]) for i in range(len(sz))))
    print(name, 'order', len(G), 'subgroup orders', [len(H) for H in cls], 'configs', len(cfg), flush=True); tally = collections.Counter(); t0 = time.time(); okc = {}
    for n, (p, (k, wk)) in enumerate(cfg):
        def perm(g):
            r = []; b = 0
            for i, c in enumerate(p):
                a = act[i][0](g)
                for _ in range(c): r += [b + x for x in a]; b += len(a)
            return tuple(r)
        ok = True
        for i, s in wk:
            if (p, i, s) not in okc: okc[p, i, s] = week_ok(v, [perm(g) for g in G], [perm(h) for h in cls[i]], s)
            if not okc[p, i, s]: ok = False; break
        if not ok: tally['noweek'] += 1; continue
        st, W = solve(v, A, [perm(g) for g in gens], [([perm(h) for h in cls[i]], s) for i, s in wk], T)
        tally[st.split()[0]] += 1
        if st == 'timeout' or W or n % 25 == 0: print(n, 'points', p, 'weeks', [(len(cls[i]), s) for i, s in wk], st, dict(tally), f'{time.time()-t0:.0f}s', flush=True)
        if W: json.dump({'weeks': W, 'group': name}, open(out, 'w')); print('FOUND', out)
        if W and not os.environ.get('MANY'): return True
        if W: os.rename(out, out.replace('.json', f'_{name}_{n}.json'))
    print(name, 'end', dict(tally), f'{time.time()-t0:.0f}s', flush=True)
if __name__ == '__main__':
    v, a, b, c = map(int, sys.argv[1:5]); T = float(sys.argv[6]); rule = {}
    if len(sys.argv) > 8:
        for x in sys.argv[8].split(';'): f, w = x.split(':'); rule[int(f)] = set(map(int, w.split(',')))
    for g in sys.argv[5].split(','):
        if run(v, {2: a, 3: b, 4: c}, g, T, sys.argv[7], rule): break
