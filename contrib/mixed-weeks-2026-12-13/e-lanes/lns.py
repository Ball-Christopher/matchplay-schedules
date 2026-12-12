"""Improve a season with lanes: repeatedly free K random weeks (groups may move between those weeks and between
lane pairs) and re-solve with CP-SAT, accepting equal or better. usage: lns.py in.json out.json SECONDS SEED K STEP_SECONDS WORKERS"""
import json, sys, time, random
from ortools.sat.python import cp_model
from lanes_util import parts, positions
src, out, tot, seed, K, ss, nw = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6]), int(sys.argv[7])
d = json.load(open(src)); v = d['players']; G = d['lane_pairs']; W = d['weeks']; R = len(W); lo, hi = R // G, -(-R // G); rng = random.Random(seed)
P = {(w, L): [list(g) for g in parts(e)] for w, wk in enumerate(W) for L, e in enumerate(wk)}
def offs(P):
    c = {p: [0] * G for p in range(1, v + 1)}
    for (w, L), gs in P.items():
        for g in gs:
            for p in g: c[p][L] += 1
    return c, sum(any(not lo <= x <= hi for x in c[p]) for p in c), sum(max(0, x - hi, lo - x) for p in c for x in c[p])
def wraps(P): return sum(len(g) == 2 for g in P.values())
c, cur, dv = offs(P); w0 = wraps(P); t0 = time.time(); n = 0; print(src, 'start off', cur, 'dev', dv, 'wraps', w0, flush=True)
def save(): json.dump({'players': v, 'lane_pairs': G, 'weeks': positions([[None if not P[w, L] else P[w, L][0] if len(P[w, L]) == 1 else {'wrapped': P[w, L]} for L in range(G)] for w in range(R)]), 'lane_bowlers_off': cur}, open(out, 'w'))
save()
while time.time() - t0 < tot and cur:
    n += 1; ws = rng.sample(range(R), K); B = [g for w in ws for L in range(G) for g in P[w, L]]; m = cp_model.CpModel()
    base = {p: c[p][:] for p in c}
    for w in ws:
        for L in range(G):
            for g in P[w, L]:
                for p in g: base[p][L] -= 1
    z = {(i, w, L): m.NewBoolVar('') for i in range(len(B)) for w in ws for L in range(G)}; k = 0
    for w in ws:
        for L in range(G):
            for g in P[w, L]:
                for w2 in ws:
                    for L2 in range(G): m.AddHint(z[k, w2, L2], int((w2, L2) == (w, L)))
                k += 1
    for i in range(len(B)): m.AddExactlyOne(z[i, w, L] for w in ws for L in range(G))
    at = {p: [i for i, g in enumerate(B) if p in g] for p in c}
    for p in at:
        for w in ws: m.AddExactlyOne(z[i, w, L] for i in at[p] for L in range(G))
    two = any(len(g) == 2 for g in B); dw = []
    for w in ws:
        for L in range(G):
            if not two: m.AddAtMostOne(z[i, w, L] for i in range(len(B))); continue
            b = m.NewBoolVar(''); dw.append(b)
            m.Add(sum((1 if len(B[i]) == 2 else 2) * z[i, w, L] for i in range(len(B))) <= 2); m.Add(sum(z[i, w, L] for i in range(len(B))) <= 1 + b)
    if two: m.Add(sum(dw) <= sum(len(P[w, L]) == 2 for w in ws for L in range(G)))
    bad = []; dev = []
    for p in c:
        b = m.NewBoolVar(''); bad.append(b)
        for L in range(G):
            s = base[p][L] + sum(z[i, w, L] for i in at[p] for w in ws); e = m.NewIntVar(0, R, ''); dev.append(e)
            m.Add(s <= hi + e); m.Add(s >= lo - e); m.Add(e <= R * b)
    A, Bq = rng.choice([(4, 1), (2, 1), (1, 1)]); m.Minimize(40 * A * sum(bad) + 40 * Bq * sum(dev) + sum(rng.randint(0, 3) * x for x in rng.sample(list(z.values()), min(60, len(z)))))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = ss; S.parameters.num_workers = nw; S.parameters.random_seed = rng.randrange(10**6)
    if S.Solve(m) not in (2, 4): continue
    Q = dict(P)
    for w in ws:
        for L in range(G): Q[w, L] = [B[i] for i in range(len(B)) if S.Value(z[i, w, L])]
    c2, o2, d2 = offs(Q)
    if o2 <= cur + (1 if rng.random() < .03 else 0):
        P, c = Q, c2
        if o2 < cur: cur = o2; best = min(cur, globals().get('best', 99)); save() if cur == best else None; print(src, 'off', cur, 'dev', d2, 'wraps', wraps(P), f'n={n} {time.time()-t0:.0f}s', flush=True)
        cur = o2
print(src, 'done', n, 'steps, current', cur, flush=True)
