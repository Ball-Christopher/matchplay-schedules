"""Exact seating by CP-SAT: every ordered follow at most once, couples follow at most U times (R repeats in all),
sides and positions as even as possible. usage: seats.py M K B U R secs maxdraws IN OUT"""
import sys
from itertools import permutations, combinations
from collections import defaultdict
from ortools.sat.python import cp_model
M, K, B, U, R = map(int, sys.argv[1:6]); secs = float(sys.argv[6]); mx = int(sys.argv[7]); N = M*K
cyc = list(range(0, K, 2))+list(range(1, K, 2)); fol = [(cyc[i], cyc[i-1]) for i in range(K)]
P = list(permutations(range(K))); left = B*((K+1)//2)
out = open(sys.argv[9], 'a'); done = 0
for line in open(sys.argv[8]):
    if not line.startswith('DRAW') or done >= mx: continue
    done += 1; head, t = line.split('|'); x = list(map(int, t.split()))
    m = cp_model.CpModel(); F = defaultdict(list); G = []; pos = defaultdict(list)
    for b in range(B):
        for l in range(M):
            g = x[(b*M+l)*K:(b*M+l)*K+K]; y = {(p, q): m.new_bool_var('') for p in g for q in range(K)}; G.append((g, y))
            for p in g: m.add_exactly_one(y[p, q] for q in range(K))
            for q in range(K): m.add_exactly_one(y[p, q] for p in g)
            for p in g:
                for q in range(K): pos[p, q].append(y[p, q])
            for p in g:
                for r in g:
                    if p == r: continue
                    f = m.new_bool_var(''); F[p, r].append(f)
                    for i, j in fol: m.add_implication(y[p, i], y[r, j].Not()).only_enforce_if(f.Not()) if False else m.add_bool_or(y[p, i].Not(), y[r, j].Not(), f)
            for p in g: m.add_exactly_one(F[p, r][-1] for r in g if r != p); m.add_exactly_one(F[r, p][-1] for r in g if r != p)
    ex = []
    for p, r in combinations(range(N), 2):
        if F[p, r]:
            m.add_at_most_one(F[p, r]); m.add_at_most_one(F[r, p]); s = sum(F[p, r])+sum(F[r, p]); m.add(s <= U)
            if U > 1: e = m.new_int_var(0, U-1, ''); m.add(e >= s-1); ex.append(e)
    if ex: m.add(sum(ex) <= R)
    for p in range(N):
        for q in range(K): m.add_linear_constraint(sum(pos[p, q]), B//K, -(-B//K))
        m.add_linear_constraint(sum(sum(pos[p, q]) for q in range(0, K, 2)), left//K, -(-left//K))
    step = int(__import__('os').environ.get('STEP', 0)); nm = head.split()[1]
    if step and ':' in nm:       # seating invariant under the step-th power of the symmetry named, e.g. z3:2x1+6x3/...
        mp, at = {}, 0
        for part in nm.split(':')[1].split('/')[0].split('+'):
            n, c = map(int, part.split('x'))
            for _ in range(n):
                for i in range(c): mp[at+i] = at+(i+step) % c
                at += c
        sh = lambda p: mp[p]
        ix, nth = defaultdict(list), []
        for i, (g, y) in enumerate(G): nth.append(len(ix[frozenset(g)])); ix[frozenset(g)].append(i)
        if any(len(ix.get(frozenset(map(sh, g)), ())) <= c for (g, y), c in zip(G, nth)): print('not symmetric'); continue
        for (g, y), c in zip(G, nth):
            z = G[ix[frozenset(map(sh, g))][c]][1]
            for p in g:
                for q in range(K): m.add(y[p, q] == z[sh(p), q])
    s = cp_model.CpSolver(); s.parameters.num_workers = 2; s.parameters.max_time_in_seconds = secs
    st = s.solve(m); print(head.split()[1], s.status_name(st), round(s.wall_time, 1), flush=True)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        o = [next(p for p in g if s.value(y[p, q])) for g, y in G for q in range(K)]
        print(head+'| '+' '.join(map(str, o)), file=out, flush=True)
