"""Bounds on visits out of place inside a round. uv run -q --with ortools python bound.py SEASON.json [seconds] [mode]
mode shapes: only the group sizes of each week count (which lane pairs get which sizes; every column total then has a distance to its range).
mode groups: the published groups of the round, all lane layouts. Rounds are independent of the bowlers' names, so this bounds any renaming.
Both also run for the whole season with mode season (published names in every round, season counts exact)."""
import json, sys, time
from ortools.sat.python import cp_model
from prep import gs
def solve(m, sec, obj):
    m.Minimize(obj); s = cp_model.CpSolver(); s.parameters.num_workers = 2; s.parameters.max_time_in_seconds = sec; t = time.time(); r = s.Solve(m)
    return f'{s.StatusName(r)} best {round(s.ObjectiveValue()) if r in (2, 4) else None} bound {s.BestObjectiveBound():.0f} ({time.time() - t:.0f}s)'
def dist(m, e, lo, hi, top):
    a = m.NewIntVar(0, top, ''); b = m.NewIntVar(0, top, ''); m.Add(a >= lo - e); m.Add(b >= e - hi); return a + b
def lanes(m, week, n):
    """group -> lane booleans: a lane pair holds one group, or two 2-ways within the week's number of wraps"""
    k = len(week); wr = k - len({l for l, _ in week}); x = [[m.NewBoolVar('') for _ in range(n)] for _ in range(k)]; ws = []
    for i in range(k): m.AddExactlyOne(x[i])
    for l in range(n):
        w = m.NewBoolVar(''); ws.append(w); m.Add(sum((1 if len(g) == 2 else 2) * x[i][l] for i, (_, g) in enumerate(week)) <= 2)
        m.Add(w >= sum(x[i][l] for i, (_, g) in enumerate(week)) - 1)
    m.Add(sum(ws) <= wr); return x
def run(d, sec, mode):
    v, n = d['players'], d['lane_pairs']; t = 0; seen = {}
    for r, b in enumerate(d['blocks'], 1):
        weeks = [[(l, g) for l, e in enumerate(w) for g, _ in gs(e)] for w in d['weeks'][t:t + b]]; t += b; lo, hi = b // n, -(-b // n); key = str(sorted(sorted(len(g) for _, g in w) for w in weeks))
        if key in seen and mode == 'shapes': print(f'  round {r}: as round {seen[key]}'); continue
        seen[key] = r; m = cp_model.CpModel(); X = [lanes(m, w, n) for w in weeks]
        if mode == 'shapes': o = [dist(m, sum(len(g) * X[w][i][l] for w in range(b) for i, (_, g) in enumerate(weeks[w])), v * lo, v * hi, v * b) for l in range(n)]
        else:
            for l in range(len(weeks[0])): pass
            o = [dist(m, sum(X[w][i][l] for w in range(b) for i, (_, g) in enumerate(weeks[w]) if p in g), lo, hi, b) for p in range(1, v + 1) for l in range(n)]
            big = [i for i, (_, g) in enumerate(weeks[0]) if len(g) > 2]
            for k, i in enumerate(big): m.Add(X[0][i][k] == 1)          # lane pairs are interchangeable: name them by week 1
        print(f'  round {r}: {mode} {solve(m, sec, sum(o))}', flush=True)
if __name__ == '__main__':
    d = json.load(open(sys.argv[1])); print(sys.argv[1].split('/')[-1]); run(d, float(sys.argv[2]), sys.argv[3])
