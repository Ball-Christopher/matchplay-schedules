"""Quotient of the order-three layout as a CP-SAT model. usage: qsat.py pattern seconds seed"""
import sys, itertools
from ortools.sat.python import cp_model
pat, sec, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
spec = [[(1,1,0,2),(1,1,0,2),(1,1,0,2),(4,0,1,1)],[(1,1,0,2),(1,1,0,2),(2,0,0,2),(3,1,1,1)],[(1,1,0,2),(1,1,0,2),(5,1,0,1),(0,0,1,2)]][pat]
m = cp_model.CpModel(); C = range(10); y = {p: [] for p in itertools.combinations(C, 2)}
X = [[[] for _ in C] for _ in range(7)]; one = [[] for _ in C]; two = [[] for _ in C]
def block(n):
    b = [m.new_bool_var('') for _ in C]; m.add(sum(b) == n); return b
def pairs(a, b=None):
    for p, q in y:
        if b is None: ps = [(a[p], a[q])]
        else: ps = [(a[p], b[q]), (a[q], b[p])]
        for u, v in ps:
            z = m.new_bool_var(''); m.add_implication(z, u); m.add_implication(z, v); m.add_bool_or([z, u.negated(), v.negated()]); y[p, q].append(z)
for w in range(3):
    cov = [[] for _ in C]
    for x in range(7):
        b = block(3); pairs(b)
        for p in C: X[x][p].append(b[p]); cov[p].append(b[p])
    b = block(2); pairs(b)
    for p in C: one[p].append(b[p]); cov[p].append(b[p])
    if w: b = block(3); pairs(b); [two[p].append(b[p]) or cov[p].append(b[p]) for p in C]
    else:
        c = block(1); e = block(2); pairs(c, e)
        for p in C: m.add(c[p] + e[p] <= 1); two[p].append(c[p]); one[p].append(e[p]); cov[p] += [c[p], e[p]]
    b = block(4); pairs(b); [cov[p].append(b[p]) for p in C]
    for p in C: m.add(sum(cov[p]) == 3)
x = 0
for s in spec:
    cov = [[] for _ in C]
    for _ in range(s[0]):
        b = block(1); [X[x][p].append(b[p]) or cov[p].append(b[p]) for p in C]; x += 1
    for _ in range(s[1]): b = block(1); [two[p].append(b[p]) or cov[p].append(b[p]) for p in C]
    for _ in range(s[2]): b = block(2); pairs(b); [one[p].append(b[p]) or cov[p].append(b[p]) for p in C]
    for _ in range(s[3]): b = block(4); pairs(b); [cov[p].append(b[p]) for p in C]
    for p in C: m.add_exactly_one(cov[p])
for p in y: m.add(sum(y[p]) == 3)
for r in X:
    for c in r: m.add_exactly_one(c)
for p in C: m.add_exactly_one(one[p]); m.add_exactly_one(two[p])
s = cp_model.CpSolver(); s.parameters.num_workers = 2; s.parameters.max_time_in_seconds = sec; s.parameters.random_seed = seed
print(pat, seed, s.status_name(s.solve(m)), round(s.wall_time, 1), s.num_branches, flush=True)
