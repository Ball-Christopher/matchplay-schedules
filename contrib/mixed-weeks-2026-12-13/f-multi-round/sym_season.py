"""Exact lanes over L copies of one round: the same lane layout x is used in every round, under random relabellings of
bowlers and lane pairs, so only one round has to be searched (symsa.cpp, annealing). usage: sym_season.py ROUND L [seconds per try] [tries] [seed]  (saves vN_..json like make_all.py)"""
import sys, json, os, random, subprocess
from collections import defaultdict, Counter
from build_season import load, dump, relay, positions, HERE, ROOT
import check_multi
spec, L = sys.argv[1], int(sys.argv[2]); sec = float(sys.argv[3]) if len(sys.argv) > 3 else 30; tries = int(sys.argv[4]) if len(sys.argv) > 4 else 10; seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
W, v, n, _ = load(spec); n = int(os.environ.get('LANES', n)); R = len(W); rng = random.Random(seed); asym = any(s for w in W for _, g, s in w)
def perms():
    """1, f, f^2, .. for a random relabelling f with cycles of length L (longer cycles would force many bowlers to have
    the same lane counts), chosen to repeat as few groups as possible"""
    gs = [frozenset(g) for w in W for _, g, _ in w]; base = Counter(gs)
    def powers(o):
        f = {p: p for p in range(1, v + 1)}
        for i in range(0, v - v % L, L):
            for j in range(L): f[o[i + j]] = o[i + (j + 1) % L]
        out = [f]
        while len(out) < L - 1: out.append({p: f[out[-1][p]] for p in f})
        return out
    cost = lambda o: sum((1 if len(g) == 2 else 3) for f in powers(o) for g in gs if base[frozenset(f[q] for q in g)])
    o = rng.sample(range(1, v + 1), v); c = cost(o)
    for _ in range(3000):
        if not c: break
        i, j = rng.sample(range(v), 2); o[i], o[j] = o[j], o[i]; c2 = cost(o)
        if c2 <= c: c = c2
        else: o[i], o[j] = o[j], o[i]
    return o
for k in range(tries):
    o = perms(); q = rng.sample(range(n), n); sg = list(range(n))
    for i in range(0, n - n % L, L):           # lane relabelling: cycles of length L, so uneven lane totals can even out
        for j in range(L): sg[q[i + j]] = q[i + (j + 1) % L]
    W = [relay(w, n) for w in W]
    inp = f"{v} {n} {L} {R}\n{' '.join(str(p - 1) for p in o)}\n{' '.join(map(str, sg))}\n" + ''.join(f"{len(w)}\n" + ''.join(f"{l} {len(g)} {' '.join(str(p - 1) for p in g)}\n" for l, g, s in w) for w in W)
    out = subprocess.run(['nice', '-n', '10', os.environ['SYMSA_BIN'], str(seed * 100 + k), str(sec), os.environ.get('WM', '0.5')], input=inp, stdout=subprocess.PIPE, text=True).stdout.split('\n')
    cost = float(out[0].split()[0]); print(spec, L, 'try', k, 'cost, repeats:', out[0], flush=True)
    o = [int(x) + 1 for x in out[1].split()]; lanes = [list(map(int, l.split())) for l in out[2:2 + R]]
    f = {p: p for p in range(1, v + 1)}
    for i in range(0, v - v % L, L):
        for j in range(L): f[o[i + j]] = o[i + (j + 1) % L]
    ph = [list(range(1, v + 1))]; pi = [list(range(n))]
    for _ in range(L - 1): ph.append([f[p] for p in ph[-1]]); pi.append([sg[l] for l in pi[-1]])
    weeks = [[(pi[r][lanes[t][i]], [ph[r][p - 1] for p in g], sc and [sorted((ph[r][a - 1], ph[r][b - 1])) for a, b in sc]) for i, (_, g, sc) in enumerate(w)] for r in range(L) for t, w in enumerate(W)]
    for K in (2, 3, 4):
        new = positions.assign([[g for _, g, _ in w if len(g) == K] for w in weeks], K)
        for w, nw in zip(weeks, new):
            q = iter(nw)
            for i, (l, g, sc) in enumerate(w):
                if len(g) == K: w[i] = (l, next(q), sc)
    out = []
    for w in weeks:
        row = [None] * n
        for l, g, sc in w:
            e = {'group': g, 'scored': sc} if sc else g; row[l] = e if row[l] is None else {'wrapped': [row[l], g]}
        out.append(row)
    d = {'players': v, 'lane_pairs': n, 'lambda': L, 'blocks': [R] * L, 'rounds': [spec] * L, 'method': 'One-meeting rounds (`rounds`) joined by sym_season.py: every round uses the same lane layout under random relabellings of bowlers and lane pairs; the layout was found by annealing (symsa.cpp); positions by equitable edge-colouring (tools/positions.py).', 'weeks': out}
    f2 = os.environ['TMP_OUT'] + f'/sym{os.getpid()}.json'; dump(d, f2); r = check_multi.check(f2)
    name = f"v{v}_{r['weeks']}w_{'-'.join(map(str, r['mix_1_2_3'][0]))}{'_asym' if asym else ''}.json"; print(json.dumps(r), flush=True)
    old = check_multi.check(HERE + '/' + name) if os.path.exists(HERE + '/' + name) else None
    key = lambda r: (not r['valid'], r['lanes_off'], sum(r['lanes_off_after_blocks']), sum(r['repeated_groups'].values()))
    if old is None or key(r) < key(old): os.replace(f2, HERE + '/' + name)
    if r['lanes_off'] == 0: break
