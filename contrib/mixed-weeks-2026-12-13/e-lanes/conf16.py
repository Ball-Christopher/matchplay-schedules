"""16 bowlers, mix 3/0/4: random (16_4) configurations of foursomes with a cyclic symmetry whose leave is NOT four K4s,
then weeks + lanes together (joint.py, 4 lane pairs). usage: conf16.py SEED SECONDS"""
import sys, json, random, time, subprocess, os
from itertools import combinations
from collections import Counter, defaultdict
from ortools.sat.python import cp_model
seed, tot = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time(); v = 16; res = Counter(); seen = set(); n = 0
H = os.path.dirname(os.path.abspath(__file__))
while time.time() - t0 < tot:
    cyc = rng.choice([[16], [8, 8], [4] * 4, [2] * 8, [15, 1], [5, 5, 5, 1], [3] * 5 + [1], [7, 7, 1, 1], [1] * 16, [6, 6, 3, 1], [4, 4, 4, 2, 2], [2] * 7 + [1, 1], [3] * 4 + [1] * 4])
    st = []; orb = []
    for i, s in enumerate(cyc): st.append(len(orb)); orb += [i] * s
    g = lambda p: st[orb[p]] + (p - st[orb[p]] + 1) % cyc[orb[p]]
    M = cp_model.CpModel(); X = []; cov = defaultdict(list); inc = defaultdict(list); s = set()
    for B in combinations(range(v), 4):
        if B in s: continue
        O = []; C = B
        while C not in O: O.append(C); C = tuple(sorted(map(g, C)))
        s |= set(O); c = Counter(q for b in O for q in combinations(b, 2))
        if max(c.values()) > 1: continue
        x = M.NewBoolVar(''); X.append((x, O))
        for q in c: cov[q].append(x)
        for b in O:
            for p in b: inc[p].append(x)
    for q in cov: M.AddAtMostOne(cov[q])
    for p in range(v): M.Add(sum(inc[p]) == 4)
    M.Maximize(sum(rng.randint(0, 9) * x for x, _ in X))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = 2; S.parameters.num_workers = 2; S.parameters.random_seed = rng.randrange(10**6)
    if S.Solve(M) not in (2, 4): continue
    bl = [b for x, O in X if S.Value(x) for b in O]; use = {q for b in bl for q in combinations(b, 2)}
    lv = [q for q in combinations(range(v), 2) if q not in use]; tri = sum(all(q in set(lv) for q in combinations(t, 2)) for t in combinations(range(v), 3))
    key = tuple(sorted(bl))
    if key in seen: continue
    seen.add(key)
    if tri == 16: res['4K4'] += 1; continue
    n += 1; f = f'{H}/runs/conf16_{seed}.json'; json.dump({'players': v, 'weeks': [[[p + 1 for p in b] for b in bl + lv]] + [[]] * 6}, open(f, 'w'))
    o = subprocess.run([sys.executable, H + '/joint.py', f, f'{H}/runs/conf16_{seed}_out.json', '4', '25', '3', '1'], capture_output=True, text=True).stdout.strip().split('\n')
    w = [l for l in o if 'wrote' in l or ' G ' in l]; res[w[0].split('G 4 ')[-1].split()[0] + (' ' + w[-1].split()[-1] if len(w) > 1 else '')] += 1
    if len(w) > 1:
        k = int(w[-1].split()[-1]); print(cyc, 'triangles', tri, w[0].split('G 4 ')[-1], 'off', k, flush=True); os.replace(f'{H}/runs/conf16_{seed}_out.json', f'{H}/runs/conf16_off{k}_{seed}.json')
        if k == 0: break
print(dict(res), flush=True)
