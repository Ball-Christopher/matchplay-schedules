"""Necessary conditions for a symmetry of order two or three, from the fixed weeks only. Written separately from fixed7.py and exact37.cpp.
Variables: invariant scored components in the F fixed weeks. Required there: every couple of fixed bowlers once, every internal
couple of a swapped pair once (order two), every fixed bowler in one component a week with one night of 1 and one of 2, no couple twice,
the week shapes (one pair and one trio; at most one odd week) and room for the movers left over.
usage: fixedpart.py order f F [relax]   relax = drop the week shapes (positive control)"""
import sys, itertools, collections
from ortools.sat.python import cp_model
q, f, F = map(int, sys.argv[1:4]); relax = len(sys.argv) > 4; N = 37; m = cp_model.CpModel()
s = list(range(f)) + [f + (i - f) // q * q + (i - f + 1) % q for i in range(f, N)]
orb = [frozenset([x]) for x in range(f)] + [frozenset(range(x, x + q)) for x in range(f, N, q)]
sets = [frozenset().union(*c) for k in range(1, 5) for c in itertools.combinations(orb, k) if 2 <= sum(map(len, c)) <= 4]
S = lambda e: frozenset(s[x] for x in e); name = {(1,1): 'pair', (1,1,2): 'path3', (2,2,2): 'tri', (1,1,1,3): 'star', (1,1,2,2): 'path4', (2,2,2,2): 'cycle', (1,2,2,3): 'paw', (2,2,3,3): 'diamond', (3,3,3,3): 'full'}
comps = []
for b in sets:
    al = [frozenset(e) for e in itertools.combinations(sorted(b), 2)]
    for k in range(len(b) - 1, len(al) + 1):
        for h in itertools.combinations(al, k):
            if {S(e) for e in h} != set(h): continue
            r = {min(b)}
            for _ in range(3): r |= {x for e in h if e & r for x in e}
            if r == set(b): d = collections.Counter(x for e in h for x in e); comps.append((b, h, d, name[tuple(sorted(d.values()))]))
E = collections.defaultdict(list); at = collections.defaultdict(list); low = collections.defaultdict(list); T = collections.defaultdict(list); left = []
odd = [[m.new_bool_var('') for _ in range(F)] for _ in range(2)]   # A: no pair, 3 trios. B: 3 pairs, 1 trio
m.add(sum(odd[0]) + sum(odd[1]) <= 1)
for w in range(F):
    cnt = collections.defaultdict(list); mov = []
    for b, h, d, nm in comps:
        v = m.new_bool_var('')
        for e in h: E[e].append(v)
        for x in b: at[x, w].append(v)
        for x in d:
            if d[x] < 3: low[x, d[x]].append(v)
        T[nm].append(v); cnt[len(b)].append(v); mov.append(sum(x >= f for x in b) * v)
    # movers in components that aren't invariant come in orbits of q components of the same size
    o2, o3, o4 = (m.new_int_var(0, 12, '') for _ in range(3)); m.add(sum(mov) + 2 * q * o2 + 3 * q * o3 + 4 * q * o4 == N - f)
    if not relax:
        m.add(sum(cnt[2]) + q * o2 == 1 - odd[0][w] + 2 * odd[1][w]); m.add(sum(cnt[3]) + q * o3 == 1 + 2 * odd[0][w])
for (x, w), v in at.items(): m.add(sum(v) == 1) if x < f else m.add(sum(v) <= 1)
for e in map(frozenset, itertools.combinations(range(N), 2)):
    inside = len({min(o) for o in orb if o & e}) == 1; fixed = max(e) < f
    if (q == 2 and inside) or fixed: m.add_exactly_one(E[e])
    elif e in E: m.add_at_most_one(E[e])
for x in range(N):
    for d in (1, 2): m.add_exactly_one(low[x, d]) if x < f else m.add_at_most_one(low[x, d])
part = sum(sum(T[n]) for n in ('star', 'path4', 'cycle', 'paw', 'diamond')); m.add(part <= 4); m.add(sum(T['star'] + T['path4'] + T['cycle'] + T['paw']) <= 3)
o = cp_model.CpSolver(); o.parameters.num_workers = 1; o.parameters.max_time_in_seconds = 600; t = o.solve(m)
print('order', q, 'fixed bowlers', f, 'fixed weeks', F, 'control' if relax else '', 'components', len(comps), o.status_name(t), round(o.wall_time, 1), 's', flush=True)
