"""Which (fixed bowlers f, fixed weeks w) can a symmetry of prime order p have? 24 bowlers, 9 weeks, mix 1/2/6.
Facts used: two fixed bowlers' group is fixed, and so is its week; a fixed bowler's group in a fixed week is fixed; every couple meets once.
Aggregate counts only, by CP-SAT; a pair that is dropped is impossible, one that is kept may still be."""
import sys
from ortools.sat.python import cp_model
def feasible(p, f, w, mix=(1, 2, 6), v=24, R=9):
    if (v - f) % p or (R - w) % p: return False
    m = cp_model.CpModel(); c = (v - f) // p; mv = (R - w) // p; V = lambda n, hi=99: m.NewIntVar(0, hi, n)
    # fixed groups: k fixed bowlers + j whole cycles; sizes 2..4
    types = [(k, j) for k in range(5) for j in range(5) if 2 <= k + p * j <= 4]
    x = [{t: V('x') for t in types} for _ in range(w)]; free = [{s: V('f') for s in (2, 3, 4)} for _ in range(w)]   # free: orbits of p groups, no fixed bowler
    for i in range(w):
        m.Add(sum(k * x[i][k, j] for k, j in types) == f)
        m.Add(sum(j * x[i][k, j] for k, j in types) + sum(s * free[i][s] for s in (2, 3, 4)) == c)
    y = [{(s, e): V('y') for s in (2, 3, 4) for e in (0, 1)} for _ in range(mv)]                      # moving week orbit: groups with e fixed bowlers
    for q in y:
        m.Add(sum(q[s, 1] for s in (2, 3, 4)) == f); m.Add(sum((s - e) * q[s, e] for s, e in q) == c * p)
    for s in (2, 3, 4):
        tot = v * mix[s - 2] // s
        m.Add(sum(x[i][t] for i in range(w) for t in types if t[0] + p * t[1] == s) + sum(p * free[i][s] for i in range(w)) + sum(p * q[s, e] for q in y for e in (0, 1)) == tot)
    m.Add(sum(k * (k - 1) // 2 * x[i][k, j] for i in range(w) for k, j in types) == f * (f - 1) // 2)
    own = sum(j * x[i][k, j] for i in range(w) for k, j in types)      # cycles kept together in a fixed group
    m.Add(own == c) if p == 2 or w == R else m.Add(own <= c)   # otherwise a cycle's couples meet in p different groups, in moving weeks
    # fixed bowlers one by one
    if f:
        z = {}
        for b in range(f):
            for i in range(w):
                for t in types:
                    if t[0]: z[b, i, t] = m.NewBoolVar('z')
                m.AddExactlyOne(z[b, i, t] for t in types if t[0])
            m.Add(sum((t[0] - 1) * z[b, i, t] for i in range(w) for t in types if t[0]) == f - 1)
            for s in (2, 3, 4):
                a = sum(z[b, i, t] for i in range(w) for t in types if t[0] and t[0] + p * t[1] == s); r = m.NewIntVar(0, mix[s - 2], 'r'); m.Add(a + p * r == mix[s - 2])
        for i in range(w):
            for t in types:
                if t[0]: m.Add(sum(z[b, i, t] for b in range(f)) == t[0] * x[i][t])
    s = cp_model.CpSolver(); s.parameters.num_workers = 2; s.parameters.max_time_in_seconds = 60
    return {2: True, 4: True, 3: False}.get(s.Solve(m), None)
if __name__ == '__main__':
    for mix in ((1, 2, 6), (2, 0, 7)):
        for p in (2, 3, 5, 7, 11, 13, 17, 19, 23): print(mix, p, [(f, w, feasible(p, f, w, mix)) for f in range(24) for w in range(10) if feasible(p, f, w, mix) is not False], flush=True)
