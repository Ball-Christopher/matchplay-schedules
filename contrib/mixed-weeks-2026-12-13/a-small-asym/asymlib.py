"""Scoring, lanes and positions for an asymmetric season (needs OR-tools)."""
import json, os, sys
from collections import defaultdict
from itertools import combinations
from ortools.sat.python import cp_model
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'tools'))
from positions import assign
OK = (cp_model.OPTIMAL, cp_model.FEASIBLE)
WORKERS = 6

def solver(tl):
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = WORKERS
    return s

def mixes(v, R):
    return [(a1, R - a1 - a3, a3) for a3 in range(R + 1) for a1 in range(R - a3 + 1)
            if a1 + 2 * (R - a1 - a3) + 3 * a3 == v - 1]

def score(weeks, mix, tl=60):
    """Choose the scored night of every couple so each bowler has the mix. None, or {week,group: [couples]}."""
    v = sum(map(len, weeks[0])); m = cp_model.CpModel(); occ = defaultdict(list); s = {}
    for w, wk in enumerate(weeks):
        for gi, g in enumerate(wk):
            for e in combinations(sorted(g), 2):
                s[w, gi, e] = m.NewBoolVar(''); occ[e].append(s[w, gi, e])
    assert len(occ) == v * (v - 1) // 2, 'not a covering'
    for x in occ.values(): m.AddExactlyOne(x)
    for p in range(1, v + 1):
        cnt = [[], [], []]
        for w, wk in enumerate(weeks):
            gi = next(i for i, g in enumerate(wk) if p in g)
            d = sum(x for (ww, i, e), x in s.items() if ww == w and i == gi and p in e)
            b = [m.NewBoolVar('') for _ in range(3)]; m.AddExactlyOne(b); m.Add(d == b[0] + 2 * b[1] + 3 * b[2])
            for k in range(3): cnt[k].append(b[k])
        for k in range(3): m.Add(sum(cnt[k]) == mix[k])
    sv = solver(tl); st = sv.Solve(m)
    if st not in OK: return sv.StatusName(st)
    out = defaultdict(list)
    for (w, i, e), x in s.items():
        if sv.Value(x): out[w, i].append(list(e))
    return out

def lanes(weeks, n, tl=60, minimise=False):
    """Lane pair of every group; exact balance, or minimum bowlers off. Returns (status, off, {(w,g): lane})."""
    v = sum(map(len, weeks[0])); R = len(weeks); lo, hi = R // n, -(-R // n); m = cp_model.CpModel()
    y = {(w, g, L): m.NewBoolVar('') for w in range(R) for g in range(len(weeks[w])) for L in range(n)}
    for w in range(R):
        for g in range(len(weeks[w])): m.AddExactlyOne(y[w, g, L] for L in range(n))
        for L in range(n): m.AddAtMostOne(y[w, g, L] for g in range(len(weeks[w])))
    for g in range(len(weeks[0])): m.Add(y[0, g, g] == 1)
    off = []
    for p in range(1, v + 1):
        b = m.NewBoolVar(''); off.append(b)
        for L in range(n):
            c = sum(y[w, g, L] for w in range(R) for g in range(len(weeks[w])) if p in weeks[w][g])
            if minimise: m.Add(c >= lo).OnlyEnforceIf(b.Not()); m.Add(c <= hi).OnlyEnforceIf(b.Not())
            else: m.Add(c >= lo); m.Add(c <= hi)
    if minimise: m.Minimize(sum(off))
    sv = solver(tl); st = sv.Solve(m); nm = sv.StatusName(st)
    if st not in OK: return nm, None, None
    return nm, int(sv.ObjectiveValue()) if minimise else 0, {(w, g): L for (w, g, L), x in y.items() if sv.Value(x)}

def write(path, weeks, scored, lane, n, mix, off, method):
    v = sum(map(len, weeks[0])); R = len(weeks)
    W = [[None] * n for _ in range(R)]; S = [[None] * n for _ in range(R)]
    for (w, g), L in lane.items(): W[w][L] = list(weeks[w][g]); S[w][L] = sorted(scored[w, g])
    for k in (2, 3, 4):
        idx = [[(w, L) for L in range(n) if W[w][L] and len(W[w][L]) == k] for w in range(R)]
        for row, o in zip(idx, assign([[W[w][L] for w, L in r] for r in idx], k)):
            for (w, L), g in zip(row, o): W[w][L] = g
    json.dump({'players': v, 'weeks_count': R, 'lane_pairs': n, 'mix_1_2_3': list(mix), 'lane_bowlers_off': off,
               'method': method, 'weeks': [[{'lane': L + 1, 'group': W[w][L], 'scored': S[w][L]} for L in range(n) if W[w][L]]
                                          for w in range(R)]}, open(path, 'w'), indent=1)

def read(text): return [[list(map(int, g.split())) for g in l.split('|')] for l in text.strip().splitlines()]
