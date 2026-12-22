"""Many templates in one family, then the best few repeatedly: python3 one_family.py NAME cycles weekcycles seconds seed OUT.json [templates keep]
(cycles in the order printed by sweep_mix.py; the bowlers in the smaller class take the shortest cycles)"""
import sys, random, time, collections
from orbit_anneal_mix import Family, lens
from cycle_types_mix import types
from cases import C
name, cs, ws, secs, seed, out = sys.argv[1], sorted(lens(sys.argv[2]), reverse=True), sorted(lens(sys.argv[3]), reverse=True), float(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
NT, K = (int(x) for x in (sys.argv[7:] + ['150', '10'][len(sys.argv) - 7:])[:2])
R, cl = C[name]; from math import lcm
rng = random.Random(seed); t0 = time.time(); m = lcm(*cs, *ws); T = {}
for L, M, W in types(cl, R, m):
    if sorted(L, reverse=True) != cs or sorted(W, reverse=True) != ws: continue
    F = Family(sum(L), M, L, W, 20000)
    if F.ok:
        for _ in range(NT): tp = F.sample(rng); T[repr((M, sorted(tp)))] = (F, tp)
pool = []
for k, (F, tp) in T.items():
    b, g = F.run(rng, '5', ['2e6', '0.55', '0.25'], out, tp); pool.append((b, k))
    if b == 0: print('FOUND', name, sys.argv[2:4], g, f'{time.time()-t0:.0f}s'); sys.exit()
    if time.time() - t0 > secs * .4: break
pool.sort(); print(name, sys.argv[2:4], len(T), 'templates;', len(pool), 'run; best', [round(b, 2) for b, _ in pool[:12]], f'{time.time()-t0:.0f}s', flush=True)
H = collections.defaultdict(list); top = [k for _, k in pool[:K]]; i = 0
while time.time() - t0 < secs and top:
    k = top[i % len(top)]; i += 1; F, tp = T[k]; b, g = F.run(rng, '60', ['1e7', '0.55', '0.25'], out, tp); H[k].append(round(b, 2))
    if b == 0: print('FOUND', name, sys.argv[2:4], g, f'{time.time()-t0:.0f}s, long runs {i}'); sys.exit()
print(name, sys.argv[2:4], 'long runs', i, 'best per template', sorted(sorted(h)[:3] for h in H.values())[:8], flush=True)
