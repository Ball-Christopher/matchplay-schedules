"""Design first, weeks second. Random block designs developed from base blocks over a group G acting
semiregularly on the bowlers (one base block per orbit, each pair orbit once, full orbits only), then SAT: give each
block a week so every week seats everyone.
usage: cyc.py v group a2 a3 a4 seconds seed out [sat_timeout_s]   group: Z13 | Z5xZ5 | ..."""
import sys, random, itertools, json, time, threading
from pysat.solvers import Solver
from pysat.card import CardEnc
v = int(sys.argv[1]); gs = [int(x) for x in sys.argv[2].replace('Z', '').split('x')]
A = dict(zip((2, 3, 4), map(int, sys.argv[3:6]))); T = float(sys.argv[6]); rng = random.Random(int(sys.argv[7])); out = sys.argv[8]
MAXG = int(__import__('os').environ.get('MAXG', 0))   # optional cap on groups per week
ST = float(sys.argv[9]) if len(sys.argv) > 9 else 60
els = list(itertools.product(*map(range, gs))); n = len(els); ix = {e: i for i, e in enumerate(els)}; c = v // n; assert c * n == v
add = [[ix[tuple((a + b) % q for a, b, q in zip(x, y, gs))] for y in els] for x in els]
sh = lambda p, t: p // n * n + add[p % n][t]
orb = {}; no = 0
for a, b in itertools.combinations(range(v), 2):
    if (a, b) in orb: continue
    for t in range(n): orb[tuple(sorted((sh(a, t), sh(b, t))))] = no
    no += 1
O = [[0] * v for _ in range(v)]
for (a, b), k in orb.items(): O[a][b] = O[b][a] = k
size = [0] * no
for k in orb.values(): size[k] += 1
B = {}
for s in (2, 3, 4):
    need = v * A[s] // s
    if need % n: sys.exit(f'{need} blocks of size {s}: not a multiple of {n}')
    B[s] = need // n
print('pair orbits', no, 'base blocks', B, flush=True)
R = sum(A.values()); rep = {}
for (a, b), k in orb.items(): rep.setdefault(k, (a, b))
def design(limit=200000):
    """random exact cover of the pair orbits by base blocks; point-orbit degrees balanced"""
    used = [size[k] < n for k in range(no)]   # short pair orbits (involutions) unsupported
    if any(used): return None
    cnt = dict(B); deg = {(i, s): n * A[s] // n * 1 for i in range(c) for s in (2, 3, 4)}; base = []; st = [0]
    def rec():
        st[0] += 1
        if st[0] > 4000: return None
        free = [k for k in range(no) if not used[k]]
        if not free: return True
        # most constrained: sample a few orbits, choose random one
        k = rng.choice(free); a, b = rep[k]
        cand = []
        for s in (4, 3, 2):
            if not cnt[s]: continue
            if s == 2: cand.append((a, b))
            else:
                th = [p for p in range(v) if p not in (a, b) and not used[O[a][p]] and not used[O[b][p]] and O[a][p] != O[b][p] and k not in (O[a][p], O[b][p])]
                if s == 3: cand += [(a, b, p) for p in th]
                else:
                    for p, q in itertools.combinations(th, 2):
                        l = (k, O[a][p], O[b][p], O[a][q], O[b][q], O[p][q])
                        if not used[l[5]] and len(set(l)) == 6: cand.append((a, b, p, q))
        rng.shuffle(cand); w = sorted(cand[:60], key=lambda x: rng.random() - .15 * len(x))
        for bl in w[:6]:
            s = len(bl); dd = {}
            for p in bl: dd[p // n] = dd.get(p // n, 0) + 1
            if any(deg[i, s] < m for i, m in dd.items()): continue
            pk = [O[x][y] for x, y in itertools.combinations(bl, 2)]
            for q in pk: used[q] = True
            for i, m in dd.items(): deg[i, s] -= m
            cnt[s] -= 1; base.append(bl); r = rec()
            if r or r is None: return r
            base.pop(); cnt[s] += 1
            for q in pk: used[q] = False
            for i, m in dd.items(): deg[i, s] += m
        return False
    return list(base) if rec() else None
def resolve(blocks):
    nb = len(blocks); x = lambda b, w: b * R + w + 1
    s = Solver('cadical195'); top = nb * R; cl = []
    through = [[b for b in range(nb) if p in blocks[b]] for p in range(v)]
    def eo(l):
        nonlocal top
        cl.append(l)
        if len(l) < 6: cl.extend([-a, -b] for a, b in itertools.combinations(l, 2))
        else:
            e = CardEnc.atmost(l, 1, top_id=top, encoding=1); top = max(top, e.nv); cl.extend(e.clauses)
    for b in range(nb): eo([x(b, w) for w in range(R)])
    for p in range(v):
        for w in range(R): eo([x(b, w) for b in through[p]])
    for w, b in enumerate(through[0]): cl.append([x(b, w)])
    if MAXG:
        for w in range(R):
            e = CardEnc.atmost([x(b, w) for b in range(nb)], MAXG, top_id=top, encoding=1); top = max(top, e.nv); cl.extend(e.clauses)
    return cl, x
def solve(cl):
    """solve in a subprocess so it can be timed out"""
    import multiprocessing as mp
    q = mp.Queue()
    def f():
        s = Solver('cadical195', bootstrap_with=cl); r = s.solve(); q.put(([l for l in s.get_model() if l > 0] if r else r))
    p = mp.get_context('fork').Process(target=f); p.start()
    try: r = q.get(timeout=ST)
    except Exception: r = 'timeout'
    p.kill(); p.join(); return r
if __name__ == '__main__':
    import multiprocessing as mp; mp.set_start_method('fork')
    t0 = time.time(); tally = {}; nd = 0; seen = set()
    while time.time() - t0 < T:
        d = design()
        if not d: continue
        key = tuple(sorted(tuple(sorted(d_)) for d_ in d))
        if key in seen: continue
        seen.add(key); nd += 1
        blocks = [tuple(sorted(sh(p, t) for p in b)) for b in d for t in range(n)]
        assert len({pq for b in blocks for pq in itertools.combinations(b, 2)}) == v * (v - 1) // 2
        cl, x = resolve(blocks); t1 = time.time(); r = solve(cl); k = r if isinstance(r, (str, bool)) else 'SAT'
        tally[k] = tally.get(k, 0) + 1
        if nd < 6 or nd % 20 == 0: print(nd, k, f'{time.time()-t1:.1f}s', tally, f'{time.time()-t0:.0f}s', flush=True)
        if k == 'SAT':
            S = set(r); W = [[[p + 1 for p in blocks[b]] for b in range(len(blocks)) if x(b, w) in S] for w in range(R)]
            json.dump({'weeks': W, 'base': d}, open(out, 'w')); print('FOUND', out, f'{time.time()-t0:.0f}s'); break
    print('end', tally)
