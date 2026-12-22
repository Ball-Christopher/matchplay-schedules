"""How much of a trial has to change. For every choice of k weeks to redo, keep the scored groups of the rest and ask whether enough new
full foursomes exist: every season with this mix has at least 100. Necessary condition only, and it ignores how they'd fit into weeks.
usage: repair.py trial.txt kmax"""
import sys, itertools, collections
from ortools.sat.python import cp_model
sys.path.insert(0, '.')
A, Z = [1,2,2,3,3,3], [0,0,1,0,1,2]; W = []
for l in open(sys.argv[1]):
    w = []
    for g in l.split('|'):
        if g.strip():
            b, m = g.split('/'); b = list(map(int, b.split())); w.append([tuple(sorted((b[A[e]], b[Z[e]]))) for e in range(len(b)*(len(b)-1)//2) if int(m) >> e & 1])
    W.append(w)
allp = set(itertools.combinations(range(37), 2))
for k in range(1, int(sys.argv[2]) + 1):
    r = collections.Counter(); most = -99
    for free in itertools.combinations(range(13), k):
        kept = [e for i, w in enumerate(W) if i not in free for g in w for e in g]
        if len(set(kept)) < len(kept): r['kept weeks repeat a couple'] += 1; continue
        res = allp - set(kept); nb = [0] * 37; hi = [11] * 37; full = 0
        for a, b in res: nb[a] |= 1 << b; nb[b] |= 1 << a
        for i, w in enumerate(W):
            if i in free: continue
            for g in w:
                full += len(g) == 6; d = collections.Counter(x for e in g for x in e)
                for x in d: hi[x] -= d[x] == 3
        K = []
        for a in range(37):
            for b in range(a + 1, 37):
                if nb[a] >> b & 1:
                    c2 = nb[a] & nb[b] >> 0
                    for c in range(b + 1, 37):
                        if c2 >> c & 1:
                            c3 = c2 & nb[c]
                            K += [(a, b, c, d) for d in range(c + 1, 37) if c3 >> d & 1]
        need = 100 - full; bound = len(K); per = collections.Counter(x for q in K for x in q); bound = min(bound, sum(min(per[x], hi[x]) for x in per) // 4)
        if bound < need: most = max(most, bound - need); r['too few'] += 1; continue
        m = cp_model.CpModel(); v = [m.new_bool_var('') for _ in K]; E = collections.defaultdict(list); P = collections.defaultdict(list)
        for q, x in zip(K, v):
            for e in itertools.combinations(q, 2): E[e].append(x)
            for p in q: P[p].append(x)
        for x in E.values(): m.add_at_most_one(x)
        for p, x in P.items(): m.add(sum(x) <= hi[p])
        m.add(sum(v) >= need); s = cp_model.CpSolver(); s.parameters.num_workers = 1; s.parameters.max_time_in_seconds = 60
        t = s.solve(m); r['packing ' + s.status_name(t)] += 1
        if t in (cp_model.OPTIMAL, cp_model.FEASIBLE) and r['packing ' + s.status_name(t)] < 4: print('  survives', free, 'need', need, 'fours', len(K), flush=True)
    print('redo', k, 'weeks:', dict(r), 'closest miss by counting', most, flush=True)
