"""Lanes for fixed groups and patterns, pattern by pattern (CP-SAT).
1. every pattern except the longest: least excess on its own;
2. the longest pattern: exact season balance given the others (hard), least excess of its own.
   If step 2 is infeasible the lane pairs of the last pattern are renamed at random and it is retried.
Week order is left alone (finalize.py does that).
usage: combine.py in.json out.json seconds_short seconds_long [workers] [tries]
env SKIP1=1: trust the input lanes of the short patterns (use when they already have zero excess)."""
import sys, os, json, random
from lanelib import *
from ortools.sat.python import cp_model
src, dst, tls, tll = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
workers = int(sys.argv[5]) if len(sys.argv) > 5 else 3; tries = int(sys.argv[6]) if len(sys.argv) > 6 else 6
v, L, blocks, weeks = load(src); W = len(weeks)
st = [sum(blocks[:i]) for i in range(len(blocks))]; big = max(range(len(blocks)), key=lambda i: blocks[i])
lanes = [list(range(L)) for _ in range(W)]; report = {}
for bi, b in enumerate(blocks):
    if bi == big: continue
    if os.environ.get('SKIP1'): continue
    stt, e, bd, ln = lane_block(v, L, weeks[st[bi]:st[bi] + b], tls, workers=workers)
    print('pattern', bi + 1, b, 'weeks: excess', e, 'bound', bd, stt, flush=True); report[bi] = (e, bd, stt)
    for i in range(b): lanes[st[bi] + i] = ln[i]

def count_fixed():
    c = [[0] * L for _ in range(v + 1)]
    for w in range(W):
        if st[big] <= w < st[big] + blocks[big]: continue
        for i, g in enumerate(weeks[w]):
            for p in g: c[p][lanes[w][i]] += 1
    return c

def long_block(c, tl):
    gs = weeks[st[big]:st[big] + blocks[big]]; b = len(gs); m = cp_model.CpModel()
    x = [[[m.NewBoolVar('') for l in range(L)] for g in w] for w in gs]
    for w in x:
        for g in w: m.AddExactlyOne(g)
        for l in range(L): m.AddExactlyOne(g[l] for g in w)
    lo, hi = b // L, -(-b // L); slo, shi = W // L, -(-W // L); ex = []
    for p in range(1, v + 1):
        mine = [(w, i) for w, wk in enumerate(gs) for i, g in enumerate(wk) if p in g]
        for l in range(L):
            s = sum(x[w][i][l] for w, i in mine)
            m.Add(s + c[p][l] >= slo); m.Add(s + c[p][l] <= shi)
            if slo - c[p][l] > hi or shi - c[p][l] < lo or True:
                e = m.NewIntVar(0, b, ''); m.Add(e >= s - hi); ex.append(e)
                if lo: f = m.NewIntVar(0, b, ''); m.Add(f >= lo - s); ex.append(f)
    m.Minimize(sum(ex)); s = cp_model.CpSolver(); s.parameters.num_workers = workers; s.parameters.max_time_in_seconds = tl
    r = s.Solve(m)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return s.StatusName(r), int(s.ObjectiveValue()), s.BestObjectiveBound(), [[next(l for l in range(L) if s.Value(g[l])) for g in w] for w in x]
    return s.StatusName(r), None, None, None

rnd = random.Random(1); best = None; last = max(i for i in range(len(blocks)) if i != big)
for attempt in range(tries):
    stt, e, bd, ln = long_block(count_fixed(), tll)
    print('longest pattern, try', attempt + 1, ': excess', e, 'bound', bd, stt, flush=True)
    if e is not None and (best is None or e < best[0]): best = (e, [r[:] for r in lanes], ln, bd, stt)
    if e == 0 or (e is not None and stt == 'OPTIMAL' and attempt >= 2): break
    perm = list(range(L)); rnd.shuffle(perm)                  # rename the lane pairs of the last pattern
    for w in range(st[last], st[last] + blocks[last]): lanes[w] = [perm[l] for l in lanes[w]]
if best is None: print('no season-balanced completion found'); sys.exit(1)
e, lanes, ln, bd, stt = best
for i in range(blocks[big]): lanes[st[big] + i] = ln[i]
out = [[t for _, t in sorted(zip(lanes[w], weeks[w]))] for w in range(W)]
d = json.load(open(src))
note = ' Lanes by combine.py (CP-SAT pattern by pattern): ' + '; '.join('pattern %d excess %s (bound %s, %s)' % (bi + 1, *report[bi]) for bi in sorted(report)) + '; longest pattern excess %s (bound %s, %s) with the season balance exact.' % (e, bd, stt)
save(dst, v, blocks, out, d.get('method', '') + note)
