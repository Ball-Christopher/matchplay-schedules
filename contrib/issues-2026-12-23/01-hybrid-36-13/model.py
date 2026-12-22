"""Season text (0-based groups) + optional symmetry -> lane model for pt.cpp.
usage: model.py season.txt out.mod [perm.txt|- fixed_lanes]
perm: a permutation of the bowlers of prime order q without kept bowlers, that keeps the season. Lane pairs: `fixed_lanes` kept, the rest in cycles of q.
Counters are (bowler cycle, lane pair). A component is a set of places and as many pieces (some empty); a piece in place s with turn r adds to a list of counters.
The .map file next to it says which group goes to which lane pair for each choice (JSON), for expand.py."""
import sys, json
def load(f):
    t = list(map(int, open(f).read().split())); v, n, R = t[:3]; i = 3; W = []
    for _ in range(R):
        m = t[i]; i += 1; w = []
        for _ in range(m):
            k = t[i]; w.append(t[i+1:i+1+k]); i += k + 1
        W.append(w)
    return v, n, R, W
def build(v, n, R, W, g=None, F=0):
    if g is None: g = list(range(v)); F = n
    q = 1; x = g[0]
    while x != 0: x = g[x]; q += 1
    pw = [list(range(v))]
    for _ in range(q - 1): pw.append([g[x] for x in pw[-1]])
    cls = [-1]*v; sh = [0]*v; nc = 0
    for i in range(v):
        if cls[i] < 0:
            for k in range(q): cls[pw[k][i]] = nc; sh[pw[k][i]] = k
            nc += 1
    if q == 1: F = n
    lam = lambda l, k: l if l < F else F + (l-F)//q*q + ((l-F) % q + k) % q
    ix = {frozenset(x): (w, i) for w in range(R) for i, x in enumerate(W[w])}
    img = lambda w, i, k: ix[frozenset(pw[k][x] for x in W[w][i])]
    comps = []; done = set()
    def add(slots, turns, pieces, w, wrap):  # slots: list of base lanes; pieces: (i, kept)
        P = []; M = []
        while len(pieces) < len(slots): pieces.append(None)
        for p in pieces:
            for s in slots:
                for r in range(turns):
                    l = lam(s, r); c = []; m = []
                    if p is not None:
                        i, kept = p
                        for x in W[w][i]:
                            if kept and sh[x]: continue
                            c.append(cls[x]*n + lam(l, -sh[x] % q))
                        for k in range(1 if kept else q):
                            w2, i2 = img(w, i, k); m.append((w2, i2, lam(l, k)))
                    P.append(c); M.append(m)
        comps.append(dict(ns=len(slots), turns=turns, contrib=P, moves=M))
    for w in range(R):
        if w in done: continue
        orb = {img(w, 0, k)[0] for k in range(q)}; done |= orb; dbl = all(len(x) == 2 for x in W[w])
        if len(orb) == q:
            sl = list(range(n)) * (2 if dbl else 1); add(sl, 1, [(i, False) for i in range(len(W[w]))], w, dbl)
        else:
            kept = [i for i in range(len(W[w])) if img(w, i, 1) == (w, i)]; mv = []; seen = set(kept)
            for i in range(len(W[w])):
                if i not in seen: mv.append((i, False)); seen |= {img(w, i, k)[1] for k in range(q)}
            assert len(kept) <= F, (w, 'kept groups', len(kept)); 
            if kept: add(list(range(F)), 1, [(i, True) for i in kept], w, dbl)
            sl = list(range(F, n, q)) * (2 if dbl else 1); assert len(mv) <= len(sl), (w, 'cycles', len(mv)); add(sl, q, mv, w, dbl)
    return dict(v=v, n=n, R=R, q=q, nc=nc, ctr=nc*n, comps=comps)
def write(m, f):
    with open(f, 'w') as h:
        print(m['ctr'], len(m['comps']), m['nc'], file=h)
        for c in m['comps']:
            print(c['ns'], c['turns'], file=h)
            for x in c['contrib']: print(len(x), *x, file=h)
    json.dump(m, open(f + '.map', 'w'))
if __name__ == '__main__':
    v, n, R, W = load(sys.argv[1]); g = None; F = 0
    if len(sys.argv) > 3 and sys.argv[3] != '-': g = list(map(int, open(sys.argv[3]).read().split())); F = int(sys.argv[4])
    m = build(v, n, R, W, g, F); write(m, sys.argv[2]); print('order', m['q'], 'counters', m['ctr'], 'components', [(c['ns'], c['turns']) for c in m['comps']])
