"""Climb through week sortings: Kempe swaps between two weeks (the groups of one connected clump trade weeks) make neighbours, lanefast scores them by
the mean of several short restarts. usage: climb.py start.in lanefast_output K secs seed steps restarts outprefix"""
import sys, random, subprocess, time, json, itertools
from pysat.solvers import Solver
from pysat.card import CardEnc
from mapweeks import save
inp, res, K, T, seed, N, RS, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), sys.argv[6], sys.argv[7], sys.argv[8]; rng = random.Random(seed)
def read(fn):
    t = list(map(int, open(fn).read().split())); i = 0; P = []
    while i < len(t):
        v, R, n = t[i:i+3]; i += 3; W = []
        for _ in range(R):
            k = t[i]; i += 1; w = []
            for _ in range(k): s = t[i]; w.append(tuple(t[i+1:i+1+s])); i += 1 + s
            W.append(w)
        P.append(W)
    return P
def fits(W): return sum(max(0, len(w) - 9) for w in W) <= K and all(len(w) <= 9 or (len(w) == 10 and sum(len(g) == 2 for g in w) >= 2) for w in W)
def kempe(W):
    a, b = rng.sample(range(len(W)), 2); A, B = W[a], W[b]; owner = {p: g for g in B for p in g}; ow = {p: g for g in A for p in g}; s = rng.choice(A); X = {s}; Y = set(); st = [(s, 0)]
    while st:
        g, d = st.pop()
        for p in g:
            h = (owner if d == 0 else ow)[p]; Z = Y if d == 0 else X
            if h not in Z: Z.add(h); st.append((h, 1 - d))
    if len(X) == len(A): return None
    V = list(W); V[a] = [g for g in A if g not in X] + list(Y); V[b] = [g for g in B if g not in Y] + list(X); return V
def resort(W, k):
    """another way to sort the groups of k random weeks (SAT)"""
    S = rng.sample(range(len(W)), k); G = [g for w in S for g in W[w]]; nb = len(G); x = lambda b, w: b * k + w + 1; top = nb * k; c = []
    def am(l, m=1):
        nonlocal top
        if m >= len(l): return
        e = CardEnc.atmost(l, m, top_id=top, encoding=1); top = max(top, e.nv); c.extend(e.clauses)
    for b in range(nb): l = [x(b, w) for w in range(k)]; c.append(l); c.extend([-a, -d] for a, d in itertools.combinations(l, 2))
    for p in range(1, 31):
        th = [b for b in range(nb) if p in G[b]]
        for w in range(k): l = [x(b, w) for b in th]; c.append(l); c.extend([-a, -d] for a, d in itertools.combinations(l, 2))
        if p == 1: c.extend([x(b, w)] for w, b in enumerate(th))
    own = {g: w for w in S for g in W[w]}; one = {own[g]: i for i, g in enumerate(g for g in G if 1 in g)}; c.append([-x(b, one[own[g]]) for b, g in enumerate(G)])
    room = K - sum(max(0, len(W[w]) - 9) for w in range(len(W)) if w not in S); ex = []; D = [b for b in range(nb) if len(G[b]) == 2]
    for w in range(k):
        top += 1; y = top; ex.append(y); am([x(b, w) for b in range(nb)] + [-y], 10)
        for i in range(len(D)): c.append([-y] + [x(b, w) for b in D[:i] + D[i + 1:]])
    if room: am(ex, room)
    else: c.extend([-y] for y in ex)
    M = list(range(1, top + 1)); rng.shuffle(M); M = [0] + M; sg = [rng.choice((1, 1, -1)) for _ in M]; c2 = [[(1 if l > 0 else -1) * sg[abs(l)] * M[abs(l)] for l in q] for q in c]; rng.shuffle(c2)
    with Solver('cadical195', bootstrap_with=c2) as s:
        if not s.solve(): return None
        z = set(s.get_model())
    V = list(W)
    for i, w in enumerate(S): V[w] = [G[b] for b in range(nb) if M[x(b, i)] * sg[x(b, i)] in z]
    return V
tr = {}
key = lambda W: frozenset(frozenset(w) for w in W)
def neigh(W, m):
    for _ in range(300):
        V = kempe(W)
        if V is None or sum(max(0, len(w) - 9) for w in V) > K + 1 or max(map(len, V)) > 10: continue
        W = V; m -= 1
        if m <= 0 and fits(W): return W
    return None
def score(Q):
    s = ''.join('30 11 9\n' + ''.join(f'{len(w)} ' + ' '.join(f'{len(g)} ' + ' '.join(map(str, g)) for g in w) + '\n' for w in W) for W in Q)
    r = subprocess.run(['nice', '-n', '10', './lanefast', '0.6', '0.4', N, RS, str(rng.randrange(1 << 30)), '1', '250'], input=s, capture_output=True, text=True).stdout.split('\n'); o = []
    for j, l in enumerate(r):
        if 'best' in l: f = l.split(); o.append((float(f[6]), int(f[4]), Q[int(f[0])], [list(map(int, x.split())) for x in r[j+1:j+12]] if int(f[4]) <= 1 else None))
    return o
def keep(o):
    b = [g for w in o[2] for g in w]; la = [x for w in o[3] for x in w]; save([list(g) for g in b], la, [[list(g) for g in w] for w in o[2]], 9, K, f'{out}_E{o[1]}.json')
P = read(inp); sc = sorted((int(l.split()[4]), rng.random(), int(l.split()[0])) for l in open(res) if 'best' in l); pool = [P[i] for e, _, i in sc[:24] if fits(P[i])]; t0 = time.time(); seen = {key(W) for W in pool}
pool = sorted(score(pool), key=lambda o: o[:2])[:10]; n = len(sc); be = 9; print('start', [o[:2] for o in pool], flush=True); tm = 0
while time.time() - t0 < T:
    Q = []
    for _ in range(12):
        W = pool[min(int(rng.expovariate(0.4)), len(pool) - 1)][2]; k = rng.choice((0, 3, 4, 4, 5, 5, 6, 7)); W = resort(W, k) if k else neigh(W, rng.choice((1, 2, 3))); a = tr.setdefault(k, [0, 0]); a[W is not None] += 1
        if W and key(W) not in seen: seen.add(key(W)); Q.append(W)
    if not Q: continue
    S = score(Q); n += len(Q); pool = sorted(pool + S, key=lambda o: o[:2])[:10]; b = min(S, key=lambda o: o[1])
    if b[1] < be: be = b[1]; print(f'{time.time()-t0:.0f}s E {be} mean {b[0]}', flush=True); (keep(b) if b[1] <= 1 else None)
    if be == 0: print('FOUND'); break
    if time.time() - tm > 60: tm = time.time(); print(f'{tm-t0:.0f}s scored {n} pool', [o[:2] for o in pool[:5]], 'no/yes by k', sorted(tr.items()), flush=True)
