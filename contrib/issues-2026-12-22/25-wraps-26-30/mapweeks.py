"""Given a design and a lane pair for every group (lanemap), find weeks by SAT with at most K shared (wrapped) cells. usage: mapweeks.py design32.json K secs seed clashweight subT [in-file lanefast-out]"""
import sys, json, random, subprocess, time, collections, multiprocessing as mp
from pysat.solvers import Solver
from pysat.card import CardEnc
from res32 import flat, delete
def weeks(bl, lane, v, R, n, K, T, rng):
    nb = len(bl); x = lambda b, w: b * R + w + 1; top = nb * R; c = []
    def am(l, k=1):
        nonlocal top
        e = CardEnc.atmost(l, k, top_id=top, encoding=1); top = max(top, e.nv); c.extend(e.clauses)
    for b in range(nb): l = [x(b, w) for w in range(R)]; c.append(l); am(l)
    for p in range(1, v + 1):
        th = [b for b in range(nb) if p in bl[b]]
        for w in range(R): l = [x(b, w) for b in th]; c.append(l); am(l)
        if p == 1: c.extend([x(b, w)] for w, b in enumerate(th))
    wr = []
    for L in range(n):
        G = [b for b in range(nb) if lane[b] == L]; D = [b for b in G if len(bl[b]) == 2]; B = [b for b in G if len(bl[b]) > 2]
        for w in range(R):
            if len(D) < 2 or not K: am([x(b, w) for b in G]); continue
            for d in D: am([x(b, w) for b in B] + [x(d, w)])
            top += 1; wr.append(top); y = top; am([x(d, w) for d in D] + [-y], 2)
    if wr: am(wr, K)
    M = list(range(1, top + 1)); rng.shuffle(M); M = [0] + M; c2 = [[M[l] if l > 0 else -M[-l] for l in k] for k in c]; rng.shuffle(c2)
    Q = mp.get_context('fork').Queue()
    def f(): s = Solver('cadical195', bootstrap_with=c2); z = s.solve(); Q.put(set(s.get_model()) if z else False)
    p = mp.get_context('fork').Process(target=f); p.start()
    try: z = Q.get(timeout=T)
    except Exception: z = None
    p.kill(); p.join()
    return z if not z else [[bl[b] for b in range(nb) if M[x(b, w)] in z] for w in range(R)]
def save(bl, lane, W, n, K, out):
    ix = {tuple(b): l for b, l in zip(bl, lane)}; R = []
    for w in W:
        r = [None] * n
        for g in w: l = ix[tuple(g)]; r[l] = g if r[l] is None else {'wrapped': [r[l], g]}
        R.append(r)
    json.dump({'players': max(map(max, bl)), 'lane_pairs': n, 'wrapped_lanes': sum(isinstance(e, dict) for r in R for e in r), 'weeks': R}, open(out, 'w'))
if __name__ == '__main__':
    src, K, T, seed, cw, ST = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), sys.argv[5], float(sys.argv[6]); rng = random.Random(seed)
    base = [g for w in flat(json.load(open(src))) for g in w]; pairs = [g for g in base if len(g) == 2]; t0 = time.time(); tl = collections.Counter()
    while time.time() - t0 < T:
        b = delete(base, rng.choice(pairs)); s = f'30 11 9 {len(b)}\n' + '\n'.join(f'{len(g)} ' + ' '.join(map(str, g)) for g in b) + '\n' + ' '.join(['-1 -1'] * len(b))
        r = subprocess.run(['./lanemap', '0.6', '0.2', '3e6', '3', str(rng.randrange(1 << 30)), '0'], input=s, capture_output=True, text=True); tl['maps'] += len(r.stdout.splitlines()); tl['mapfail'] += r.stderr.count('fail')
        for l in r.stdout.splitlines():
            la = list(map(int, l.split()))[1:]; t = time.time(); W = weeks(b, la, 30, 11, 9, K, ST, rng); k = 'SAT' if W else 'UNSAT' if W is False else 'timeout'; tl[k] += 1; tl[k + ' secs'] += time.time() - t
            if W: save(b, la, W, 9, K, f'des/map_K{K}_{seed}.json'); print('FOUND', K, f'{time.time()-t0:.0f}s', dict(tl)); sys.exit()
        print({k: round(x, 1) for k, x in tl.items()}, flush=True)
