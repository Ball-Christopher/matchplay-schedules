"""Every action of order m for one round, exactly: python3 all_cp.py NAME orders seconds_each [maxcycles]"""
import sys, collections
from orbit_cp import solve
from cycle_types_mix import types
from cases import C
name = sys.argv[1]; R, cl = C[name]; f = lambda L: ','.join(f'{c}x{k}' for c, k in sorted(collections.Counter(L).items(), reverse=True)); n = collections.Counter()
mc = int(sys.argv[4]) if len(sys.argv) > 4 else 99
for m in map(int, sys.argv[2].split(',')):
    for L, M, W in types(cl, R, m):
        if len(L) > mc: continue
        r = solve(sum(L), L, W, float(sys.argv[3]), M, out=f'tmp/cp_{name}.json', workers=int(sys.argv[5]) if len(sys.argv) > 5 else 2); n[m, r[0]] += 1
        small = [c for c, x in zip(L, M) if x == cl[-1][1]]
        if r[0] != 'INFEASIBLE' or m < 6: print(name, m, f(L), 'second class', f(small), 'weeks', f(W), r[0], f'{r[2]:.1f}s', r[3], flush=True)
        if r[0] in ('OPTIMAL', 'FEASIBLE'): sys.exit('FOUND')
print(name, dict(n))
