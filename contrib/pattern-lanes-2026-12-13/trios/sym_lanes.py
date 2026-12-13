"""Lanes for a design with a cyclic automorphism x -> x+1 (bowler = n*class + x + 1),
with the lane pairs in tracks of n that rotate with it.

Weeks fall into orbits under the automorphism.  In an orbit of n weeks the lanes rotate
(the trio on lane g of the base week moves to lane g+1 each step), so only the base
week's lanes are unknown; an invariant week has free lanes.  That shrinks the lane
problem enough for CP-SAT to settle it.  Season balance is hard; the excess inside the
patterns is minimised (ZERO=1 demands zero).  Groups, patterns and week order are kept.
The answer is the best within this rotating family, not over all lane assignments.
FIXORBITS=1 keeps the input lanes of the developed weeks and re-lanes only the invariant weeks
(a much smaller problem; use it first, then free everything with the result as the hint).
usage: sym_lanes.py in.json out.json n seconds [workers]"""
import sys, os, json
from lanelib import *
from ortools.sat.python import cp_model
src, dst, n, tl = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]); workers = int(sys.argv[5]) if len(sys.argv) > 5 else 3
v, L, blocks, weeks = load(src); W = len(weeks); assert L % n == 0
sig = lambda p: ((p - 1) // n) * n + ((p - 1) % n + 1) % n + 1
rot = lambda l, i: (l // n) * n + (l % n + i) % n
key = lambda w: frozenset(w)
idx = {key(w): i for i, w in enumerate(weeks)}
blk = [b for b, k in enumerate(blocks) for _ in range(k)]
m = cp_model.CpModel()
lane = [None] * W          # lane[w][trio] = list of L bool vars
invariant = [False] * W; orbits = []
def shift(w): return [tuple(sorted(sig(p) for p in t)) for t in w]
for w0 in range(W):
    if lane[w0] is not None: continue
    z = {t: [m.NewBoolVar('') for l in range(L)] for t in weeks[w0]}
    for t in z: m.AddExactlyOne(z[t])
    for l0, t in enumerate(weeks[w0]):               # hint: the input lanes
        for l in range(L):
            if not os.environ.get('HARD') and not os.environ.get('ZERO') and not os.environ.get('STAGE') and not os.environ.get('NOHINT'): m.AddHint(z[t][l], int(l == l0))
    for l in range(L): m.AddExactlyOne(z[t][l] for t in z)
    lane[w0] = z; cur = weeks[w0]; cur_of = {t: t for t in cur}; i = 0
    while True:
        nxt = shift(cur); i += 1
        if key(nxt) not in idx: sys.exit('the weeks are not closed under the automorphism')
        w1 = idx[key(nxt)]
        if w1 == w0: break
        base_of = {tuple(sorted(sig(p) for p in t)): cur_of[t] for t in cur}
        lane[w1] = {t: [z[base_of[t]][rot(l, -i)] for l in range(L)] for t in weeks[w1]}
        cur, cur_of = weeks[w1], base_of
    orbit_len = i
    members = [w for w in range(W) if lane[w] is not None and not any(w in o for o in orbits)]
    orbits.append(members)
    if orbit_len == 1: invariant[w0] = True
    if orbit_len > 1 and os.environ.get('FIXORBITS') == '1':      # keep the input lanes of the developed weeks, re-lane only the invariant weeks
        for l0, t in enumerate(weeks[w0]): m.Add(z[t][l0] == 1)
    if orbit_len not in (1, n): sys.exit('unexpected orbit length %d' % orbit_len)
where = [{p: t for t in w for p in t} for w in weeks]
slo, shi = W // L, -(-W // L); ex = []
stage = os.environ.get('STAGE', '')
# STAGE=1: only the developed weeks: inside every pattern a bowler's lanes in developed weeks are all different
#          (exactly once each when they fill L weeks), and a full orbit of L weeks is exact.  No objective.
# STAGE=2: developed weeks kept as given (use with FIXORBITS=1); the invariant weeks get all-different lanes per bowler.
if stage:
    for p in range(1, v + 1):
        for l in range(L):
            if stage == '1':
                a = 0
                for b in blocks:
                    ws = [w for w in range(a, a + b) if not invariant[w]]; a += b
                    if not ws: continue
                    s = sum(lane[w][where[w][p]][l] for w in ws)
                    if len(ws) >= L: m.Add(s >= 1)
                    if len(ws) <= L: m.Add(s <= 1)
                for o in orbits:
                    if len(o) == L: m.Add(sum(lane[w][where[w][p]][l] for w in o) == 1)
            if stage == '2': m.AddAtMostOne(lane[w][where[w][p]][l] for w in range(W) if invariant[w])
zero = os.environ.get('ZERO') == '1'
hard = os.environ.get('HARD', '').split(',')        # e.g. HARD=1,3 : zero excess demanded in patterns 1 and 3, minimised in the rest
for p in range(1, v + 1):
    if stage == '1': break
    for l in range(L):
        s = sum(lane[w][where[w][p]][l] for w in range(W)); m.Add(s >= slo); m.Add(s <= shi)
    a = 0
    for bi, b in enumerate(blocks):
        lo, hi = b // L, -(-b // L)
        for l in range(L):
            s = sum(lane[w][where[w][p]][l] for w in range(a, a + b))
            if zero or str(bi + 1) in hard: m.Add(s >= lo); m.Add(s <= hi)
            else:
                e = m.NewIntVar(0, b, ''); m.Add(e >= s - hi); ex.append(e)
                if lo: f = m.NewIntVar(0, b, ''); m.Add(f >= lo - s); ex.append(f)
        a += b
if ex: m.Minimize(sum(ex))
sv = cp_model.CpSolver(); sv.parameters.num_workers = workers; sv.parameters.max_time_in_seconds = tl
sv.parameters.log_search_progress = bool(os.environ.get('LOG')); sv.parameters.symmetry_level = 0; sv.parameters.random_seed = int(os.environ.get('SEED', '1'))
r = sv.Solve(m)
st = sv.StatusName(r)
if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): print(src, 'sym_lanes', st); sys.exit(1)
e = int(sv.ObjectiveValue()) if ex else 0; bd = sv.BestObjectiveBound() if ex else 0
print(src, 'sym_lanes: excess', e, 'bound (rotating family)', bd, st, 'time %.0f' % sv.WallTime(), flush=True)
out = []
for w in range(W):
    row = [None] * L
    for t in weeks[w]: row[next(l for l in range(L) if sv.Value(lane[w][t][l]))] = t
    out.append(row)
d = json.load(open(src))
save(dst, v, blocks, out, d.get('method', '') + ' | Lanes by sym_lanes.py (rotating lanes in the week orbits of x -> x+1 mod %d, free lanes in invariant weeks; CP-SAT, season balance hard): pattern excess %d, bound within that family %s (%s).' % (n, e, bd, st))
