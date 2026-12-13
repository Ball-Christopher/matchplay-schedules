"""36 bowlers = GF(9) x 4 layers (b = (b0,b1) in Z_3^2, point id 9*i + b0 + 3*b1).
Long pattern 1 = the 9 translates of a base week B; the group on lane pair (u,v) moves
to (u + h0, v) under translation by h = (h0,h1): translations (0,h1) keep lanes fixed.
A bowler visits all 9 lane pairs iff, per layer, the nine values (u - b0, v) of its base
points are all different.  Patterns 2,3 = images under s: b -> (b0+b1, b1), layers
0->1->2->0 (s has order 3 and turns the 'kernel line' (0,*) into (1,1)*, (2,1)*).
Each difference class must be used by B, sB, s^2B together at least twice; classes used
exactly twice are left for the 8-week pattern 4 (not reached).  Undecided so far.
usage: v36_search.py seed out.json time workers"""
import sys, json, itertools
from ortools.sat.python import cp_model
seed = int(sys.argv[1]); out = sys.argv[2]; tlim = float(sys.argv[3]); workers = int(sys.argv[4])
P = 36
def sub(b, c): return ((b % 3 - c % 3) % 3) + 3 * ((b // 3 - c // 3) % 3)
def neg(d): return sub(0, d)
def A(b): return ((b % 3 + b // 3) % 3) + 3 * (b // 3)
PI = [1, 2, 0, 3]
def slot_of(i, b, j, c):
    if i == j:
        d = sub(b, c); return ("p", i, min(d, neg(d)))
    if i > j: i, b, j, c = j, c, i, b
    return ("m", i, j, sub(c, b))
def slot(p, q): return slot_of(p // 9, p % 9, q // 9, q % 9)
def sig_pt(p): return 9 * PI[p // 9] + A(p % 9)
slots = sorted({slot(p, q) for p, q in itertools.combinations(range(P), 2)})
rep = {}
for p, q in itertools.combinations(range(P), 2): rep.setdefault(slot(p, q), (p, q))
def sig(s):
    p, q = rep[s]; return slot(sig_pt(p), sig_pt(q))
m = cp_model.CpModel()
x = {(p, l): m.NewBoolVar("") for p in range(P) for l in range(9)}
for p in range(P): m.AddExactlyOne(x[p, l] for l in range(9))
for l in range(9): m.Add(sum(x[p, l] for p in range(P)) == 4)
for i in range(4):
    for e in range(3):
        for v in range(3):
            m.AddExactlyOne(x[9 * i + b, (b % 3 + e) % 3 + 3 * v] for b in range(9))
use = {s: [] for s in slots}
for p, q in itertools.combinations(range(P), 2):
    for l in range(9):
        t = m.NewBoolVar("")
        m.AddBoolAnd([x[p, l], x[q, l]]).OnlyEnforceIf(t)
        m.AddBoolOr([x[p, l].Not(), x[q, l].Not(), t]); use[slot(p, q)].append(t)
u = {}
for s in slots:
    u[s] = m.NewBoolVar(""); m.Add(sum(use[s]) == u[s])
done = set()
for s in slots:
    if s in done: continue
    orb = {s, sig(s), sig(sig(s))}; done |= orb
    assert sig(sig(sig(s))) == s
    if len(orb) == 1: m.Add(u[s] == 1)
    else: m.Add(sum(u[t] for t in orb) >= 2)
sol = cp_model.CpSolver(); sol.parameters.num_workers = workers; sol.parameters.random_seed = seed
sol.parameters.max_time_in_seconds = tlim; sol.parameters.randomize_search = True
st = sol.Solve(m); print(sol.StatusName(st), sol.WallTime(), flush=True)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    json.dump({"B": [[p for p in range(P) if sol.Value(x[p, l])] for l in range(9)]}, open(out, "w"))
