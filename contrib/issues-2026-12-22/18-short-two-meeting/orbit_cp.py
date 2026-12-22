"""Exact version: is there a one-meeting round of regular groups with a given cyclic symmetry? CP-SAT, 2 workers.
python3 orbit_cp.py v cycles weekcycles seconds OUT.json [mixes]      mixes: one a2.a3.a4 per bowler cycle, comma separated (or none)
Variable = (base week, orbit of a group under the week's stabiliser). Constraints: each bowler orbit once in each base
week, each couple orbit covered exactly once, the mix if given. FEASIBLE / INFEASIBLE / UNKNOWN is the solver's answer."""
import sys, json, itertools, collections
from math import lcm, gcd
from ortools.sat.python import cp_model
def lens(s): return [int(a) for t in s.split(',') for a in [t.partition('x')[0]] * int(t.partition('x')[2] or 1)]
def solve(v, cyc, wks, secs, mixes=None, seed=1, out=None, workers=2, fix=()):
    assert sum(cyc) == v; m = lcm(*cyc, *wks); g = []; cy = []; s = 0
    for i, c in enumerate(cyc): g += [s + (k + 1) % c for k in range(c)]; cy += [i] * c; s += c
    pw = [list(range(v))]
    for _ in range(m): pw.append([g[x] for x in pw[-1]])
    pid = {}; size = []
    for e in itertools.combinations(range(v), 2):
        if e in pid: continue
        o = {tuple(sorted((p[e[0]], p[e[1]]))) for p in pw}
        for x in o: pid[x] = len(size)
        size.append(len(o))
    M = cp_model.CpModel(); cover = collections.defaultdict(list); night = collections.defaultdict(list); var = []
    for w, L in enumerate(wks):
        H = [pw[L * t] for t in range(m // L)]; pt = collections.defaultdict(list); seen = set()
        for k in (2, 3, 4):
            for B in itertools.combinations(range(v), k):
                if B in seen: continue
                im = {tuple(sorted(h[x] for x in B)) for h in H}; seen |= im
                if len(set().union(*im)) != k * len(im): continue
                c = collections.Counter(pid[e] for b in im for e in itertools.combinations(b, 2))
                if any(n * L > size[p] for p, n in c.items()): continue
                z = M.new_bool_var(''); var.append((w, im, z))
                for p, n in c.items(): cover[p].append((n * L, z))
                for x in {min(h[x] for h in H) for x in B}: pt[x].append(z)
                if mixes:
                    q = collections.Counter(cy[x] for b in im for x in b)
                    for i, n in q.items(): night[i, k].append((n * L, z))
        for x in {min(h[x] for h in H) for x in range(v)}: M.add_exactly_one(pt[x])
    for p, n in enumerate(size):
        if all(a == n for a, _ in cover[p]): M.add_exactly_one([z for _, z in cover[p]])
        else: M.add(sum(a * z for a, z in cover[p]) == n)
    if mixes:
        for i, mx in enumerate(mixes):
            for k in (2, 3, 4): M.add(sum(a * z for a, z in night[i, k]) == mx[k - 2] * cyc[i])
    where = {(w, b): z for w, im, z in var for b in im}
    for w, b in fix: M.add(where[w, tuple(sorted(b))] == 1)      # groups fixed by relabelling
    S = cp_model.CpSolver(); S.parameters.num_workers = workers; S.parameters.max_time_in_seconds = secs; S.parameters.random_seed = seed
    r = S.solve(M); name = S.status_name(r)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        W = []
        for w, L in enumerate(wks):
            base = [b for u, im, z in var if u == w and S.value(z) for b in im]
            for t in range(L): W.append([[pw[t][x] + 1 for x in b] for b in base])
        if out: json.dump({'players': v, 'weeks': W, 'cycles': cyc, 'week_cycles': wks}, open(out, 'w'))
    return name, len(var), S.wall_time, S.num_branches
if __name__ == '__main__':
    a = sys.argv; mx = [tuple(map(int, t.split('.'))) for t in a[6].split(',')] if len(a) > 6 else None
    print(a[1:4], *solve(int(a[1]), lens(a[2]), lens(a[3]), float(a[4]), mx, out=a[5]), flush=True)
