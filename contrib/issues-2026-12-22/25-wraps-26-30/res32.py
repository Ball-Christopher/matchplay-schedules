"""Delete each matched pair of a 32-bowler 1/0/10 design and re-sort the 95 groups into 11 weeks of at most 9, with at most EX weeks of ten.
usage: res32.py in.json EX secs [firstpair lastpair]"""
import json, sys, time, random, multiprocessing as mp
from pysat.solvers import Solver
from pysat.card import CardEnc
R = 11
def resolve(bl, v, EX, T, cap=9, seed=0):
    nb = len(bl); x = lambda b, w: b * R + w + 1; top = nb * R; c = []; rng = random.Random(seed)
    def am(l, k=1):
        nonlocal top
        e = CardEnc.atmost(l, k, top_id=top, encoding=1); top = max(top, e.nv); c.extend(e.clauses)
    for b in range(nb): l = [x(b, w) for w in range(R)]; c.append(l); am(l)
    for p in range(1, v + 1):
        th = [b for b in range(nb) if p in bl[b]]
        for w in range(R): l = [x(b, w) for b in th]; c.append(l); am(l)
        if p == 1: c.extend([x(b, w)] for w, b in enumerate(th))
    ex = []
    for w in range(R):
        top += 1; ex.append(top); am([x(b, w) for b in range(nb)] + [-top], cap + 1)
        d2 = [x(b, w) for b in range(nb) if len(bl[b]) == 2]      # a ten needs two doubles to share a lane pair
        for i in range(len(d2)): c.append([-ex[-1]] + d2[:i] + d2[i + 1:])
    if EX: am(ex, EX)
    else: c.extend([-e] for e in ex)
    M = list(range(1, top + 1)); rng.shuffle(M); M = [0] + M; c2 = [[M[l] if l > 0 else -M[-l] for l in k] for k in c]; rng.shuffle(c2)
    q = mp.get_context('fork').Queue()
    def f():
        s = Solver('cadical195', bootstrap_with=c2); z = s.solve(); q.put([l for l in s.get_model() if l > 0] if z else False)
    p = mp.get_context('fork').Process(target=f); p.start()
    try: z = q.get(timeout=T)
    except Exception: z = None
    p.kill(); p.join()
    if not z: return z
    z = set(z); return [[bl[b] for b in range(nb) if M[x(b, w)] in z] for w in range(R)]
def flat(d): return [[g for e in wk if e for g in (e['wrapped'] if isinstance(e, dict) else [e])] for wk in d['weeks']]
def delete(bl, pr): m = {p: k + 1 for k, p in enumerate(p for p in range(1, 33) if p not in pr)}; return [[m[p] for p in g if p in m] for g in bl if set(g) != set(pr)]
if __name__ == '__main__':
    bl = [g for w in flat(json.load(open(sys.argv[1]))) for g in w]; EX = int(sys.argv[2]); T = float(sys.argv[3]); pairs = [g for g in bl if len(g) == 2]
    for i, pr in enumerate(pairs):
        t = time.time(); W = resolve(delete(bl, pr), 30, EX, T); print(i, pr, 'EX', EX, 'timeout' if W is None else 'SAT' if W else 'UNSAT', sorted(map(len, W)) if W else '', f'{time.time()-t:.0f}s', flush=True)
        if W: json.dump({'weeks': W}, open(f'des/r32_e{EX}_{i}.json', 'w'))
