"""Every way a small group can act on the bowlers (by class of round mix) and the weeks, as annealer inputs for gan_mix.c.
layouts(name, group) yields (label, cfg text, week representatives, generators) for the rounds in cases.py. Elements are screened with the counting
test in cycle_types_mix.py, applied to every element of the group."""
import itertools, math, functools, collections, random, sys
from cycle_types_mix import types, parts
from cases import C
def perm(n, *cs):
    p = list(range(n))
    for c in cs:
        for a, b in zip(c, c[1:] + c[:1]): p[a] = b
    return tuple(p)
r = lambda a, n: list(range(a, a + n))
GR = {'1': [(0,)], 'z2': [perm(2, [0, 1])], 'z3': [perm(3, r(0, 3))], 'z4': [perm(4, r(0, 4))], 'v4': [perm(4, [0, 1]), perm(4, [2, 3])], 'z6': [perm(5, r(0, 3), [3, 4])], 's3': [perm(3, r(0, 3)), perm(3, [0, 1])],
      'z8': [perm(8, r(0, 8))], 'z4z2': [perm(6, r(0, 4)), perm(6, [4, 5])], 'd4': [perm(4, r(0, 4)), perm(4, [0, 2])], 'q8': [perm(8, r(0, 4), r(4, 4)), perm(8, [0, 4, 2, 6], [1, 7, 3, 5])],
      'e8': [perm(6, [0, 1]), perm(6, [2, 3]), perm(6, [4, 5])], 'z3z3': [perm(6, r(0, 3)), perm(6, r(3, 3))], 'z9': [perm(9, r(0, 9))], 'd5': [perm(5, r(0, 5)), perm(5, [1, 4], [2, 3])],
      'z12': [perm(7, r(0, 3), r(3, 4))], 'z6z2': [perm(7, r(0, 3)), perm(7, [3, 4]), perm(7, [5, 6])], 'a4': [perm(4, r(0, 3)), perm(4, [0, 1], [2, 3])], 'd6': [perm(5, r(0, 3)), perm(5, [0, 1]), perm(5, [3, 4])],
      'dic3': [perm(7, r(0, 3)), perm(7, [0, 1], r(3, 4))], 's4': [perm(4, r(0, 4)), perm(4, [0, 1])], 'a4z2': [perm(6, r(0, 3)), perm(6, [0, 1], [2, 3]), perm(6, [4, 5])], 'z7': [perm(7, r(0, 7))],
      'f21': [perm(7, r(0, 7)), perm(7, [1, 2, 4], [3, 6, 5])], 's3z3': [perm(6, r(0, 3)), perm(6, [0, 1]), perm(6, r(3, 3))], '3^2:2': [perm(6, r(0, 3)), perm(6, r(3, 3)), perm(6, [0, 1], [3, 4])]}
def cyc(p):
    seen = [0] * len(p); o = []
    for x in range(len(p)):
        n = 0
        while not seen[x]: seen[x] = 1; x = p[x]; n += 1
        if n: o.append(n)
    return tuple(sorted(o))
class Group:
    def __init__(s, name):
        gens = GR[name]; e = tuple(range(len(gens[0]))); G = [e]; seen = {e: 0}
        for x in G:
            for g in gens:
                y = tuple(g[i] for i in x)
                if y not in seen: seen[y] = len(G); G.append(y)
        s.n = len(G); s.mul = [[seen[tuple(a[i] for i in b)] for b in G] for a in G]; s.gi = [seen[g] for g in gens]
        s.inv = [row.index(0) for row in s.mul]; s.acts = []
        for H in s.subs(range(s.n)):
            cos, ix = [], {}
            for a in range(s.n):
                c = frozenset(s.mul[a][h] for h in H)
                if c not in ix: ix[c] = len(cos); cos.append(c)
            s.acts.append([[ix[frozenset(s.mul[g][x] for x in c)] for c in cos] for g in range(s.n)])
        s.size = [len(a[0]) for a in s.acts]; s.fix = [[sum(q[i] == i for i in range(len(q))) for q in a] for a in s.acts]; s.cy = [[collections.Counter(cyc(q)) for q in a] for a in s.acts]
    def subs(s, S):
        S = list(S); out = set()
        for t in itertools.product(S, repeat=2 if s.n < 8 or len(S) > 12 else 3):
            H = {0}; fr = [0]
            for x in fr:
                for g in t:
                    y = s.mul[g][x]
                    if y not in H: H.add(y); fr.append(y)
            out.add(frozenset(H))
        res, seen = [], set()
        for H in sorted(out, key=lambda h: (len(h), sorted(h))):
            if H not in seen:
                res.append(sorted(H))
                for a in S: seen.add(frozenset(s.mul[s.mul[a][h]][s.inv[a]] for h in H))
        return res
def multis(size, tot, cap=99):
    def rec(k, left, cap):
        if k == len(size):
            if left == 0: yield ()
            return
        for c in range(min(cap, left // size[k]) + 1):
            for q in rec(k + 1, left - c * size[k], cap - c): yield (c,) + q
    return list(rec(0, tot, cap))
ALLOW = {}
def allowed(name, m, cp, cw):
    """cp: ((cycle type of class 1), (class 2) ...); cw: cycle type on the weeks"""
    if name == 'a17' or m == 1: return m == 1 or name == 'a17'
    if (name, m) not in ALLOW:
        R, cl = C[name]; A = set()
        for L, M, W in types(cl, R, m): A.add((tuple(tuple(sorted(c for c, x in zip(L, M) if x == mx)) for _, mx in cl), tuple(sorted(W))))
        ALLOW[name, m] = A
    return (cp, cw) in ALLOW[name, m]
def layouts(name, gname, maxorb=12, ok=None):
    """ok(order, bowler cycle type, week cycle type) = extra test"""
    R, cl = C[name]; G = Group(gname); v = sum(n for n, _ in cl); Wk = [(m, [tuple(sorted(sum((G.cy[k][g] for k in range(len(m)) for _ in range(m[k])), collections.Counter()).elements())) for g in range(G.n)]) for m in multis(G.size, R)]; out = []
    ct = lambda m, g: tuple(sorted(sum((G.cy[k][g] for k in range(len(m)) for _ in range(m[k])), collections.Counter()).elements()))
    Cl = [[(m, [ct(m, g) for g in range(G.n)]) for m in multis(G.size, n, maxorb)] for n, _ in cl]
    byw = collections.defaultdict(list)
    for m, w in Wk: byw[tuple(w)].append(m)
    for pc in itertools.product(*Cl):
        if sum(sum(m) for m, _ in pc) > maxorb: continue
        cps = [tuple(c[g] for _, c in pc) for g in range(G.n)]; od = [math.lcm(*sum(q, ())) for q in cps]
        if any(o == 1 for o in od[1:]): continue          # not faithful on the bowlers
        for w, ms in byw.items():
            if all(allowed(name, od[g], cps[g], w[g]) and (ok is None or ok(od[g], tuple(sorted(sum(cps[g], ()))), w[g])) for g in range(1, G.n)):
                out += [(tuple(m for m, _ in pc), mw) for mw in ms]
    return G, out
def build(name, G, lay):
    """annealer input text and (generators on bowlers + weeks, week representatives)"""
    R, cl = C[name]; v = sum(n for n, _ in cl); pcs, mw = lay
    def act(ms):
        P = [[] for _ in range(G.n)]
        for m in ms:
            for k, c in enumerate(m):
                for _ in range(c):
                    b = len(P[0])
                    for g in range(G.n): P[g] += [b + x for x in G.acts[k][g]]
        return P
    B, W = act(pcs), act([mw]); mix = [x for n, x in cl for _ in range(n)]
    L = [f'{v} {G.n}', ' '.join(' '.join(map(str, x)) for x in mix)] + [' '.join(map(str, p)) for p in B]; reps, seen = [], set()
    for w in range(R):
        if w not in seen: seen |= {q[w] for q in W}; reps.append(w)
    L.append(str(len(reps)))
    for w in reps:
        S = [g for g in range(G.n) if W[g][w] == w]; sb = G.subs(S); L += [f'{len(S)} ' + ' '.join(map(str, S)), str(len(sb))]
        for T in sb:
            m = max(2, -(-(v // 2 + 2) * len(T) // len(S))) if len(T) == 1 else 6 if len(T) == 2 else 4; L.append(f'{m} {len(T)} ' + ' '.join(map(str, T)))
    return '\n'.join(L) + '\n', B, W, reps
def expand(B, W, reps, sol):
    weeks = {}
    for w, l in zip(reps, open(sol)):
        gs = [list(map(int, b.split())) for b in l.split('|') if b.strip()]
        for b, q in zip(B, W): weeks.setdefault(q[w], set()).update(frozenset(b[p] for p in x) for x in gs)
    return [[sorted(p + 1 for p in b) for b in weeks[w]] for w in sorted(weeks)]
