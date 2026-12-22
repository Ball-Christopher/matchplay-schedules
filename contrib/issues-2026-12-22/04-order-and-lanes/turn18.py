"""3w18: the groups have a symmetry of order 17. Turning the new round 1 by it changes no measure of the one-round file, but decides how it joins the present round 2.
Try all 17 turns and all 720 lane names for round 2 (whose bowlers keep their names, so no group comes back); write the best round 1 to draws/3way_v18 for x2.py's file writer."""
import json, itertools, pynauty, numpy as np, x2, aut
from measure import measure, LIB
from finish import build
from pick import C, score
from pathlib import Path
old = json.loads((LIB / '3way/v18_x2.json').read_text()); one = json.loads((LIB / '3way/v18.json').read_text()); mo, m1 = measure(old), measure(one); g = pynauty.autgrp(aut.G(one))[0][0][:18]
B = [[w[i:i + 3] for i in range(0, 18, 3)] for w in old['weeks'][17:]]; cb = np.zeros((19, 6), int)
for w in B:
    for l, q in enumerate(w):
        for p in q: cb[p, l] += 1
cand = []
for q, b, c in C['3way/v18']:
    if q[:2] <= (2, 8) and q[2:4] <= (3, 42) and q[4] <= 12 and q[5] <= 3 and q[6] <= 620 and not q[7]: cand.append((score(dict(spread=q[:2], gap=q[2:4], stay=q[4], consec=q[5], walk=q[6])), tuple(map(int, c.split()))))
cand.sort(); best = None; print(len(cand), 'orders')
for s0, c in cand[:40]:
    f = list(c)
    for t in range(17):
        f = [g[x] for x in f]; A = [[[x + 1 for x in f[w * 18 + l * 3:w * 18 + l * 3 + 3]] for l in range(6)] for w in range(17)]; ca = np.zeros((19, 6), int)
        for w in A:
            for l, q in enumerate(w):
                for p in q: ca[p, l] += 1
        jc = sum(len(set(a) & set(b)) == 2 for a in A[-1] for b in B[0]) + 3 * sum(set(a) == set(b) for a in A[-1] for b in B[0])
        if jc: continue
        for pi in itertools.permutations(range(6)):   # round 2's lane l becomes pi[l]
            s = ca[1:, list(pi)] + cb[1:]
            if s.min() < 5 or s.max() > 6: continue
            R = [[None] * 6 for _ in B]
            for i, w in enumerate(B):
                for l in range(6): R[i][pi[l]] = w[l]
            m = measure(dict(old, weeks=x2.flat(A + R))); e = x2.key_(m, mo, A + R, None)
            if best is None or e < best[0]: best = (e, f[:], R, m); print(e, m['stay'], m['consec'], m['gap'], m['walk'], flush=True)
json.dump(dict(f=best[1], R=best[2]), open('out/turn18.json', 'w')); build('3way/v18', best[1], [0])
