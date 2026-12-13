"""Lanes for a whole round at once (CP-SAT), keeping groups, patterns and week order.
Hard: season balance (each bowler on each lane pair floor/ceil of weeks/L times) and
nobody on the same lane pair in consecutive weeks (also across pattern boundaries;
env NOSTAY=soft counts them in the objective instead, NOSTAY=0 drops this, to be repaired afterwards by reordering weeks with anneal).
Minimised: excess visits inside the patterns; with WALK=1 then also total |lane change|
at that excess.
usage: lanes_joint.py in.json out.json seconds [workers]   (env ZERO=1: demand zero excess)"""
import sys, os, json
from lanelib import *
from ortools.sat.python import cp_model
src, dst, tl = sys.argv[1], sys.argv[2], float(sys.argv[3]); workers = int(sys.argv[4]) if len(sys.argv) > 4 else 4
v, L, blocks, weeks = load(src); W = len(weeks)
zero = os.environ.get('ZERO') == '1'
budget = [int(x) for x in os.environ['BUDGET'].split(',')] if os.environ.get('BUDGET') else None   # e.g. BUDGET=0,6,2 : feasibility with at most that excess in each pattern

def solve(fix_excess=None, walk=False, hint=None, tl=tl):
    m = cp_model.CpModel()
    x = [[[m.NewBoolVar('') for l in range(L)] for g in w] for w in weeks]
    for w in x:
        for g in w: m.AddExactlyOne(g)
        for l in range(L): m.AddExactlyOne(g[l] for g in w)
    if not walk:
        for l in range(L): m.Add(x[0][l][l] == 1)      # lane names are arbitrary: pin week 1
    if hint:
        for w in range(W):
            for i in range(L):
                for l in range(L): m.AddHint(x[w][i][l], int(hint[w][i] == l))
    where = [{p: i for i, g in enumerate(w) for p in g} for w in weeks]
    lo, hi = W // L, -(-W // L); ex = []; bex = [[] for _ in blocks]; stays = []
    for p in range(1, v + 1):
        for l in range(L):
            s = sum(x[w][where[w][p]][l] for w in range(W)); m.Add(s >= lo); m.Add(s <= hi)
        for w in range(1, W):
            if os.environ.get('NOSTAY', '1') == 'soft':       # count them instead: objective = 100*excess + stays
                for l in range(L):
                    t_ = m.NewBoolVar(''); m.Add(t_ >= x[w - 1][where[w - 1][p]][l] + x[w][where[w][p]][l] - 1); stays.append(t_)
                continue
            if os.environ.get('NOSTAY', '1') != '1': break
            for l in range(L): m.AddAtMostOne([x[w - 1][where[w - 1][p]][l], x[w][where[w][p]][l]])
        a = 0
        for bi, b in enumerate(blocks):
            blo, bhi = b // L, -(-b // L)
            for l in range(L):
                s = sum(x[w][where[w][p]][l] for w in range(a, a + b))
                if zero or fix_excess == 0 or (budget and budget[bi] == 0):
                    m.Add(s >= blo); m.Add(s <= bhi)
                else:
                    e = m.NewIntVar(0, b, ''); m.Add(e >= s - bhi); ex.append(e); bex[bi].append(e)
                    if blo: f = m.NewIntVar(0, b, ''); m.Add(f >= blo - s); ex.append(f); bex[bi].append(f)
            a += b
    obj = sum(ex) if ex else 0
    if budget and not walk:                      # pure feasibility: excess of each pattern within its budget
        for bi in range(len(blocks)):
            if bex[bi]: m.Add(sum(bex[bi]) <= budget[bi])
        ex_obj = os.environ.get('MINIMISE') == '1'      # with BUDGET: also minimise under those caps
    else: ex_obj = True
    if walk:
        if ex: m.Add(sum(ex) <= fix_excess)
        pos = [[m.NewIntVar(0, L - 1, '') for p in range(v + 1)] for w in range(W)]
        d = []
        for w in range(W):
            for p in range(1, v + 1):
                m.Add(pos[w][p] == sum(l * x[w][where[w][p]][l] for l in range(L)))
                if w:
                    t = m.NewIntVar(0, L - 1, ''); m.AddAbsEquality(t, pos[w][p] - pos[w - 1][p]); d.append(t)
        m.Minimize(sum(d))
    elif ex and ex_obj: m.Minimize(100 * obj + sum(stays) if stays else obj)
    s = cp_model.CpSolver(); s.parameters.num_workers = workers; s.parameters.max_time_in_seconds = tl
    s.parameters.log_search_progress = bool(os.environ.get('LOG'))
    r = s.Solve(m)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return s.StatusName(r), None, None, None
    lanes = [[next(l for l in range(L) if s.Value(g[l])) for g in w] for w in x]
    return s.StatusName(r), (sum(s.Value(e) for e in ex) if ex else 0), s.BestObjectiveBound(), lanes

st, e, bd, lanes = solve(hint=[list(range(L)) for _ in range(W)])   # the input lanes as a starting hint
print(src, 'excess', st, e, 'bound', bd, flush=True)
if lanes is None: sys.exit(1)
if os.environ.get('WALK') == '1':
    st2, e2, bd2, l2 = solve(fix_excess=e, walk=True, hint=lanes, tl=float(os.environ.get('WALKT', tl)))
    print('walk pass', st2, flush=True)
    if l2: lanes = l2
out = [[t for _, t in sorted(zip(lanes[w], weeks[w]))] for w in range(W)]
d = json.load(open(src))
save(dst, v, blocks, out, d.get('method', '') + ' | lanes_joint.py: %s excess %s (bound %s)' % (st, e, bd))
