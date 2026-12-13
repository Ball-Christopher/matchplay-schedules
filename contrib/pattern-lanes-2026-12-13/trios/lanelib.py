"""Shared helpers for the search scripts (check.py does not use this file)."""
import json
from itertools import combinations
from ortools.sat.python import cp_model


def load(path):
    d = json.load(open(path))
    v = d["players"]; L = v // 3
    weeks = [[tuple(sorted(w[3 * l:3 * l + 3])) for l in range(L)] for w in d["weeks"]]
    return v, L, d["blocks"], weeks


def save(path, v, blocks, weeks, method):
    json.dump({"players": v, "group": 3, "lambda": 2, "blocks": blocks,
               "weeks": [[x for t in w for x in t] for w in weeks], "method": method},
              open(path, "w"), indent=1)


def clash(w1, w2):
    """do two weeks share a couple?"""
    s = {p for t in w1 for p in combinations(t, 2)}
    return any(p in s for t in w2 for p in combinations(t, 2))


def colourings(weeks, k=3, limit=100000):
    """all partitions of the weeks into k clash-free classes (classes unordered)"""
    n = len(weeks)
    adj = [[clash(weeks[i], weeks[j]) for j in range(n)] for i in range(n)]
    order = sorted(range(n), key=lambda i: -sum(adj[i]))
    col = [-1] * n; out = []

    def rec(i, used):
        if len(out) >= limit: return
        if i == n:
            out.append(col[:]); return
        w = order[i]
        for c in range(min(used + 1, k)):
            if all(not (adj[w][u] and col[u] == c) for u in range(n)):
                col[w] = c; rec(i + 1, max(used, c + 1)); col[w] = -1
    rec(0, 0)
    return out


def lane_block(v, L, gs, tl=60, workers=5, target=None, hint=None, extra=None):
    """Least per-block excess for the weeks gs (list of weeks, each a list of L trios).
    Returns (status, excess, bound, lanes) where lanes[w][i] = lane of trio i of week w."""
    b = len(gs); m = cp_model.CpModel()
    x = [[[m.NewBoolVar('') for l in range(L)] for g in w] for w in gs]
    for w in x:
        for g in w: m.AddExactlyOne(g)
        for l in range(L): m.AddExactlyOne(g[l] for g in w)
    for l in range(L): m.Add(x[0][l][l] == 1)
    lo, hi = b // L, -(-b // L); ex = []
    for p in range(1, v + 1):
        mine = [(w, i) for w, wk in enumerate(gs) for i, g in enumerate(wk) if p in g]
        for l in range(L):
            s = sum(x[w][i][l] for w, i in mine)
            if target == 0:
                m.Add(s <= hi); m.Add(s >= lo)
            else:
                e = m.NewIntVar(0, b, ''); m.Add(e >= s - hi); ex.append(e)
                if lo: f = m.NewIntVar(0, b, ''); m.Add(f >= lo - s); ex.append(f)
    if ex: m.Minimize(sum(ex))
    s = cp_model.CpSolver(); s.parameters.num_workers = workers; s.parameters.max_time_in_seconds = tl
    r = s.Solve(m)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        lanes = [[next(l for l in range(L) if s.Value(g[l])) for g in w] for w in x]
        return s.StatusName(r), int(s.ObjectiveValue()) if ex else 0, s.BestObjectiveBound() if ex else 0, lanes
    return s.StatusName(r), None, None, None
