"""Lower bounds on walking, from the flow of bowlers between consecutive blocks.

x[p][q] bowlers go from pair p to pair q at a changeover. Every row and column
sums to K. When k bowlers make the same move, k(k-1)/2 couples are together in
both blocks. A couple meeting m times can do that at most m-1 times, so over all
changeovers the sum of k(k-1)/2 is at most the draw's repeated meetings.
With B <= M nobody may return to a pair, so x[p][p] = 0. With B > M the bound
holds for draws with at most the given number of stays. The average changeover
obeys the linear version, so (B-1) times its optimum is a valid bound (exact
integer flows when no repeats or stays are allowed). Pair numbers sum to the
same total before and after a changeover, so every changeover total is even.

A draw whose longest move is L walks at least total(L), and its worst bowler at
least ceil(total(L) / MK). So its (worst + longest, worst, total) is at least
the smallest (L + w(L), w(L), total(L)) over L: that is `key`.

Needs OR-Tools: uv run --with ortools python walk_bounds.py
"""
import math
from functools import lru_cache

from ortools.linear_solver import pywraplp


@lru_cache(None)
def flow(M, K, B, repeats, stays, L, integer):
    s = pywraplp.Solver.CreateSolver("SCIP" if integer else "GLOP")
    S = range(M)
    x = {}
    for p in S:
        for q in S:
            if abs(p - q) <= L:
                # unit layers: the k-th traveller on a move costs k-1 repeats
                x[p, q] = [s.IntVar(0, 1, "") if integer else s.NumVar(0, 1, "") for _ in range(K)]
    for p in S:
        s.Add(sum(v for q in S if (p, q) in x for v in x[p, q]) == K)
        s.Add(sum(v for q in S if (q, p) in x for v in x[q, p]) == K)
    s.Add((B - 1) * sum(k * v for c in x.values() for k, v in enumerate(c)) <= repeats)
    s.Add((B - 1) * sum(v for p in S for v in x[p, p]) <= stays)
    s.Minimize(sum(abs(p - q) * v for (p, q), c in x.items() for v in c))
    if s.Solve() != pywraplp.Solver.OPTIMAL:
        return None
    return s.Objective().Value()


def total_bound(M, K, B, repeats, stays, L):
    """Least possible total walk with no move longer than L, or None if L is too short."""
    if B <= M:
        stays = 0
    v = flow(M, K, B, repeats, stays, L, repeats == 0 and stays == 0)
    if v is None:
        return None
    if repeats == 0 and stays == 0:
        return (B - 1) * round(v)
    t = math.ceil((B - 1) * v - 1e-6)
    return t + t % 2


def walk_bounds(M, K, B, repeats, stays):
    """Bounds for draws with at most `repeats` repeated meetings and `stays` stays:
    each walking field on its own, and the comparison key (model.walk_key)."""
    if B < 2:
        return dict(worst_walk=0, longest_move=0, total_walk=0, key=[0, 0, 0])
    tb = {L: total_bound(M, K, B, repeats, stays, L) for L in range(M)}
    ok = [L for L in range(M) if tb[L] is not None]
    w = {L: math.ceil(tb[L] / (M * K)) for L in ok}
    return dict(worst_walk=w[M - 1], longest_move=ok[0], total_walk=tb[M - 1],
                key=list(min((L + w[L], w[L], tb[L]) for L in ok)))


if __name__ == "__main__":
    for K in (3, 4):
        for M in (6, 8, 10):
            print(M, K, [walk_bounds(M, K, B, 0, 0)["key"] for B in range(2, M + 1)])
