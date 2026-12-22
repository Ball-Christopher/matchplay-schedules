"""One round under a non-cyclic symmetry group, exactly (CP-SAT): python3 groups_cp.py NAME GROUPS seconds_each max_point_orbits total_seconds
Every action of the group on the bowlers (by class) and the weeks is tried, as a sum of coset actions, once each element's cycle type
passes the counting test in cycle_types_mix.py. Actions that differ by an outer automorphism are tried more than once."""
import sys, time, itertools, collections, json
from ortools.sat.python import cp_model
from cycle_types_mix import types
from cases import C
GEN = {'S3': [(1, 2, 0), (1, 0, 2)], 'V4': [(1, 0, 2, 3), (0, 1, 3, 2)], 'Z6': [(1, 2, 0, 3, 4), (0, 1, 2, 4, 3)], 'Z3': [(1, 2, 0)], 'Z4': [(1, 2, 3, 0)], 'Z2': [(1, 0)],
       'D4': [(1, 2, 3, 0), (0, 3, 2, 1)], 'Q8': [(1, 2, 3, 0, 5, 6, 7, 4), (4, 7, 6, 5, 2, 1, 0, 3)], 'Z4xZ2': [(1, 2, 3, 0, 4, 5), (0, 1, 2, 3, 5, 4)],
       'E8': [(1, 0, 2, 3, 4, 5), (0, 1, 3, 2, 4, 5), (0, 1, 2, 3, 5, 4)], 'Z3xZ3': [(1, 2, 0, 3, 4, 5), (0, 1, 2, 4, 5, 3)], 'A4': [(1, 2, 0, 3), (1, 0, 3, 2)],
       'D6': [(1, 2, 3, 4, 5, 0), (0, 5, 4, 3, 2, 1)], 'Dic3': [(1, 2, 0, 3, 4, 5, 6), (1, 0, 2, 4, 5, 6, 3)], 'Z6xZ2': [(1, 2, 0, 3, 4, 5, 6), (0, 1, 2, 4, 3, 5, 6), (0, 1, 2, 3, 4, 6, 5)],
       'D5': [(1, 2, 3, 4, 0), (0, 4, 3, 2, 1)]}
mul = lambda a, b: tuple(a[x] for x in b)
def close(gens, e):
    S = {e}; Q = [e]
    while Q:
        x = Q.pop()
        for g in gens:
            y = mul(g, x)
            if y not in S: S.add(y); Q.append(y)
    return frozenset(S)
def group(name):
    gens = GEN[name]; e = tuple(range(len(gens[0]))); G = sorted(close(gens, e)); inv = {g: next(h for h in G if mul(g, h) == e) for g in G}
    subs = {close(c, e) for r in (0, 1, 2, 3) for c in itertools.combinations(G, r)}; reps = []
    for S in sorted(subs, key=len):
        if not any(frozenset(mul(mul(g, s), inv[g]) for s in S) in reps for g in G): reps.append(S)
    acts = []
    for S in reps:
        cos = sorted({frozenset(mul(g, s) for s in S) for g in G}, key=sorted); ix = {c: i for i, c in enumerate(cos)}
        acts.append([[ix[frozenset(mul(g, x) for x in c)] for c in cos] for g in G])
    return G, acts
def cyc(p):
    seen = set(); o = []
    for x in range(len(p)):
        n = 0
        while x not in seen: seen.add(x); x = p[x]; n += 1
        if n: o.append(n)
    return o
def sums(total, lens, k):
    """multisets of action indices with these lengths adding up to total, at most k of them"""
    def rec(i, left, cur):
        if left == 0: yield tuple(cur); return
        if i == len(lens) or len(cur) >= k: return
        for n in range(min(left // lens[i], k - len(cur)), -1, -1): yield from rec(i + 1, left - n * lens[i], cur + [i] * n)
    return list(rec(0, total, []))
def add(acts, ids, ng):
    P = [[] for _ in range(ng)]
    for i in ids:
        s = len(P[0])
        for g in range(ng): P[g] += [s + x for x in acts[i][g]]
    return P
def solve(v, P, Wk, mixof, secs, seed=1):
    ng = len(P); pid = {}; size = []
    for e in itertools.combinations(range(v), 2):
        if e not in pid:
            o = {tuple(sorted((p[e[0]], p[e[1]]))) for p in P}
            for x in o: pid[x] = len(size)
            size.append(len(o))
    M = cp_model.CpModel(); cover = collections.defaultdict(list); night = collections.defaultdict(list); var = []; R = len(Wk[0]); done = set()
    orb = [min(p[x] for p in P) for x in range(v)]; osz = collections.Counter(orb)
    for w in range(R):
        if w in done: continue
        wo = {W[w] for W in Wk}; done |= wo; L = len(wo); H = list({tuple(P[g]) for g in range(ng) if Wk[g][w] == w}); seen = set(); pt = collections.defaultdict(list)
        for k in (2, 3, 4):
            for B in itertools.combinations(range(v), k):
                if B in seen: continue
                im = {tuple(sorted(h[x] for x in B)) for h in H}
                if len(im) > 1: seen |= im
                if len(set().union(*im)) != k * len(im): continue
                c = collections.Counter(pid[e] for b in im for e in itertools.combinations(b, 2))
                if any(n * L > size[p] for p, n in c.items()): continue
                z = M.new_bool_var(''); var.append((w, im, z))
                for p, n in c.items(): cover[p].append((n * L, z))
                for x in {min(h[x] for h in H) for x in B}: pt[x].append(z)
                for i, n in collections.Counter(orb[x] for b in im for x in b).items(): night[i, k].append((n * L, z))
        for x in {min(h[x] for h in H) for x in range(v)}: M.add_exactly_one(pt[x])
    for p, n in enumerate(size): M.add(sum(a * z for a, z in cover[p]) == n)
    for i in osz:
        for k in (2, 3, 4): M.add(sum(a * z for a, z in night[i, k]) == mixof[i][k - 2] * osz[i])
    S = cp_model.CpSolver(); S.parameters.num_workers = 2; S.parameters.max_time_in_seconds = secs; S.parameters.random_seed = seed
    r = S.solve(M); sol = None
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sol = [None] * R
        for w in range(R):
            base = [b for u, im, z in var if u == w and S.value(z) for b in im]
            if base:
                for g in range(ng):
                    if sol[Wk[g][w]] is None: sol[Wk[g][w]] = [[P[g][x] + 1 for x in b] for b in base]
    return S.status_name(r), len(var), S.wall_time, S.num_branches, sol
if __name__ == '__main__':
    name, gs, secs, mo, total = sys.argv[1], sys.argv[2].split(','), float(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]); R, cl = C[name]; t0 = time.time(); v = sum(n for n, _ in cl); ok = {1: {((1,) * v, tuple(m for n, m in cl for _ in range(n)), (1,) * R)}}
    def allowed(m):
        if m not in ok: ok[m] = {(tuple(sorted(zip(L, M))), tuple(sorted(W))) for L, M, W in types(cl, R, m)}
        return ok[m]
    for gn in gs:
        G, acts = group(gn); lens = [len(a[0]) for a in acts]; ng = len(G); n = collections.Counter(); fr = 0
        ws = [(w, add(acts, w, ng)) for w in sums(R, lens, R)]; ws = [(w, W, [cyc(x) for x in W]) for w, W in ws]
        for pc in itertools.product(*[sums(c, lens, mo) for c, _ in cl]):
            if sum(map(len, pc)) > mo: continue
            P = add(acts, sum(pc, ()), ng); cp = []
            if len(set(map(tuple, P))) < ng: continue
            for p in P:
                q = []; s = 0
                for c, mx in cl: q += [(l, mx) for l in cyc([x - s for x in p[s:s + c]])]; s += c
                cp.append(tuple(sorted(q)))
            for w, W, cw in ws:
                good = True
                for a, b in zip(cp, cw):
                    m = __import__('math').lcm(*[l for l, _ in a])
                    if m == 1: good = max(b) == 1 or False
                    elif (a, tuple(sorted(b))) not in allowed(m): good = False
                    if not good: break
                if not good: continue
                if time.time() - t0 > total: n['not reached'] += 1; continue
                mixof = {}; s = 0
                for c, mx in cl:
                    for x in range(s, s + c): mixof[x] = mx
                    s += c
                r = solve(v, P, W, mixof, secs); n[r[0]] += 1
                if r[0] != 'INFEASIBLE': print(name, gn, 'bowlers', [[lens[i] for i in c] for c in pc], 'weeks', [lens[i] for i in w], r[:4], flush=True)
                if r[4]: json.dump({'players': v, 'weeks': r[4], 'group': gn}, open(f'tmp/g_{name}.json', 'w')); sys.exit('FOUND')
        print(name, gn, ng, dict(n), f'{time.time()-t0:.0f}s', flush=True)
