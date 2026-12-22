"""Same groups, new weeks for ten lane pairs: six weeks of 6 fours + 4 trios, six of 9 fours, the doubles week kept. usage: resplit.py season.txt out.txt seconds seed"""
import sys; from ortools.sat.python import cp_model; sys.path.insert(0, ".."); from model import load
v, n, R, W = load(sys.argv[1]); B = [g for w in W for g in w if len(g) > 2]; D = [g for w in W for g in w if len(g) == 2]; assert len(B) == 114 and len(D) == 18
m = cp_model.CpModel(); x = [[m.NewBoolVar('') for _ in range(12)] for _ in B]; tr = [i for i, g in enumerate(B) if len(g) == 3]
for r in x: m.AddExactlyOne(r)
for p in range(v):
    for w in range(12): m.AddExactlyOne(x[i][w] for i, g in enumerate(B) if p in g)
for w in range(12): m.Add(sum(x[i][w] for i in tr) == (4 if w < 6 else 0))
for i in tr:
    for w in range(6, 12): m.Add(x[i][w] == 0)
t = [i for i in tr if 0 in B[i]]; m.Add(x[t[0]][0] == 1); m.Add(x[t[1]][1] == 1)
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = float(sys.argv[3]); s.parameters.num_workers = 2; s.parameters.random_seed = int(sys.argv[4]); st = s.Solve(m); print(sys.argv[1], s.StatusName(st), round(s.WallTime(), 1))
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    with open(sys.argv[2], 'w') as f:
        print(v, 10, 13, file=f)
        for w in range(12):
            g = [B[i] for i in range(len(B)) if s.Value(x[i][w])]; print(len(g), *[y for a in g for y in [len(a)] + a], file=f)
        print(18, *[y for a in D for y in [2] + a], file=f)
