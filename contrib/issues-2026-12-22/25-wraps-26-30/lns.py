"""Repair near-exact lanes by freeing a few weeks at a time (groups may change week and lane pair) with CP-SAT.
usage: lns.py problems.in lanefast_output index maxwraps secs seed out.json [subsecs]"""
import sys, random, json, time, itertools, collections
from ortools.sat.python import cp_model
def load(inp, res, ix):
    t = open(inp).read().split(); i = 0; P = []
    while i < len(t):
        v, R, n = map(int, t[i:i+3]); i += 3; W = []
        for _ in range(R):
            k = int(t[i]); i += 1; w = []
            for _ in range(k): s = int(t[i]); w.append(list(map(int, t[i+1:i+1+s]))); i += 1 + s
            W.append(w)
        P.append((v, R, n, W))
    L = open(res).read().split('\n'); j = next(k for k, l in enumerate(L) if l.startswith(f'{ix} wraps')); v, R, n, W = P[ix]
    G = [(g, w, l) for w in range(R) for g, l in zip(W[w], map(int, L[j+1+w].split()))]; assert len(G) == sum(map(len, W)); return v, R, n, G
def viol(G, v, R, n):
    c = collections.Counter((p, l) for g, w, l in G for p in g); lo, hi = R // n, -(-R // n); return {(p, l): max(lo - c[p, l], c[p, l] - hi) for p in range(1, v+1) for l in range(n) if not lo <= c[p, l] <= hi}
def wraps(G): return sum(k > 1 for k in collections.Counter((w, l) for g, w, l in G).values())
def step(G, K, v, R, n, mw, T, seed):
    lo, hi = R // n, -(-R // n); fix = [x for x in G if x[1] not in K]; fr = [x for x in G if x[1] in K]; m = cp_model.CpModel(); x = {}
    base = collections.Counter((p, l) for g, w, l in fix for p in g)
    for i, (g, w0, l0) in enumerate(fr):
        for w in K:
            for l in range(n): x[i, w, l] = m.NewBoolVar(''); m.AddHint(x[i, w, l], int((w, l) == (w0, l0)))
        m.AddExactlyOne(x[i, w, l] for w in K for l in range(n))
    wr = []
    for w in K:
        for p in range(1, v+1): m.AddExactlyOne(x[i, w, l] for i, (g, _, _) in enumerate(fr) if p in g for l in range(n))
        for l in range(n):
            y = m.NewBoolVar(''); wr.append(y); m.Add(sum((2 if len(g) > 2 else 1) * x[i, w, l] for i, (g, _, _) in enumerate(fr)) <= 2)
            m.Add(sum(x[i, w, l] for i, (g, _, _) in enumerate(fr) if len(g) == 2) <= 1 + y)
    m.Add(sum(wr) <= mw - wraps(fix)); sl = []
    for p in range(1, v+1):
        for l in range(n):
            e = m.NewIntVar(0, 4, ''); sl.append(e); c = base[p, l] + sum(x[i, w, l] for i, (g, _, _) in enumerate(fr) if p in g for w in K); m.Add(c + e >= lo); m.Add(c - e <= hi)
    m.Minimize(sum(sl)); s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = T; s.parameters.num_workers = 1; s.parameters.random_seed = seed
    s.parameters.randomize_search = True
    st = s.Solve(m)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None, s.StatusName(st)
    return fix + [(g, *next((w, l) for w in K for l in range(n) if s.Value(x[i, w, l]))) for i, (g, _, _) in enumerate(fr)], s.StatusName(st)
if __name__ == '__main__':
    inp, res, ix, mw, T, seed, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), sys.argv[7]; TS = float(sys.argv[8]) if len(sys.argv) > 8 else 15
    v, R, n, G = load(inp, res, ix); rng = random.Random(seed); t0 = time.time(); E = sum(viol(G, v, R, n).values()); print('start', E, 'wraps', wraps(G), flush=True); ks = 4; ch = collections.Counter()
    while E and time.time() - t0 < T:
        K = sorted(rng.sample(range(R), ks)); H, st = step(G, K, v, R, n, mw, TS, rng.randrange(1 << 30)); ch[ks, st] += 1
        if H is None: continue
        e = sum(viol(H, v, R, n).values())
        moved = {(tuple(g), w) for g, w, l in H} != {(tuple(g), w) for g, w, l in G}
        if e <= E: G = H
        if e < E: print(f'{time.time()-t0:.0f}s E {e} weeks {K} {st} moved {moved}', flush=True)
        E = min(e, E); ks = 4 if ch[ks, 'OPTIMAL'] * 2 < ch[ks, 'FEASIBLE'] else rng.choice((4, 5))
    print('end', E, wraps(G), dict(ch)); W = [[None] * n for _ in range(R)]
    for g, w, l in G: W[w][l] = g if W[w][l] is None else {'wrapped': [W[w][l], g]}
    json.dump({'players': v, 'lane_pairs': n, 'E': E, 'wrapped_lanes': wraps(G), 'weeks': W}, open(out, 'w'))
