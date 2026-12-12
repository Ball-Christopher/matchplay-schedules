"""Orbit SAT (CaDiCaL) for regular hybrid seasons with mixed weeks, optionally with exact lanes.
g acts on bowlers (CYCLES), on lane pairs (LANECYCLES, or 0 for no lanes) and on weeks (orbits of length L).
usage: orb.py out.json CYCLES LANECYCLES a2 a3 a4 TIME SEED  L:p,t,f ...
env WRAP=1: two 2-way matches may share a lane pair.  env TOL=k: lane counts may be lo-k..hi+k.
Variables: x = block orbit in a base week, t = couple together in a base week, u = bowler on lane in a base week.
env COVER=k: couples may share a lane pair up to k times (physical groups for asymmetric seasons)."""
import sys, json, time, os, random, threading
from itertools import combinations
from math import lcm
from collections import defaultdict
from pysat.solvers import Solver
def cycles(a):
    r = []
    for t in a.split(','):
        s, k = map(int, t.split('x')); r += [s] * k
    return r
def maker(cyc):
    st = []; orb = []
    for i, s in enumerate(cyc): st.append(len(orb)); orb += [i] * s
    return st, orb, (lambda p, i: st[orb[p]] + (p - st[orb[p]] + i) % cyc[orb[p]])
out = sys.argv[1]; cyc = cycles(sys.argv[2]); lcyc = cycles(sys.argv[3]) if sys.argv[3] != '0' else []
A = dict(zip((2, 3, 4), map(int, sys.argv[4:7]))); tl = float(sys.argv[7]); seed = int(sys.argv[8])
specs = [(int(a.split(':')[0]), tuple(map(int, a.split(':')[1].split(',')))) for a in sys.argv[9:]]
WRAP = bool(os.environ.get('WRAP')); COVER = int(os.environ.get('COVER', 1)); TOL = int(os.environ.get('TOL', 0))
m = lcm(*cyc, *(lcyc or [1]), *[L for L, _ in specs]); v = sum(cyc); R = sum(L for L, _ in specs); G = sum(lcyc)
start, orb, g = maker(cyc); lstart, lorb, h = maker(lcyc)
for s, i in ((2, 0), (3, 1), (4, 2)): assert sum(L * w[i] for L, w in specs) * s == A[s] * v, s
assert all(2 * w[0] + 3 * w[1] + 4 * w[2] == v for _, w in specs) and (COVER > 1 or A[2] + 2 * A[3] + 3 * A[4] == v - 1)
rng = random.Random(seed); cl = []; nv = 0
def new():
    global nv; nv += 1; return nv
def amo(l):
    l = list(l)
    if len(l) <= 5:
        for a, b in combinations(l, 2): cl.append([-a] if a == b else [-a, -b])
        return
    s = new(); cl.append([-l[0], s])
    for i, x in enumerate(l[1:], 1):
        cl.append([-x, -s])
        if i < len(l) - 1: n = new(); cl.append([-s, n]); cl.append([-x, n]); s = n
def card(l, lo, hi):
    """lo <= number of true literals (with repeats) <= hi, by a full sequential counter"""
    if lo == hi == 1 and len(set(l)) == len(l): cl.append(l); amo(l); return
    prev = [None] * (hi + 2); T, F = 'T', 'F'; prev = [T] + [F] * (hi + 1)
    for x in l:
        cur = [T]
        for j in range(1, hi + 2):
            a, b = prev[j], prev[j - 1]                      # cur[j] = a or (b and x)
            if a == T: cur.append(T); continue
            if b == F: cur.append(a); continue
            if b == T and a == F: cur.append(x); continue
            n = new(); cur.append(n)
            if a != F: cl.append([-a, n])
            if b == T: cl.append([-x, n]); cl.append([-n, x] + ([a] if a != F else []))
            else:
                cl.append([-b, -x, n]); cl.append([-n, x] + ([a] if a != F else [])); cl.append([-n, b] + ([a] if a != F else []))
        prev = cur
    if prev[hi + 1] not in (T, F): cl.append([-prev[hi + 1]])
    elif prev[hi + 1] == T: cl.append([])
    if lo:
        if prev[lo] == F: cl.append([])
        elif prev[lo] != T: cl.append([prev[lo]])
t = []; u = []; sz = []; X = []
for wi, (L, w) in enumerate(specs):
    n = m // L; tv = {}; uv = {}; sv = {}
    for a, b in combinations(range(v), 2):
        if (a, b) in tv: continue
        z = new()
        for i in range(n): tv[tuple(sorted((g(a, L * i), g(b, L * i))))] = z
    for p in range(v):
        for l in range(G):
            if (p, l) in uv: continue
            z = new()
            for i in range(n): uv[g(p, L * i), h(l, L * i)] = z
        for s in (2, 3, 4):
            if (p, s) in sv: continue
            z = new()
            for i in range(n): sv[g(p, L * i), s] = z
    inc = defaultdict(list); tin = defaultdict(list); cnt = defaultdict(list); sin = defaultdict(list); xs = []; seen = set()
    # a couple that is developed onto itself more than once can't be used
    ok = lambda a, b: sum(tuple(sorted((g(a, i), g(b, i)))) == (a, b) for i in range(L)) <= COVER
    good = {q for q in tv if ok(*q)}
    for q, z in tv.items():
        if q not in good: cl.append([-z])
    for s in (2, 3, 4):
        if not w[s - 2]:
            for z in {sv[p, s] for p in range(v)}: cl.append([-z])
            continue
        for B in combinations(range(v), s):
            if any(q not in good for q in combinations(B, 2)): continue
            O = {tuple(sorted(g(p, L * i) for p in B)) for i in range(n)}
            if min(O) != B: continue
            pts = [p for b in O for p in b]
            if len(set(pts)) != len(pts): continue
            z = new(); xs.append((z, O)); cnt[s] += [z] * len(O)
            for q in {tv[q] for b in O for q in combinations(b, 2)}: cl.append([-z, q]); tin[q].append(z)
            for p in pts: inc[p].append(z)
            for q in {sv[p, s] for p in pts}: cl.append([-z, q]); sin[q].append(z)
    for q in set(tv.values()): cl.append([-q] + tin[q])
    reps = [p for p in range(v) if min(g(p, L * i) for i in range(n)) == p]
    for p in reps:
        cl.append(inc[p]); amo(inc[p])
        l = [sv[p, s] for s in (2, 3, 4)]; cl.append(l); amo(l)
    for q, l in sin.items(): cl.append([-q] + l)
    # number of groups of each size, through the bowlers in them
    for s in (2, 3, 4):
        if w[s - 2] and sum(1 for c in w if c) > 1: card([sv[p, s] for p in range(v)], s * w[s - 2], s * w[s - 2])
    if G:
        for p in reps:
            l = [uv[p, a] for a in range(G)]
            if len(set(l)) < len(l): [cl.append([-x]) for x in set(l) if l.count(x) > 1]
            cl.append(l); amo(l)
        done = set()
        for q, z in tv.items():
            if min(tuple(sorted((g(q[0], L * i), g(q[1], L * i)))) for i in range(n)) != q: continue
            a, b = q
            for l in range(G):
                A1, B1 = uv[a, l], uv[b, l]
                cl.append([-z, -A1, B1]); cl.append([-z, A1, -B1])
                if not WRAP or w[0] < 2: cl.append([-A1, -B1, z] if A1 != B1 else [-A1, z])
                else:
                    cl.append([-A1, -B1, z, sv[a, 2]]); cl.append([-A1, -B1, z, sv[b, 2]])
        if WRAP and w[0] > 1:
            for l in range(G): card([uv[p, l] for p in range(v)], 0, 4)
        if sum(w) == G and not WRAP:
            for l in range(G): cl.append(sorted({uv[p, l] for p in range(v)}))
    t.append(tv); u.append(uv); sz.append(sv); X.append(xs)
seen = set()
for q in combinations(range(v), 2):
    if q in seen: continue
    for i in range(m): seen.add(tuple(sorted((g(q[0], i), g(q[1], i)))))
    card([t[w][tuple(sorted((g(q[0], -i), g(q[1], -i))))] for w, (L, _) in enumerate(specs) for i in range(L)], 1, COVER)
for p in start:
    for s in (2, 3, 4): card([sz[w][g(p, -i), s] for w, (L, _) in enumerate(specs) for i in range(L)], A[s], A[s])
    if G:
        lo, hi = max(0, R // G - TOL), -(-R // G) + TOL
        for l in range(G):
            if any(h(l, i) < l and g(p, i) == p for i in range(m)): continue
            card([u[w][g(p, -i), h(l, -i)] for w, (L, _) in enumerate(specs) for i in range(L)], lo, hi)
# light symmetry breaking: rotating one point orbit against the others is free when its cycle is coprime-free; skipped
pm = list(range(1, nv + 1)); rng.shuffle(pm); pm = [0] + pm
if any(not c for c in cl): print('trivially UNSAT'); sys.exit()
cn = [[(pm[x] if x > 0 else -pm[-x]) for x in c] for c in cl]; [rng.shuffle(c) for c in cn]; rng.shuffle(cn)
name = ' '.join(sys.argv[2:]) + (' wrap' if WRAP else '')
import multiprocessing as mp
def work(q):
    S = Solver('cadical195', bootstrap_with=cn); r = S.solve(); q.put((r, S.get_model() if r else None))
t0 = time.time(); Q = mp.get_context('fork').Queue(); P = mp.get_context('fork').Process(target=work, args=(Q,)); P.start()
import signal
signal.signal(signal.SIGTERM, lambda *a: (P.terminate(), sys.exit(1)))
try: r, M = Q.get(timeout=tl)
except Exception: r, M = None, None
P.terminate(); P.join()
print(name, 'vars', nv, 'clauses', len(cl), {True: 'SAT', False: 'UNSAT', None: 'TIMEOUT'}[r], f'{time.time()-t0:.0f}s', flush=True)
if r:
    val = lambda z: M[pm[z] - 1] > 0
    weeks = []
    for wi, (L, w) in enumerate(specs):
        bl = [b for z, O in X[wi] if val(z) for b in O]
        for i in range(L):
            if not G: weeks.append([[g(p, i) + 1 for p in b] for b in bl]); continue
            wk = [None] * G
            for b in bl:
                a = next(l for l in range(G) if val(u[wi][b[0], l])); c = h(a, i); q = [g(p, i) + 1 for p in b]
                wk[c] = q if wk[c] is None else {'wrapped': [wk[c], q]}
            weeks.append(wk)
    d = {'players': v, 'weeks': weeks, 'args': name}
    if G: d['lane_pairs'] = G
    json.dump(d, open(out, 'w')); print('wrote', out)
