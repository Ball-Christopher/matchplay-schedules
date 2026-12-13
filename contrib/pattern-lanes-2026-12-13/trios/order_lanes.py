"""Small rounds only (12 bowlers): try many orders of the patterns and of the weeks inside them;
for each order CP-SAT lanes the whole round with season balance exact and nobody on the same
lane pair in consecutive weeks (both hard), minimising pattern excess.  Keeps the best by
(excess, weeks above spread 2, couples in consecutive weeks).
usage: order_lanes.py in.json out.json tries seconds_per_try seed"""
import sys, json, random, itertools
from collections import Counter
from lanelib import *
from ortools.sat.python import cp_model
src, dst, tries, tl, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
v, L, blocks0, weeks0 = load(src); W = len(weeks0); rnd = random.Random(seed)
st0 = [sum(blocks0[:i]) for i in range(len(blocks0))]

def pairstats(weeks):
    met = Counter(); last = {}; con = 0; over = 0; at2 = 0
    for w, wk in enumerate(weeks):
        for t in wk:
            for p in itertools.combinations(t, 2):
                met[p] += 1; con += last.get(p) == w - 1; last[p] = w
        vals = [met[p] for p in itertools.combinations(range(1, v + 1), 2)]; s = max(vals) - min(vals); over += s > 2; at2 += s == 2
    return over, con, at2

def lanes_for(weeks, blocks):
    m = cp_model.CpModel(); x = [[[m.NewBoolVar('') for l in range(L)] for g in w] for w in weeks]
    for w in x:
        for g in w: m.AddExactlyOne(g)
        for l in range(L): m.AddExactlyOne(g[l] for g in w)
    for l in range(L): m.Add(x[0][l][l] == 1)
    where = [{p: i for i, g in enumerate(w) for p in g} for w in weeks]; ex = []
    for p in range(1, v + 1):
        for l in range(L):
            s = sum(x[w][where[w][p]][l] for w in range(W)); m.Add(s >= W // L); m.Add(s <= -(-W // L))
            for w in range(1, W): m.AddAtMostOne([x[w - 1][where[w - 1][p]][l], x[w][where[w][p]][l]])
        a = 0
        for b in blocks:
            for l in range(L):
                s = sum(x[w][where[w][p]][l] for w in range(a, a + b))
                e = m.NewIntVar(0, b, ''); m.Add(e >= s - -(-b // L)); ex.append(e)
                if b // L: f = m.NewIntVar(0, b, ''); m.Add(f >= b // L - s); ex.append(f)
            a += b
    m.Minimize(sum(ex)); s = cp_model.CpSolver(); s.parameters.num_workers = 1; s.parameters.max_time_in_seconds = tl
    r = s.Solve(m)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return int(s.ObjectiveValue()), s.StatusName(r), [[t for _, t in sorted(zip([next(l for l in range(L) if s.Value(g[l])) for g in x[w]], weeks[w]))] for w in range(W)]

best = None; infeasible = 0
for k in range(tries):
    order = list(range(len(blocks0))); rnd.shuffle(order); weeks = []
    for b in order:
        ws = weeks0[st0[b]:st0[b] + blocks0[b]]; rnd.shuffle(ws); weeks += ws
    blocks = [blocks0[b] for b in order]; over, con, at2 = pairstats(weeks)
    if over: continue
    if best and con > best[0][2] + 2: continue
    r = lanes_for(weeks, blocks)
    if r is None: infeasible += 1; continue
    key = (r[0], over, con, at2)
    print(k, blocks, 'excess', r[0], r[1], 'consecutive-week couples', con, 'weeks at spread 2:', at2, flush=True)
    if best is None or key < best[0]: best = (key, blocks, r[2], r[1])
print('orders with no stay-free season-balanced lanes:', infeasible)
d = json.load(open(src))
save(dst, v, best[1], best[2], d.get('method', '') + ' | order_lanes.py: random week orders, each laned by CP-SAT with exact season balance and no same lane pair in consecutive weeks; best pattern excess %d (%s for that order).' % (best[0][0], best[3]))
