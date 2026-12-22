"""Race the symmetric families of one round: python3 sweep_mix.py NAME orders maxcycles seconds seed OUT.json [templates]
Stage 1: every family (action of a cyclic group on bowlers and weeks) gets `templates` random templates, 1 million moves each.
Stage 2: the best (family, template) pairs run again with 8 million moves, halving the pool, until time is up."""
import sys, random, time, collections, itertools
from orbit_anneal_mix import Family
from cycle_types_mix import types
from cases import C
name, orders, mc, secs, seed, out = sys.argv[1], [int(x) for x in sys.argv[2].split(',')], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
NT = int(sys.argv[7]) if len(sys.argv) > 7 else 6
R, cl = C[name]; rng = random.Random(seed); t0 = time.time(); pool = []; f = lambda L: ','.join(f'{c}x{k}' for c, k in sorted(collections.Counter(L).items(), reverse=True))
A = [t for m in orders for t in types(cl, R, m) if len(t[0]) <= mc]; rng.shuffle(A); nof = done = 0
for L, M, W in A:
    if time.time() - t0 > secs * .6: break
    F = Family(sum(L), M, L, W, 1500); done += 1
    if not F.ok: nof += 1; continue
    for tp in {repr(t): t for t in (F.sample(rng) for _ in range(NT))}.values():
        b, g = F.run(rng, '3', ['1e6', '0.55', '0.25'], out, tp); pool.append((b, len(pool), F, tp))
        if b == 0: print('FOUND', name, f(L), M, f(W), g, f'{time.time()-t0:.0f}s'); sys.exit()
pool.sort(); print(name, f'{done} of {len(A)} actions tried, {nof} without a template, {len(pool)} runs, {time.time()-t0:.0f}s; best', [(b * F.m, F.m, f(F.cyc), f(F.order)) for b, _, F, _ in pool[:6]], flush=True)
n = 40; pool = pool[:n]; mv = 8e6
while time.time() - t0 < secs:
    nx = []
    for b0, i, F, tp in pool:
        b, g = F.run(rng, '60', [f'{mv:.0f}', '0.55', '0.25'], out, tp); nx.append((min(b, b0), i, F, tp))
        if b == 0: print('FOUND', name, f(F.cyc), F.mixes, f(F.order), g, f'{time.time()-t0:.0f}s'); sys.exit()
        if time.time() - t0 > secs: break
    pool = sorted(nx + [p for p in pool if p[1] not in {x[1] for x in nx}])[:max(4, len(pool) // 2)]
    print(name, f'{mv:.0f} moves; best', [(b * F.m, F.m, f(F.cyc), f(F.order)) for b, _, F, _ in pool[:4]], flush=True)
