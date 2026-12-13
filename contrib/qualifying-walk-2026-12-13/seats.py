"""Choose the bowling order inside each group, keeping sides and positions even.

Only the groups and lanes affect walking, so this runs after the walking search.
Every (position, side) count per bowler is within one of its average, which is
the bound on `pos_spread` and `side_spread`. No couple may follow twice in
either direction.
"""
from itertools import combinations

from common import Q  # noqa: F401  (puts model.py on the path)
from model import predecessor
from ortools.sat.python import cp_model


def seat(blocks, halves=(), sides=(), secs=60, seed=1):
    """blocks[b][p] is a collection of bowlers 0..N-1. Returns the same blocks in playing order.

    halves: (start, stop) ranges that must also be even on their own.
    sides:  (a, b) block pairs in which everyone starts once on each side."""
    K, B = len(blocks[0][0]), len(blocks)
    N = K * len(blocks[0])
    m = cp_model.CpModel()
    y = {}
    for b, blk in enumerate(blocks):
        for g in blk:
            for x in g:
                for t in range(K):
                    y[b, x, t] = m.NewBoolVar("")
                m.AddExactlyOne(y[b, x, t] for t in range(K))
            for t in range(K):
                m.AddExactlyOne(y[b, x, t] for x in g)

    def even(expr, total, parts):
        m.Add(expr >= total // parts)
        m.Add(expr <= -(-total // parts))

    odd = (K + 1) // 2
    for lo, hi in [(0, B), *halves]:
        n = hi - lo
        for x in range(N):
            for t in range(K):
                even(sum(y[b, x, t] for b in range(lo, hi)), n, K)
            even(sum(y[b, x, t] for b in range(lo, hi) for t in range(0, K, 2)), n * odd, K)
    for a, b in sides:
        for x in range(N):
            m.Add(sum(y[i, x, t] for i in (a, b) for t in range(0, K, 2)) == 1)
    if K > 2:
        met = {}
        for b, blk in enumerate(blocks):
            for g in blk:
                for c in combinations(sorted(g), 2):
                    met.setdefault(c, []).append(b)
        pred = predecessor(K)
        for (u, v), bs in met.items():
            if len(bs) < 2:
                continue
            f = []
            for b in bs:
                z = m.NewBoolVar("")
                for t in range(K):
                    q = pred[t + 1] - 1
                    m.AddBoolOr([y[b, u, t].Not(), y[b, v, q].Not(), z])
                    m.AddBoolOr([y[b, v, t].Not(), y[b, u, q].Not(), z])
                f.append(z)
            m.AddAtMostOne(f)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = secs
    s.parameters.num_workers = 5
    s.parameters.random_seed = seed
    if s.Solve(m) not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None
    return [[sorted(g, key=lambda x: next(t for t in range(K) if s.Value(y[b, x, t]))) for g in blk]
            for b, blk in enumerate(blocks)]
