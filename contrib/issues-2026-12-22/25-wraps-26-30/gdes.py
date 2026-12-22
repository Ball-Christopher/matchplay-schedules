"""Copy of ../../mixed-weeks-2026-12-13/c-hybrid-25-32/gdes.py. Extra env: EXW = weeks allowed one group over MAXG; KEEP=1 = save every
sorted design as <out>_<n>.json and carry on."""
"""Design first, weeks second, for any symmetry given as permutations. Samples block designs (every couple once, every bowler
mix a2/a3/a4) invariant under the group with a randomised SAT solver, then looks for weeks with a second SAT call.
usage: gdes.py v a2 a3 a4 symmetry seconds seed out [sat_timeout]       env MAXG = cap on groups per week
symmetry: comma list of cycle types, one per generator set: 'c15x2' = x->x+1 on 2 tracks of 15; 'c9x3+3+1' adds a 3-cycle and a fixed point;
'GROUP:n1xK+n2xK' = named group of auto.py acting with orbits of those sizes (first subgroup class of that index)."""
import sys, os, itertools, json, time, random, collections, multiprocessing as mp
from pysat.solvers import Solver
from pysat.card import CardEnc
from ptwin import close
v, a2, a3, a4 = map(int, sys.argv[1:5]); sym = sys.argv[5]; T = float(sys.argv[6]); rng = random.Random(int(sys.argv[7])); out = sys.argv[8]
ST = float(sys.argv[9]) if len(sys.argv) > 9 else 30; MAXG = int(os.environ.get('MAXG', 0)); A = {2: a2, 3: a3, 4: a4}; R = a2 + a3 + a4
def sizes(s):
    r = []
    for t in s.split('+'): r += [int(t.split('x')[0])] * int(t.split('x')[1]) if 'x' in t else [int(t)]
    return r
if sym[0] == 'c':
    sz = sizes(sym[1:]); assert sum(sz) == v; p = []
    for n in sz: b = len(p); p += [b + (i + 1) % n for i in range(n)]
    gens = [tuple(p)]
else:
    from auto import GR, mul, inv
    nm, o = sym.split(':'); g0 = GR[nm]; G0 = close(g0, len(g0[0])); e = tuple(range(len(g0[0]))); gens = [[] for _ in g0]
    for n in sizes(o):
        n, idx = (n, 0)
        H = next(sorted(H) for k in range(0, 4) for c in itertools.combinations(G0, k) for H in [close(list(c), len(e)) if c else [e]] if len(G0) == n * len(H))
        ix = {}; cs = []
        for g in G0:
            if g in ix: continue
            for h in H: ix[mul(g, h)] = len(cs)
            cs.append(g)
        for q, g in zip(gens, g0): b = len(q); q += [b + ix[mul(g, r)] for r in cs]
    gens = [tuple(q) for q in gens]; assert len(gens[0]) == v
G = close(gens, v); pid = {}; np_ = 0
for q in itertools.combinations(range(v), 2):
    if q not in pid:
        for g in G: pid[tuple(sorted((g[q[0]], g[q[1]])))] = np_
        np_ += 1
psz = collections.Counter(pid.values()); po = {}
for p in range(v): po.setdefault(min(g[p] for g in G), []).append(p) if 0 else None
orb = {p: min(g[p] for g in G) for p in range(v)}
BO = []; cov = collections.defaultdict(list); dg = collections.defaultdict(list)
for s in (2, 3, 4):
    if not A[s]: continue
    seen = set()
    for b in itertools.combinations(range(v), s):
        if b in seen: continue
        O = {tuple(sorted(g[p] for p in b)) for g in G}; seen |= O
        pc = collections.Counter(pid[q] for q in itertools.combinations(b, 2))
        if any(n * len(O) != psz[k] for k, n in pc.items()): continue
        BO.append(O); n = len(BO); deg = collections.Counter(p for x in O for p in x)
        for k in pc: cov[k].append(n)
        for p in set(orb.values()):
            if deg[p]: dg[p, s].append((n, deg[p]))
print(sym, 'order', len(G), 'pair orbits', np_, 'block orbits', len(BO), flush=True)
if len(cov) < np_: sys.exit('no design: some couple orbit cannot be covered')
reps_ = sorted(set(orb.values())); KS = [(p, s) for p in reps_ for s in (2, 3, 4) if A[s]]; kix = {k: i for i, k in enumerate(KS)}
INFO = []
for n, O in enumerate(BO, 1):
    b = next(iter(O)); m = 0
    for q in itertools.combinations(b, 2): m |= 1 << pid[q]
    d = collections.Counter(p for x in O for p in x); INFO.append((n, m, tuple((kix[p, len(b)], d[p]) for p in reps_ if d[p])))
FULL = (1 << np_) - 1
def dfs_design(limit=3000):
    """random exact cover of couple orbits by block orbits, most constrained couple orbit first"""
    need = [A[s] for _, s in KS]; nodes = [0]
    def rec(m, need, cand):
        if m == FULL: return [] if not any(need) else False
        nodes[0] += 1
        if nodes[0] > limit: return None
        c = [0] * np_
        for n, k, d in cand:
            while k: l = k & -k; c[l.bit_length() - 1] += 1; k ^= l
        fr = [i for i in range(np_) if not m >> i & 1]; lo = min(c[i] for i in fr)
        if lo == 0: return False
        i = rng.choice([i for i in fr if c[i] == lo]); ch = [x for x in cand if x[1] >> i & 1]; rng.shuffle(ch)
        for x in ch:
            n2 = list(need)
            for k, a in x[2]: n2[k] -= a
            m2 = m | x[1]; c2 = [y for y in cand if not y[1] & m2 and all(n2[k] >= a for k, a in y[2])]
            r = rec(m2, n2, c2)
            if r is None: return None
            if r is not False: return [x[0]] + r
        return False
    r = rec(0, need, [x for x in INFO if all(need[k] >= a for k, a in x[2])])
    return r, nodes[0]
def solve(cl, n, t, shuffle=False):
    M = list(range(1, n + 1))
    if shuffle: rng.shuffle(M)
    M = [0] + M; sg = [1] * (n + 1)
    if shuffle: sg = [rng.choice((1, 1, -1)) for _ in range(n + 1)]
    c2 = [[(M[l] * sg[l] if l > 0 else -M[-l] * sg[-l]) for l in c] for c in cl]
    if shuffle: rng.shuffle(c2)
    c = mp.get_context('fork'); q = c.Queue()
    def f():
        s = Solver('cadical195', bootstrap_with=c2); z = s.solve(); q.put(set(s.get_model()) if z else False)
    p = c.Process(target=f); p.start()
    try: z = q.get(timeout=t)
    except Exception: z = None
    p.kill(); p.join()
    return z if not z else {i for i in range(1, n + 1) if M[i] * sg[i] in z}
def resolve(bl):
    nb = len(bl); x = lambda b, w: b * R + w + 1; top = nb * R; c = []
    def am(l, k=1):
        nonlocal top
        e = CardEnc.atmost(l, k, top_id=top, encoding=1); top = max(top, e.nv); c.extend(e.clauses)
    for b in range(nb): l = [x(b, w) for w in range(R)]; c.append(l); am(l)
    for p in range(v):
        th = [b for b in range(nb) if p in bl[b]]; assert len(th) == R
        for w in range(R): l = [x(b, w) for b in th]; c.append(l); am(l)
        if p == 0: c.extend([x(b, w)] for w, b in enumerate(th))
    if MAXG:
        EXW = int(os.environ.get('EXW', 0)); ex = []
        for w in range(R):
            if EXW: top += 1; ex.append(top); am([x(b, w) for b in range(nb)] + [-top], MAXG + 1)
            else: am([x(b, w) for b in range(nb)], MAXG)
        if EXW: am(ex, EXW)
    z = solve(c, top, ST)
    return z if not z else [[[p + 1 for p in bl[b]] for b in range(nb) if x(b, w) in z] for w in range(R)]
if __name__ == '__main__':
    t0 = time.time(); tl = collections.Counter(); seen = set(); dup = 0
    while time.time() - t0 < T and dup < 200:
        z = dfs_design(); z = z if z is None else z[0]
        if z is False: print('NO DESIGN with this symmetry (exhaustive)'); break
        if z is None: tl['restart'] += 1; continue
        d = frozenset(i for i in z if i <= len(BO))
        if d in seen: dup += 1; continue
        dup = 0; seen.add(d); bl = sorted(b for i in d for b in BO[i - 1]); assert len({q for b in bl for q in itertools.combinations(b, 2)}) == v * (v - 1) // 2
        W = resolve(bl); tl['SAT' if W else {False: 'UNSAT', None: 'timeout'}[W]] += 1
        if len(seen) in (1, 5) or len(seen) % 25 == 0: print(len(seen), dict(tl), f'{time.time()-t0:.0f}s', flush=True)
        if W and os.environ.get('KEEP'):
            json.dump({'weeks': W, 'symmetry': sym}, open(f"{out}_{tl['SAT']}.json", 'w')); print('kept', len(seen), sorted(map(len, W)), flush=True); continue
        if W: json.dump({'weeks': W, 'symmetry': sym}, open(out, 'w')); print('FOUND', out, f'{time.time()-t0:.0f}s'); break
    print('end', sym, dict(tl), 'designs', len(seen), f'{time.time()-t0:.0f}s')
