"""Print a symmetry case for sag. usage: gens.py CASE B | gens.py m k lanes blocks"""
import sys, types
m = types.ModuleType('pysat'); s = types.ModuleType('pysat.solvers'); s.Solver = None
c = types.ModuleType('pysat.card'); c.CardEnc = c.EncType = None
sys.modules.update({'pysat': m, 'pysat.solvers': s, 'pysat.card': c})
import symsat, z5plus, z5mplus, z3plus
B = 11
if sys.argv[1] in ('z5mplus','z3plus'): g = globals()[sys.argv[1]].gens(*map(int, sys.argv[2:]))
elif len(sys.argv) == 5: g = z5plus.gens(*map(int, sys.argv[1:]))
else: B = int(sys.argv[2]); g = symsat.cases(B)[sys.argv[1]]
print(B, len(g))
for t in g:
    for p in t: print(*p)
