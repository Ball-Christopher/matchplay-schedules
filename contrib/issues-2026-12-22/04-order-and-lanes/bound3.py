"""Fewest weeks at spread 2 for trios groups met twice (any week order, any lanes).
After week t the spread is 1 only if the weeks so far are clash-free (counts 0/1) or the weeks still to come are (counts 1/2);
so weeks at spread 1 = |I| + |J| for disjoint clash-free sets of weeks I (first) and J (last). CP-SAT maximises |I|+|J|."""
import sys, json
from itertools import combinations
from ortools.sat.python import cp_model
from pathlib import Path
from measure import measure, LIB
def run(p, contiguous=False):
    d = json.loads(Path(p).read_text()); k = d['group']; v = d['players']; vac = d.get('vacant'); W = d['weeks']; r = len(W)
    met = [{c for i in range(0, v, k) for c in combinations(sorted(x for x in w[i:i + k] if x != vac), 2)} for w in W]
    M = cp_model.CpModel(); I = [M.NewBoolVar('') for _ in W]; J = [M.NewBoolVar('') for _ in W]
    for a in range(r):
        M.AddBoolOr([I[a].Not(), J[a].Not()])
        for b in range(a):
            if met[a] & met[b]:
                M.AddBoolOr([I[a].Not(), I[b].Not()]); M.AddBoolOr([J[a].Not(), J[b].Not()])
    M.Maximize(sum(I) + sum(J)); s = cp_model.CpSolver(); s.parameters.num_workers = 1; s.parameters.max_time_in_seconds = 200; st = s.Solve(M)
    a, b = sum(s.Value(x) for x in I), sum(s.Value(x) for x in J)
    print(Path(p).stem, s.StatusName(st), 'clash-free start', a, 'end', b, 'weeks at spread 2: least', r - 1 - int(s.BestObjectiveBound()), 'found', r - 1 - a - b, 'now', measure(d)['spread'][1], flush=True)
for p in sys.argv[1:]: run(p)
