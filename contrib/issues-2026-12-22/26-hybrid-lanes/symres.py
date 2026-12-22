"""Splits into weeks that keep a symmetry of order p of the groups (CP-SAT), for symlan.cpp.
usage: symres.py season.json G c m outprefix N seed [ptype index] : c = lane-pair cycles of length p, m = week cycles of length p; the rest are fixed.
A group kept by the symmetry must be in a fixed week on a fixed lane pair; any other group in a fixed week takes a whole cycle of lane pairs."""
import json, sys, random, time
from ortools.sat.python import cp_model
from aut import autos, elements, order, flat, ctype
src, G, c, m, out, N, seed = sys.argv[1], *map(int, sys.argv[2:5]), sys.argv[5], int(sys.argv[6]), int(sys.argv[7])
P = int(sys.argv[8]) if len(sys.argv) > 8 else 3; pick = int(sys.argv[9]) if len(sys.argv) > 9 else 0
d = json.load(open(src)); v = d['players']; R = len(d['weeks']); B = flat(d); S = set(B)
g, o = autos(B, v); E = [s for s in elements(g, v) if order(s) == P]
kinds = {}
for s in sorted(E): kinds.setdefault((ctype(s), sum(tuple(sorted(s[x] for x in b)) == b for b in B)), s)
key = sorted(kinds)[pick]; sg = kinds[key]; print('symmetry', key, 'of', sorted(kinds), flush=True)
im = lambda b: tuple(sorted(sg[x] for x in b)); orb = []; seen = set()
for b in B:
    if b in seen: continue
    q = [b]
    while im(q[-1]) != b: q.append(im(q[-1]))
    seen |= set(q); orb.append(q)
cyc = []; seen = set(); lab = [None] * v
for x in range(v):
    if x in seen: continue
    q = [x]
    while sg[q[-1]] != x: q.append(sg[q[-1]])
    seen |= set(q)
    for k, y in enumerate(q): lab[y] = (len(cyc), k)
    cyc.append(q)
fw = R - P * m; fl = G - P * c; rng = random.Random(seed); n = 0
print('group orbits', len(orb), 'fixed groups', sum(len(q) == 1 for q in orb), 'fixed weeks', fw, 'fixed lane pairs', fl, flush=True)
while n < N:
    t = time.time(); M = cp_model.CpModel(); x = {}
    rng.shuffle(orb)
    for i, q in enumerate(orb):
        for w in range(fw): x[i, w, 0] = M.NewBoolVar('')
        if len(q) > 1:
            for w in range(fw, fw + m):
                for s in range(P): x[i, w, s] = M.NewBoolVar('')
        M.AddExactlyOne(b for (j, w, s), b in x.items() if j == i)
    for w in range(fw):
        for o_, cy in enumerate(cyc):
            # a cycle of bowlers is served once: by its own group, or by one member position of a moving group
            M.Add(sum((1 if len(q) == 1 else sum(lab[p][0] == o_ for p in q[0]) * (1 if len(cy) > 1 else P)) * x[i, w, 0] for i, q in enumerate(orb) if any(p in cy for b in q for p in b)) == 1)
        M.Add(sum(x[i, w, 0] for i, q in enumerate(orb) if len(q) == 1) <= fl)
        M.Add(sum((1 if len(q[0]) == 2 else 2) * x[i, w, 0] for i, q in enumerate(orb) if len(q) > 1) <= 2 * c)
    for w in range(fw, fw + m):
        for p in range(v): M.AddExactlyOne(x[i, w, s] for i, q in enumerate(orb) if len(q) > 1 for s in range(P) if p in q[s])
        M.Add(sum((1 if len(q[0]) == 2 else 2) * x[i, w, s] for i, q in enumerate(orb) if len(q) > 1 for s in range(P)) <= 2 * G)
    s_ = cp_model.CpSolver(); s_.parameters.max_time_in_seconds = 90; s_.parameters.num_workers = 1; s_.parameters.randomize_search = True; s_.parameters.random_seed = rng.randrange(10**6)
    st = s_.Solve(M); print(n, s_.StatusName(st), f'{time.time()-t:.1f}s', flush=True)
    if st not in (2, 4): break
    L = []
    for w in range(fw + m):
        U = [orb[i][s] + (() if len(orb[i]) > 1 else ('F',)) for (i, ww, s), b in x.items() if ww == w and s_.Value(b)]
        L.append(f'{int(w < fw)} {len(U)}  ' + '  '.join(f'{int(u[-1] == "F")} {len([z for z in u if z != "F"])} ' + ' '.join(f'{lab[z][0]} {lab[z][1]}' for z in u if z != 'F') for u in U))
    open(f'{out}{seed}_{n}.txt', 'w').write(f'{P} {len(cyc)} {c} {fl} {fw + m} {R}\n' + ' '.join(map(str, [len(cy) for cy in cyc])) + '\n' + '\n'.join(' '.join(map(str, cy)) for cy in cyc) + '\n' + '\n'.join(L) + '\n'); n += 1
