"""Remove bowlers from the 36-in-12 covering and test which mixes can be scored.
usage: minus36.py k [tries]   (needs OR-tools)"""
import json, random, sys
from collections import defaultdict
from itertools import combinations
from ortools.sat.python import cp_model
d = json.load(open('a36_12_0111.json'))
W = [[g['group'] for g in wk] for wk in d['weeks']]
k = int(sys.argv[1]); tries = int(sys.argv[2]) if len(sys.argv) > 2 else 5
def mixes(v, R):
    return [(a1, a2, R - a1 - a2) for a1 in range(R + 1) for a2 in range(R + 1 - a1)
            if a1 + 2 * a2 + 3 * (R - a1 - a2) == v - 1]
def score(weeks, v, mix):
    m = cp_model.CpModel(); occ = defaultdict(list); s = {}
    for w, wk in enumerate(weeks):
        for g in wk:
            for p, q in combinations(sorted(g), 2):
                s[w, p, q] = m.NewBoolVar(''); occ[p, q].append(s[w, p, q])
    if len(occ) < v * (v - 1) // 2: return 'uncovered'
    for vs in occ.values(): m.AddExactlyOne(vs)
    for p in range(1, v + 1):
        cnt = [[], [], []]
        for w, wk in enumerate(weeks):
            g = next(g for g in wk if p in g)
            deg = sum(s[w, min(p, q), max(p, q)] for q in g if q != p)
            b = [m.NewBoolVar('') for _ in range(3)]; m.AddExactlyOne(b)
            m.Add(deg == b[0] + 2 * b[1] + 3 * b[2])
            for i in range(3): cnt[i].append(b[i])
        for i in range(3): m.Add(sum(cnt[i]) == mix[i])
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = 60; sv.parameters.num_workers = 8
    return sv.StatusName(sv.Solve(m))
rng = random.Random(1); seen = set()
pairs = {tuple(sorted(p)) for wk in W for g in wk for p in combinations(g, 2)}
cands = []
# structured choices: a repeated couple, a whole group, then random
from collections import Counter
c = Counter(tuple(sorted(p)) for wk in W for g in wk for p in combinations(g, 2))
rep = [p for p, n in c.items() if n == 2]
if k == 2: cands.append(rep[0])
if k == 3: cands.append(tuple(W[0][0][:3]))
while len(cands) < tries:
    cands.append(tuple(sorted(rng.sample(range(1, 37), k))))
v = 36 - k
for rem in cands:
    keep = [x for x in range(1, 37) if x not in rem]; mp = {x: i + 1 for i, x in enumerate(keep)}
    weeks = [[[mp[x] for x in g if x in mp] for g in wk] for wk in W]
    if any(len(g) == 1 for wk in weeks for g in wk):
        print(v, 'remove', rem, 'leaves a bowler alone'); continue
    weeks = [[g for g in wk if len(g) >= 2] for wk in weeks]
    res = {mx: score(weeks, v, mx) for mx in mixes(v, 12)}
    print(v, 'remove', rem, res, flush=True)
