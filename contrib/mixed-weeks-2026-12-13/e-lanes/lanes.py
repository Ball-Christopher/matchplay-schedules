"""Lanes + positions for fixed weekly groups of a regular hybrid (CP-SAT, proven bound on bowlers off).
usage: lanes.py in.json out.json LANES TIME WORKERS [--exact] [--split] [--method TEXT]
in.json weeks: lists of groups (a group may be {"wrapped": [[a,b],[c,d]]}).
--exact: hard floor/ceil constraints (answers feasible / infeasible only).
--split: forget which 2-way matches were wrapped together and use as few wrapped lanes as the weeks allow."""
import json, sys, os
from ortools.sat.python import cp_model
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', '..', 'tools'))
from positions import assign
src, out, G, tl, nw = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
exact = '--exact' in sys.argv; method = sys.argv[sys.argv.index('--method') + 1] if '--method' in sys.argv else None
d = json.load(open(src)); W = [[g for e in wk if e for g in (e['wrapped'] if isinstance(e, dict) and '--split' in sys.argv else [e])] for wk in d['weeks']]; v = d['players']; R = len(W)
parts = lambda e: e['wrapped'] if isinstance(e, dict) else [e]
pts = lambda e: [p for g in parts(e) for p in g]
def solve(W, G, tl, nw, exact=False, seed=0, log=False):
    R = len(W); lo, hi = R // G, -(-R // G); m = cp_model.CpModel()
    y = {(w, g, L): m.NewBoolVar('') for w in range(R) for g in range(len(W[w])) for L in range(G)}
    for w in range(R):
        for g in range(len(W[w])): m.AddExactlyOne(y[w, g, L] for L in range(G))
        big = [g for g, e in enumerate(W[w]) if isinstance(e, dict) or len(e) > 2]; two = [g for g in range(len(W[w])) if g not in big]
        need = max(0, len(W[w]) - G)                          # separate 2-way matches that must share a lane pair
        if not need:
            for L in range(G): (m.AddExactlyOne if len(W[w]) == G else m.AddAtMostOne)(y[w, g, L] for g in range(len(W[w])))
            continue
        sh = []
        for L in range(G):
            b = m.NewBoolVar(''); sh.append(b)
            m.AddAtMostOne([b] + [y[w, g, L] for g in big])
            m.Add(sum(y[w, g, L] for g in big) + sum(y[w, g, L] for g in two) == 1 + b)
        m.Add(sum(sh) == need)
    w0 = max(range(R), key=lambda w: len(W[w]))
    if len(W[w0]) <= G:
        for g in range(len(W[w0])): m.Add(y[w0, g, g] == 1)
    off = []
    for p in range(1, v + 1):
        at = [(w, g) for w in range(R) for g in range(len(W[w])) if p in pts(W[w][g])]
        b = None if exact else m.NewBoolVar('')
        if b is not None: off.append(b)
        for L in range(G):
            n = sum(y[w, g, L] for w, g in at)
            c1, c2 = m.Add(n >= lo), m.Add(n <= hi)
            if b is not None: c1.OnlyEnforceIf(b.Not()); c2.OnlyEnforceIf(b.Not())
    if off: m.Minimize(sum(off))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = nw; s.parameters.random_seed = seed
    st = s.Solve(m); ok = st in (2, 4)
    laned = None
    if ok:
        laned = [[None] * G for _ in range(R)]
        for (w, g, L), x in y.items():
            if s.Value(x): laned[w][L] = W[w][g] if laned[w][L] is None else {'wrapped': [laned[w][L], W[w][g]]}
    return s.StatusName(st), (int(s.ObjectiveValue()) if ok and off else (0 if ok else None)), (s.BestObjectiveBound() if off else None), s.WallTime(), laned
def positions(laned):
    for k in (2, 3, 4):
        idx = [[(L, i) for L, e in enumerate(wk) if e for i, g in enumerate(parts(e)) if len(g) == k] for wk in laned]
        o = assign([[parts(wk[L])[i] for L, i in row] for wk, row in zip(laned, idx)], k)
        for w, (row, orow) in enumerate(zip(idx, o)):
            for (L, i), g in zip(row, orow):
                if isinstance(laned[w][L], dict):
                    laned[w][L] = {'wrapped': [g if j == i else x for j, x in enumerate(laned[w][L]['wrapped'])]}
                else: laned[w][L] = g
    return laned
if __name__ == '__main__':
    st, off, bd, t, laned = solve(W, G, tl, nw, exact)
    print(src, 'lanes', G, st, 'off', off, 'bound', bd, f'{t:.0f}s', flush=True)
    if laned:
        json.dump({'players': v, 'lane_pairs': G, 'weeks': positions(laned), 'method': method or d.get('method', ''), 'lane_bowlers_off': off}, open(out, 'w'), indent=1)
