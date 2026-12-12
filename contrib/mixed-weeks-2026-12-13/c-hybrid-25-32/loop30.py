"""30 bowlers, 1/2/8: delete each matched pair of v32_1-0-10, re-resolve the blocks into weeks of <= MAXG groups (random SAT), then anneal
exact lanes on each requested number of lane pairs. usage: loop30.py lanean outprefix secs tens seed"""
import json, sys, os, random, subprocess, time, itertools
from pysat.solvers import Solver
from pysat.card import CardEnc
B, pre, T = sys.argv[1], sys.argv[2], float(sys.argv[3]); TENS = int(sys.argv[4]); rng = random.Random(int(sys.argv[5]))  # TENS = weeks allowed ten groups
d = json.load(open('../../../hybrid/files/v32_1-0-10.json')); W0 = [[g for e in wk if e for g in (e['wrapped'] if isinstance(e, dict) else [e])] for wk in d['weeks']]
pairs = [g for w in W0 for g in w if len(g) == 2]; R = 11; best = {}
def resolve(bl, cap):
    nb = len(bl); x = lambda b, w: b * R + w + 1; top = nb * R; c = []
    def am(l, k=1):
        nonlocal top
        e = CardEnc.atmost(l, k, top_id=top, encoding=1); top = max(top, e.nv); c.extend(e.clauses)
    for b in range(nb): l = [x(b, w) for w in range(R)]; c.append(l); am(l)
    for p in range(1, 31):
        th = [b for b in range(nb) if p in bl[b]]
        for w in range(R): l = [x(b, w) for b in th]; c.append(l); am(l)
    for w in range(R): am([x(b, w) for b in range(nb)], 10 if w < cap else 9)
    for w in range(R): am([x(b, w) for b in range(nb) if len(bl[b]) == 3], 9)   # ten trios cannot be wrapped
    M = list(range(1, top + 1)); rng.shuffle(M); M = [0] + M; sg = [rng.choice((-1, 1)) for _ in M]
    c = [[(1 if l > 0 else -1) * sg[abs(l)] * M[abs(l)] for l in k] for k in c]; rng.shuffle(c)
    s = Solver('cadical195', bootstrap_with=c)
    if not s.solve(): return None
    z = set(s.get_model()); return [[bl[b] for b in range(nb) if x(b, w) * 0 + M[x(b, w)] * sg[x(b, w)] in z] for w in range(R)]
t0 = time.time(); n = 0; dead = set(); low = {}
while time.time() - t0 < T and len(dead) < 16:
    i = rng.randrange(16)
    if i in dead: continue
    pr = pairs[i]; m = {p: k + 1 for k, p in enumerate(p for p in range(1, 33) if p not in pr)}
    bl = [[m[p] for p in g if p in m] for w in W0 for g in w if set(g) != set(pr)]; W = resolve(bl, TENS)
    if not W: dead.add(i); print(pr, 'no weeks with', TENS, 'tens', flush=True); continue
    n += 1; json.dump({'weeks': W}, open(pre + '.tmp', 'w'))
    for q, need in ((9, sum(len(w) > 9 for w in W)),):
        if best.get(q) is not None and best[q] <= need: continue
        r = subprocess.run([sys.executable, 'lanean.py', B, pre + '.tmp', f'{pre}_{q}lp_{need}wr.json', str(q), str(need), '60',
            f'Delete matched pair {pr} from hybrid/files/v32_1-0-10.json, re-sort the remaining groups into weeks of at most ten groups (SAT), then anneal exact lanes.'], capture_output=True, text=True)
        print(n, pr, sorted(len(w) for w in W), q, r.stderr.strip()[-60:], f'{time.time()-t0:.0f}s', flush=True)
        if os.environ.get('ALLOW'):
            o = int(r.stderr.split()[-1]); f = f'{pre}_{q}lp_{need}wr.json'
            if o < low.get((q, need), 99): low[q, need] = o; os.replace(f, f.replace('.json', f'_{o}off.json'))
            if o == 0: best[q] = need
        elif r.returncode == 0: best[q] = need
