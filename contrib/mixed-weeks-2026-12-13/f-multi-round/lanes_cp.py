"""Exact lanes for a built season by CP-SAT, groups and labels fixed. usage: lanes_cp.py FILE seconds [free_rounds e.g. 2,3]
Free rounds get new lane pairs (default all); the others keep theirs. Rewrites FILE when an exact layout is found."""
import sys, json, os
from collections import defaultdict
from ortools.sat.python import cp_model
from build_season import load, dump, positions, HERE, ROOT
import check_multi
f, sec = sys.argv[1], float(sys.argv[2]); d = json.load(open(f)); v, n, bl = d['players'], d['lane_pairs'], d['blocks']
free = set(map(int, sys.argv[3].split(','))) if len(sys.argv) > 3 else set(range(1, len(bl) + 1))
W = load(os.path.abspath(f))[0]; R = len(W); ends = [sum(bl[:i + 1]) for i in range(len(bl))]
m = cp_model.CpModel(); x = {}; cnt = defaultdict(list)
for t, w in enumerate(W):
    r = next(i for i, e in enumerate(ends) if t < e) + 1
    for i, (l0, g, s) in enumerate(w):
        for l in range(n):
            x[t, i, l] = m.NewBoolVar('') if r in free else int(l == l0); m.AddHint(x[t, i, l], l == l0) if r in free else None
            for p in g: cnt[p, l, r].append(x[t, i, l])
        if r in free: m.AddExactlyOne(x[t, i, l] for l in range(n))
    if r in free:
        for l in range(n): m.Add(sum((2 if len(g) > 2 else 1) * x[t, i, l] for i, (_, g, s) in enumerate(w)) <= 2)
for p in range(1, v + 1):
    for l in range(n):
        for e in range(1, len(bl) + 1) if os.environ.get('CUM') else [len(bl)]:
            q = ends[e - 1]; y = [z for r in range(1, e + 1) for z in cnt[p, l, r]]
            if len(free & set(range(1, e + 1))): m.AddLinearConstraint(sum(y), q // n, -(-q // n))
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = sec; s.parameters.num_workers = 8; r = s.Solve(m); print(f, s.StatusName(r), round(s.WallTime()))
if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    out = []
    for t, w in enumerate(W):
        row = [None] * n
        for i, (_, g, sc) in enumerate(w):
            l = next(l for l in range(n) if (x[t, i, l] if isinstance(x[t, i, l], int) else s.Value(x[t, i, l])))
            full = len(g) > 2 and sc and {'group': g, 'scored': [list(c) for c in sc]}
            row[l] = (full or g) if row[l] is None else {'wrapped': [row[l], g]}
        out.append(row)
    d['weeks'] = out; d['method'] = d['method'].split(' Lanes by CP-SAT')[0] + ' Lanes by CP-SAT (lanes_cp.py).'; dump(d, f); print(json.dumps(check_multi.check(f)))
