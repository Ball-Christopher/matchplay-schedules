"""usage: qsweep.py <arguments of ../../mixed-weeks-2026-12-13/c-hybrid-25-32/auto.py>. Runs that sweep of group actions on bowlers and
weeks, with each action settled by CP-SAT (exact cover on orbits) instead of its SAT encoding, which needs an older pysat."""
import sys, os, itertools, collections, types, runpy, time, json
from ortools.sat.python import cp_model
def close(gens, v):
    e = tuple(range(v)); S = {e}; st = [e]
    while st:
        a = st.pop()
        for g in gens:
            b = tuple(g[x] for x in a)
            if b not in S: S.add(b); st.append(b)
    return sorted(S)
def solve(v, A, gens, specs, T=60, seed=0):
    G = close(gens, v)
    if os.environ.get('DUMP'):   # write the case for qcover.cpp instead of solving it
        k = len(os.listdir(os.environ['DUMP'])); ln = lambda g: ' '.join(map(str, g))
        with open(f"{os.environ['DUMP']}/{sys.argv[5].replace('^','')}_{k:03d}", 'w') as f:
            f.write(f'{v} {A[4]} {len(G)}\n' + '\n'.join(map(ln, G)) + f'\n{len(specs)}\n')
            for Hg, t in specs: H = close(Hg, v); f.write(f'{len(H)}\n' + '\n'.join(map(ln, H)) + f'\n{t[1]} {t[2]}\n')
        return 'timeout', None
    pid = {}; sz = []; po = {}
    for p in range(v):
        if p not in po:
            for g in G: po[g[p]] = p
    for a, b in itertools.combinations(range(v), 2):
        if (a, b) not in pid:
            O = {tuple(sorted((g[a], g[b]))) for g in G}
            for q in O: pid[q] = len(sz)
            sz.append(len(O))
    m = cp_model.CpModel(); cov = collections.defaultdict(list); four = collections.defaultdict(list); VV = []
    for wi, (Hg, t) in enumerate(specs):
        H = close(Hg, v); cop = len(G) // len(H); inc = collections.defaultdict(list); cnt = {3: [], 4: []}
        rep = {min(h[p] for h in H) for p in range(v)}
        for s in (3, 4):
            if not t[s - 2]: continue
            seen = set()
            for bl in itertools.combinations(range(v), s):
                if bl in seen: continue
                O = {tuple(sorted(h[p] for p in bl)) for h in H}
                if len(O) > 1: seen |= O
                pts = {p for b in O for p in b}
                if len(pts) != s * len(O): continue
                pc = collections.Counter(pid[q] for b in O for q in itertools.combinations(b, 2))
                if any(n * cop > sz[k] for k, n in pc.items()): continue
                assert all(n * cop == sz[k] for k, n in pc.items())
                x = m.NewBoolVar(''); VV.append((x, wi, O)); cnt[s].append((x, len(O)))
                for p in pts & rep: inc[p].append(x)
                for k in pc: cov[k].append(x)
                if s == 4:
                    for o, n in collections.Counter(po[p] for p in pts).items(): four[o].append((x, n * cop))
        for p in rep:
            if not inc[p]: return 'COUNT', None
            m.AddExactlyOne(inc[p])
        for s in (3, 4): m.Add(sum(x * n for x, n in cnt[s]) == t[s - 2])
    for k in range(len(sz)):
        if not cov[k]: return 'COUNT', None
        m.AddExactlyOne(cov[k])
    for o in set(po.values()): m.Add(sum(x * n for x, n in four[o]) == A[4] * sum(q == o for q in po.values()))
    c = cp_model.CpSolver(); c.parameters.num_workers = int(os.environ.get('NW', 1)); c.parameters.max_time_in_seconds = T; c.parameters.random_seed = seed
    r = c.Solve(m)
    if r == cp_model.INFEASIBLE: return f'UNSAT {c.WallTime():.0f}s {c.NumConflicts()} conflicts', None
    if r not in (2, 4): return 'timeout', None
    W = []
    for wi in range(len(specs)):
        base = [b for x, w, O in VV if w == wi and c.Value(x) for b in O]
        W += sorted({tuple(sorted(tuple(sorted(g[p] + 1 for p in b)) for b in base)) for g in G})
    return 'SAT', [[list(b) for b in w] for w in W]
if __name__ == '__main__':
    mod = types.ModuleType('ptwin'); mod.solve = solve; mod.close = close; mod.build = None; sys.modules['ptwin'] = mod
    # same sweep, but keep only actions whose elements of order 2 and 3 pass the counting table in counts.py
    from counts import table
    src = open(os.path.dirname(os.path.abspath(__file__)) + '/../../mixed-weeks-2026-12-13/c-hybrid-25-32/auto.py').read()
    v, a2, D3, D4 = map(int, sys.argv[1:5]); TAB = {p: table(v, D3, D4, D3 + D4, p) for p in (2, 3)}
    old = '    cfg.sort('; assert src.count(old) == 1
    new = """    el = [(order(g), fix(g)) for g in G if order(g) in (2, 3)]
    n0 = len(cfg); cfg = [c for c in cfg if all(tuple(sorted(s[1:] for i, s in c[1][1] for _ in range(f[i]))) in TAB[o].get(sum(a * b for a, b in zip(c[0], f)), ()) for o, f in el)]
    print('actions passing the counts of orders 2 and 3:', len(cfg), 'of', n0, flush=True)
"""
    src = src.replace(old, new + old).replace("if st == 'timeout' or W or n % 25 == 0:", "if st != 'COUNT':")
    exec(compile(src, 'auto.py', 'exec'), {'__name__': '__main__', 'TAB': TAB})
