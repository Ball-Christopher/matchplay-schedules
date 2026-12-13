"""Large-neighbourhood search on lanes, for fixed groups, patterns and week order.
Start from a schedule whose season lane balance is exact.  Repeatedly free the lanes of
a few weeks, keep the rest, and let CP-SAT re-lane those weeks: season balance stays hard,
(100 x pattern excess + same-lane-in-consecutive-weeks) is minimised.  Never gets worse.
usage: lns_lanes.py in.json out.json seconds seed [weeks_per_step]"""
import sys, json, random, time
from lanelib import *
from ortools.sat.python import cp_model
src, dst, secs, seed = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]); K = int(sys.argv[5]) if len(sys.argv) > 5 else 4
v, L, blocks, weeks = load(src); W = len(weeks); rnd = random.Random(seed)
blk = [b for b, k in enumerate(blocks) for _ in range(k)]; st = [sum(blocks[:i]) for i in range(len(blocks))]
lanes = [list(range(L)) for _ in range(W)]                    # lanes[w][i] = lane of trio i of week w
where = [{p: i for i, g in enumerate(w) for p in g} for w in weeks]
slo, shi = W // L, -(-W // L)

def score():
    e = 0; s = 0
    for p in range(1, v + 1):
        for bi, b in enumerate(blocks):
            c = [0] * L
            for w in range(st[bi], st[bi] + b): c[lanes[w][where[w][p]]] += 1
            e += sum(max(0, x - -(-b // L)) + max(0, b // L - x) for x in c)
        s += sum(lanes[w][where[w][p]] == lanes[w - 1][where[w - 1][p]] for w in range(1, W))
    return e, s

def step(free):
    fs = set(free); m = cp_model.CpModel()
    x = {w: [[m.NewBoolVar('') for l in range(L)] for g in weeks[w]] for w in free}
    for w in free:
        for i, g in enumerate(x[w]):
            m.AddExactlyOne(g)
            for l in range(L): m.AddHint(g[l], int(lanes[w][i] == l))
        for l in range(L): m.AddExactlyOne(g[l] for g in x[w])
    obj = []
    for p in range(1, v + 1):
        tot = [0] * L; per = [[0] * L for _ in blocks]
        for w in range(W):
            if w not in fs:
                l = lanes[w][where[w][p]]; tot[l] += 1; per[blk[w]][l] += 1
        for l in range(L):
            s = sum(x[w][where[w][p]][l] for w in free); m.Add(s + tot[l] >= slo); m.Add(s + tot[l] <= shi)
            for bi, b in enumerate(blocks):
                fw = [w for w in free if blk[w] == bi]
                if not fw: continue
                sb = sum(x[w][where[w][p]][l] for w in fw) + per[bi][l]; lo, hi = b // L, -(-b // L)
                e = m.NewIntVar(0, b, ''); m.Add(e >= sb - hi); obj.append(100 * e)
                if lo: f = m.NewIntVar(0, b, ''); m.Add(f >= lo - sb); obj.append(100 * f)
        for w in free:
            for u in (w - 1, w + 1):
                if u < 0 or u >= W: continue
                if u not in fs: obj.append(x[w][where[w][p]][lanes[u][where[u][p]]])
                elif u > w:
                    for l in range(L):
                        t = m.NewBoolVar(''); m.Add(t >= x[w][where[w][p]][l] + x[u][where[u][p]][l] - 1); obj.append(t)
    m.Minimize(sum(obj)); s = cp_model.CpSolver(); s.parameters.num_workers = 1; s.parameters.max_time_in_seconds = float(STEP_T)
    r = s.Solve(m)
    if os.environ.get('DEBUG'): print(free, s.StatusName(r), m.Validate())
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        for w in free: lanes[w] = [next(l for l in range(L) if s.Value(g[l])) for g in x[w]]

import os
STEP_T = os.environ.get('STEP_T', '4')
t0 = time.time(); cur = score(); print('start', cur, flush=True); it = 0; last = t0
while time.time() - t0 < secs and cur != (0, 0):
    mode = rnd.random()
    if mode < 0.4: free = rnd.sample(range(W), min(K, W))
    elif mode < 0.7:
        b = rnd.randrange(len(blocks)); free = rnd.sample(range(st[b], st[b] + blocks[b]), min(K, blocks[b]))
    else:
        a = rnd.randrange(W); free = [w for w in range(a, min(W, a + K))]
    old = [r[:] for r in lanes]; step(sorted(free)); new = score(); it += 1
    if (100 * new[0] + new[1]) > (100 * cur[0] + cur[1]): lanes = old
    else:
        if new != cur and time.time() - last > 5: print('%.0fs step %d' % (time.time() - t0, it), new, flush=True); last = time.time()
        cur = new
print('end', cur, 'steps', it, flush=True)
out = [[t for _, t in sorted(zip(lanes[w], weeks[w]))] for w in range(W)]
d = json.load(open(src))
save(dst, v, blocks, out, d.get('method', '') + ' | lns_lanes.py: CP-SAT large-neighbourhood search on lanes (season balance kept exact), pattern excess %d.' % cur[0])
