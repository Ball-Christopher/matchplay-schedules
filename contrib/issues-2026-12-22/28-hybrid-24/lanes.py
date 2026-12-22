"""Exact lanes by CP-SAT: every bowler on every lane pair floor or ceil of 9/n times, with the fewest shared lane pairs.
usage: lanes.py raw.json lane_pairs seconds out.json [seed]   writes {"weeks": per lane pair, a list of groups}"""
import sys, json
from ortools.sat.python import cp_model
def solve(W, n, tl, seed=1):
    R = len(W); m = cp_model.CpModel(); y = {}; wr = []
    for w, wk in enumerate(W):
        for g in range(len(wk)):
            for L in range(n): y[w, g, L] = m.NewBoolVar('')
            m.AddExactlyOne(y[w, g, L] for L in range(n))
        z = [m.NewBoolVar('') for _ in range(n)]; wr += z; d = [i for i, g in enumerate(wk) if len(g) == 2]
        for L in range(n):
            m.Add(sum((1 if len(g) == 2 else 2) * y[w, i, L] for i, g in enumerate(wk)) <= 2)
            if d: m.Add(sum(y[w, i, L] for i in d) <= 1 + z[L])
        m.Add(sum(z) == max(0, len(wk) - n))      # the fewest this week allows
    big = [i for i, g in enumerate(W[0]) if len(g) > 2]
    for L, i in enumerate(big[:n]): m.Add(y[0, i, L] == 1)
    for p in range(1, 25):
        for L in range(n): m.AddLinearConstraint(sum(y[w, i, L] for w in range(R) for i, g in enumerate(W[w]) if p in g), R // n, -(-R // n))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 1; s.parameters.random_seed = seed
    st = s.Solve(m); return s.StatusName(st), s.WallTime(), [[[g for i, g in enumerate(wk) if s.Value(y[w, i, L])] for L in range(n)] for w, wk in enumerate(W)] if st in (2, 4) else None
if __name__ == '__main__':
    W = json.load(open(sys.argv[1]))['weeks']; st, t, X = solve(W, int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[5]) if len(sys.argv) > 5 else 1)
    print(sys.argv[1], sys.argv[2], 'lane pairs, wraps', sum(max(0, len(w) - int(sys.argv[2])) for w in W), st, f'{t:.0f}s', flush=True)
    if X: json.dump({'lanes': X}, open(sys.argv[4], 'w'))
