"""Deep search in one family: every template briefly, then repeated runs on the best few.
usage: race.py v a2-a3-a4 cycles weeks total_seconds seed out.json [templates keep short_moves long_moves Tstart Tend]"""
import sys, os, random, time, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from orbit_anneal import Family, lens, mx
v = int(sys.argv[1]); F = Family(v, mx(sys.argv[2]), lens(sys.argv[3]), lens(sys.argv[4])); secs = float(sys.argv[5]); rng = random.Random(int(sys.argv[6])); out = sys.argv[7]
N, K, sm, lm, Ta, Tb = (sys.argv[8:] + ["150", "8", "1e6", "8e6", "0.55", "0.25"][len(sys.argv) - 8:])[:6]
assert F.ok, "no template"; t0 = time.time(); T = {}
for _ in range(20 * int(N)):
    tp = F.sample(rng); T.setdefault(repr(sorted(tp)), tp)
    if len(T) >= int(N): break
R = collections.defaultdict(list)
for k, tp in T.items():
    b, g = F.run(rng, "0.4", [sm, Ta, Tb], out, tp); R[k].append(b)
    if b == 0: print("FOUND", g, flush=True); sys.exit()
    if time.time() - t0 > secs / 2: break
top = sorted(R, key=lambda k: min(R[k])); print(len(T), "templates, short runs", [min(R[k]) for k in top[:20]], f"{time.time()-t0:.0f}s", flush=True)
i = 0; L = collections.defaultdict(list); K = min(int(K), len(top))
while time.time() - t0 < secs:
    k = top[i % K]; i += 1; b, g = F.run(rng, "60", [lm, Ta, Tb], out, T[k]); L[k].append(b)
    print(b, g, flush=True) if b <= 2 else None
    if b == 0: print("FOUND", out, g, f"{time.time()-t0:.0f}s", flush=True); sys.exit()
    if i % (3 * K) == 0: top[:K] = sorted(top[:K], key=lambda k: sorted(L[k])[:2]); K = max(min(3, len(top)), K * 2 // 3)
for k in sorted(L, key=lambda k: min(L[k])): print(sorted(L[k])[:12], [g for _, _, g in T[k]], flush=True)
