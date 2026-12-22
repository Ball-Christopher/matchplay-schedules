"""30 bowlers, 1/2/8, one ten-group week F kept by a group of order ten (D5 or Z10) and two base weeks A, B kept by its involution tau.
Counting (README): mirror pairs {p, tau p} fix how many groups tau keeps. usage: qa.py outprefix seed problems T0 T1 steps restarts"""
import sys, random, itertools, collections, subprocess, json
pre, seed, NP = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed)
def slots(shape, fx, nfix):
    """sizes, slot involution; fx[s] = groups of size s kept by tau, without fixed bowlers"""
    sz = []; inv = []
    for s, n in zip((2, 3, 4), shape):
        f = fx.get(s, 0)
        for _ in range(f): k = len(inv); sz.append(s); inv += [k + (i ^ 1) for i in range(s)]
        assert (n - f) % 2 == 0 and (s != 3 or f == 0)
        for _ in range((n - f) // 2): k = len(inv); sz += [s, s]; inv += [k + s + i for i in range(s)] + [k + i for i in range(s)]
    return sz, inv
def close(gens):
    e = tuple(range(len(gens[0]))); S = {e}; st = [e]
    while st:
        a = st.pop()
        for g in gens:
            b = tuple(g[x] for x in a)
            if b not in S: S.add(b); st.append(b)
    return sorted(S)
def problem(rng):
    m = -1; rho = tuple(p // 5 * 5 + (p + 1) % 5 for p in range(30)); tau = tuple((p // 5 ^ 1) * 5 + (m * p) % 5 for p in range(30))
    G = close([rho, tau]); assert len(G) == 10; pid = {}; sz = []; o = 0
    for a, b in itertools.combinations(range(30), 2):
        if (a, b) not in pid:
            O = {tuple(sorted((g[a], g[b]))) for g in G}
            for q in O: pid[q] = len(sz)
            sz.append(len(O))
    cov = [0] * len(sz); d2 = [0] * 3; d4 = [0] * 3; F = []
    # F: doubles orbit on orbits 0,1; fours on 2..5, all kept by tau
    k = rng.randrange(5)
    dbl = (0, tau[0]) if m == -1 or rng.random() < .5 else None
    i, j = rng.randrange(5), rng.randrange(5); bl = [(0, 5 + 0) if True else 0]
    # any tau-invariant orbit: double {p, tau^x p}, four {p, tau p, q, tau q} up to a rotation of the partner
    c = 0 if m == 1 else rng.randrange(5)
    D = (0, tau[c] if m == -1 else 5); H = (10, tau[10 + c] if m == -1 else 15, 20 + i, None)
    refl = [g for g in G if g[0] == D[1]][0]; four = (10, refl[10], 20 + i, refl[20 + i])
    for b in (D, four):
        O = {tuple(sorted(g[p] for p in b)) for g in G}; assert len(O) == 5; F += O
        for x in O:
            for p in x: (d2 if len(b) == 2 else d4)[p // 10] += 1
            for q in itertools.combinations(x, 2): cov[pid[q]] += 1
    if any(c > s for c, s in zip(cov, sz)): return None
    if rng.random() < .5: A, B, f = (0, 2, 6), (2, 2, 5), rng.choice(((0, 5), (2, 3), (4, 1))); fa, fb = {4: f[0]}, {4: f[1], 2: 2}
    else: A, B, f = (1, 0, 7), (1, 4, 4), rng.choice(((1, 4), (3, 2), (5, 0))); fa, fb = {4: f[0], 2: 1}, {4: f[1], 2: 1}
    t2 = [(10 - x) / 5 for x in d2]; t4 = [(80 - x) / 5 for x in d4]; tc = [(s - x) / 5 for s, x in zip(sz, cov)]
    if any(x != int(x) for x in t2 + t4 + tc): return None
    out = [f'30 {len(sz)} 3 2'] + [' '.join(str(pid[tuple(sorted((a, b)))] if a != b else 0) for b in range(30)) for a in range(30)]
    out += [' '.join(str(int(x)) for x in l) for l in (tc, [p // 10 for p in range(30)], t2, t4)]
    for shape, fx in ((A, fa), (B, fb)):
        s, inv = slots(shape, fx, 0); X = [None] * 30; reps = [p for p in range(30) if p < tau[p]]; rng.shuffle(reps); it = iter(reps)
        for i in range(30):
            if X[i] is None: X[i] = next(it); X[inv[i]] = tau[X[i]]
        out += ['1', ' '.join(map(str, tau)), f'{len(s)} ' + ' '.join(map(str, s)), ' '.join(map(str, inv)), ' '.join(map(str, X))]
    return '\n'.join(out), G, F, (m, A, f)
pr = []
while len(pr) < NP:
    p = problem(rng)
    if p: pr.append(p)
r = subprocess.run(['nice', '-n', '10', './qa', str(seed)] + sys.argv[4:8] + [pre + '.txt'], input='\n'.join(p[0] for p in pr), capture_output=True, text=True)
tal = collections.defaultdict(collections.Counter)
for l in r.stdout.splitlines():
    f = l.split()
    if 'FOUND' in l:
        _, G, F, d = pr[int(f[0]) - 1]; W = [F]
        for row in open(pre + '.txt').read().splitlines()[1:]:
            b = [tuple(map(int, x.split())) for x in row.split('|') if x.strip()]
            W += sorted({tuple(sorted(tuple(sorted(g[p] for p in x)) for x in b)) for g in G})
        json.dump({'weeks': [[[p + 1 for p in x] for x in w] for w in W], 'symmetry': f'order ten, m={d[0]}'}, open(pre + '.json', 'w')); print('FOUND', d, len(W))
    else:
        for x in f[4:]: a, b = x.split(':'); tal[pr[int(f[0]) - 1][3]][int(a)] += int(b)
for k in sorted(tal): print(k, sorted(tal[k].items()))
print(r.stderr[-500:])
