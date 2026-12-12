"""Weeks and lane pairs for a fixed set of groups, assuming an automorphism of the groups that also permutes
weeks and lane pairs. Finds the automorphism group (nauty), samples elements, and for each element, week cycle
type and lane cycle type solves the joint assignment exactly (CP-SAT).
usage: symj.py in.json out.json G R TIME_EACH WORKERS SEED [--samples N] [--orders 2,3,..] [--jobs 'q|weekcycles|lanecycles;...'] [--target K]"""
import sys, json, random, itertools, time
from collections import Counter, defaultdict
from math import lcm
import pynauty
from ortools.sat.python import cp_model
from lanes_util import flat, positions
src, out, G, R, tl, nw, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
opt = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
N = int(opt('--samples', 2000)); orders = [int(x) for x in opt('--orders', '2,3,4,5,6,7,8,9').split(',')]; best = int(opt('--target', 99)) + 1
d = json.load(open(src)); v = d['players']; B = sorted(tuple(sorted(p - 1 for p in g)) for w in d['weeks'] for g in flat(w)); idx = {b: i for i, b in enumerate(B)}; n = len(B)
gr = pynauty.Graph(v + n, adjacency_dict={v + i: list(b) for i, b in enumerate(B)}, vertex_coloring=[set(range(v))] + [set(v + i for i in range(n) if len(B[i]) == k) for k in (2, 3, 4) if any(len(b) == k for b in B)])
gens, a, e, _, _ = pynauty.autgrp(gr); gens = [g[:v] for g in gens]; print(src, 'group order', a * 10**e, 'generators', len(gens), flush=True)
if not gens: sys.exit()
rng = random.Random(seed); mul = lambda a, b: [b[x] for x in a]
def order(p):
    o = 1; s = [False] * v
    for i in range(v):
        c = 0
        while not s[i]: s[i] = True; i = p[i]; c += 1
        if c: o = lcm(o, c)
    return o
def ctype(p):
    s = set(); c = []
    for i in range(v):
        k = 0
        while i not in s: s.add(i); i = p[i]; k += 1
        if k: c.append(k)
    return tuple(sorted(c))
def bmap(p): return [idx[tuple(sorted(p[x] for x in b))] for b in B]
reps = {}; cur = list(range(v))
for _ in range(N):
    cur = mul(cur, rng.choice(gens)); o = order(cur)
    for q in orders:
        if o % q == 0:
            p = list(range(v))
            for _ in range(o // q): p = mul(p, cur)
            bm = bmap(p); fb = []
            for k in (2, 3, 4):
                s = set(); cc = []
                for i in range(n):
                    if len(B[i]) != k or i in s: continue
                    c = 0; j = i
                    while j not in s: s.add(j); j = bm[j]; c += 1
                    cc.append(c)
                fb.append(tuple(sorted(Counter(cc).items())))
            reps.setdefault((q, ctype(p), tuple(fb)), p)
print('element types', [(k[0], dict(Counter(k[1]))) for k in sorted(reps)], flush=True)
def types(n, q):
    ds = [x for x in range(1, q + 1) if q % x == 0]
    def rec(n, ds):
        if n == 0: yield []; return
        if not ds: return
        for k in range(n // ds[-1], -1, -1):
            for r in rec(n - k * ds[-1], ds[:-1]): yield [ds[-1]] * k + r
    return list(rec(n, ds))
def perm(c):
    p = []; s = 0
    for k in c: p += [s + (i + 1) % k for i in range(k)]; s += k
    return p
def po(p, i):
    r = [i]
    while p[r[-1]] != i: r.append(p[r[-1]])
    return r
lo, hi = R // G, -(-R // G)
def solve(p, q, wc, lc, best):
    bm = bmap(p); wp, lp = perm(wc), perm(lc); m = cp_model.CpModel(); z = {}; done = set(); V = []
    for i in range(n):
        if i in done: continue
        bo = po(bm, i); done |= set(bo)
        for w in range(R):
            for L in range(G):
                pl = []; b, x, y = i, w, L; ok = True
                for t in range(q):
                    if t < len(bo): pl.append((b, x, y))
                    elif pl[t % len(bo)] != (b, x, y): ok = False; break
                    b, x, y = bm[b], wp[x], lp[y]
                # two blocks of the orbit may not share a (week, lane) or a bowler in a week
                if not ok or len({(x, y) for _, x, y in pl}) < len(pl): continue
                X = m.NewBoolVar(''); V.append((X, pl))
                for t in pl: z[t] = X
        if not any((i, w, L) in z for w in range(R) for L in range(G)): return None
        m.AddExactlyOne(z[i, w, L] for w in range(R) for L in range(G) if (i, w, L) in z)
    off = []
    for r in range(v):
        O = po(p, r)
        if min(O) != r: continue
        at = [i for i in range(n) if r in B[i]]
        for w in range(R): m.AddExactlyOne(z[i, w, L] for i in at for L in range(G) if (i, w, L) in z)
        b = m.NewBoolVar(''); off.append(len(O) * b)
        for L in range(G):
            s = sum(z[i, w, L] for i in at for w in range(R) if (i, w, L) in z)
            m.Add(s >= lo).OnlyEnforceIf(b.Not()); m.Add(s <= hi).OnlyEnforceIf(b.Not())
    for w in range(R):
        for L in range(G): m.Add(sum((1 if len(B[i]) == 2 else 2) * z[i, w, L] for i in range(n) if (i, w, L) in z) <= 2)
    m.Add(sum(off) <= best - 1); m.Minimize(sum(off))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = nw; st = s.Solve(m)
    if st in (2, 4):
        W = [[None] * G for _ in range(R)]
        for X, pl in V:
            if s.Value(X):
                for i, w, L in pl: g = [x + 1 for x in B[i]]; W[w][L] = g if W[w][L] is None else {'wrapped': [W[w][L], g]}
        return s.StatusName(st), int(s.ObjectiveValue()), W
    return s.StatusName(st), None, None
J = [(int(a), [int(x) for x in b.split(',')], [int(x) for x in c.split(',')]) for a, b, c in (j.split('|') for j in opt('--jobs', '').split(';') if j)]
for key in sorted(reps, key=lambda k: -k[0]):
    q = key[0]
    if J and q not in {j[0] for j in J}: continue
    for wc in types(R, q):
        for lc in types(G, q):
            if J and (q, wc, lc) not in J: continue
            t0 = time.time(); r = solve(reps[key], q, wc, lc, best)
            if r is None: continue
            if r[0] != 'INFEASIBLE': print(q, dict(Counter(key[1])), 'weeks', wc, 'lanes', lc, r[0], r[1], f'{time.time()-t0:.0f}s', flush=True)
            if r[1] is not None and r[1] < best:
                best = r[1]; json.dump({'players': v, 'lane_pairs': G, 'weeks': positions(r[2]), 'lane_bowlers_off': best}, open(out, 'w'))
                if not best: sys.exit()
print(src, 'best', best)
