"""Fewest weeks at spread 2 for fours met three times. After s weeks the spread is 1 only if the counts are 0/1 (clash-free start), 1/2, or 2/3 (clash-free end).
Which numbers of weeks s allow counts 1/2? (CP-SAT, one question per s; s and W-s are the same question.) Then a joint model for the best chain."""
import sys, json
from itertools import combinations
from pathlib import Path
from ortools.sat.python import cp_model
def run(p):
    d = json.loads(Path(p).read_text()); k, v, W, vac = d['group'], d['players'], d['weeks'], d.get('vacant'); r = len(W); met = {}
    for t, w in enumerate(W):
        for i in range(0, v, k):
            for c in combinations(sorted(x for x in w[i:i + k] if x != vac), 2): met.setdefault(c, []).append(t)
    trip = {tuple(x) for x in met.values()}; ok = []; und = []
    def solve(M, tl=60):
        s = cp_model.CpSolver(); s.parameters.num_workers = 1; s.parameters.max_time_in_seconds = tl; return s, s.Solve(M)
    for s_ in range(r // 2 + 1):
        M = cp_model.CpModel(); x = [M.NewBoolVar('') for _ in W]; M.Add(sum(x) == s_)
        for a in trip: M.AddLinearConstraint(sum(x[i] for i in a), 1, 2)
        _, st = solve(M); (ok if st in (2, 4) else und if st == 0 else []).append(s_)
    mids = sorted({q for s_ in ok + und for q in (s_, r - s_)})
    print(Path(p).stem, 'weeks after which counts 1/2 are possible', mids, 'undecided', und)
    best = None   # joint: order as prefix sets y[t][w]; spread 1 flags
    M = cp_model.CpModel(); I = [M.NewBoolVar('') for _ in W]; J = [M.NewBoolVar('') for _ in W]
    for a in range(r): M.AddBoolOr([I[a].Not(), J[a].Not()])
    for a in trip:
        for i, j in combinations(a, 2): M.AddBoolOr([I[i].Not(), I[j].Not()]); M.AddBoolOr([J[i].Not(), J[j].Not()])
    S = {}
    for q in mids: S[q] = [M.NewBoolVar('') for _ in W]
    on = {q: M.NewBoolVar('') for q in mids}
    for q in mids:
        M.Add(sum(S[q]) == q).OnlyEnforceIf(on[q])
        for a in trip: M.AddLinearConstraint(sum(S[q][i] for i in a), 1, 2).OnlyEnforceIf(on[q])
        for w in range(r): M.AddImplication(I[w], S[q][w]).OnlyEnforceIf(on[q]); M.AddImplication(J[w], S[q][w].Not()).OnlyEnforceIf(on[q])
    for q, u in combinations(mids, 2):
        for w in range(r): M.AddBoolOr([on[q].Not(), on[u].Not(), S[q][w].Not(), S[u][w]])
    M.Maximize(sum(I) + sum(J) + sum(on.values())); s, st = solve(M, 300)
    print('   ', s.StatusName(st), 'weeks at spread 2: least', r - 1 - int(s.BestObjectiveBound()), 'found', r - 1 - int(s.ObjectiveValue()), 'now', d['prefix_spread'].count(2))
for p in sys.argv[1:]: run(p)
