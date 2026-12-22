"""List every way to sort the 95 groups (each matched pair deleted from v32_1-0-10) into 11 weeks of at most 9 groups, with at most EX groups over nine in all (EX <= 2).
Complete when a pair prints 'all'. Weeks are labelled by bowler 1's groups, so each sorting appears once. usage: enum30.py design.json EX limit out.in secsPerPair"""
import json, sys, random, time
from pysat.solvers import Solver
from pysat.card import CardEnc
from res32 import flat, delete
src, EX, LIM, out, T = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], float(sys.argv[5]); R = 11
base = [g for w in flat(json.load(open(src))) for g in w]; f = open(out, 'w'); tot = 0
for i, pr in enumerate([g for g in base if len(g) == 2]):
    bl = delete(base, pr); random.Random(i).shuffle(bl); nb = len(bl); x = lambda b, w: b * R + w + 1; top = nb * R; c = []
    def am(l, k=1):
        global top
        e = CardEnc.atmost(l, k, top_id=top, encoding=1); top = max(top, e.nv); c.extend(e.clauses)
    for b in range(nb): l = [x(b, w) for w in range(R)]; c.append(l); am(l)
    for p in range(1, 31):
        th = [b for b in range(nb) if p in bl[b]]
        for w in range(R): l = [x(b, w) for b in th]; c.append(l); am(l)
        if p == 1: c.extend([x(b, w)] for w, b in enumerate(th))
    ex = []; D = [b for b in range(nb) if len(bl[b]) == 2]
    for w in range(R):
        top += 1; ex.append(top); am([x(b, w) for b in range(nb)] + [-top], 10) if EX < 2 else None; y = ex[-1]
        for j in range(len(D)): c.append([-y] + [x(b, w) for b in D[:j] + D[j + 1:]])
        if EX > 1:                                    # a week of 11 is two over and needs four doubles
            top += 1; u = top; ex.append(u); c.append([-u, y]); am([x(b, w) for b in range(nb)] + [-y, -u], 11)
            dn = [-x(b, w) for b in D]; e = CardEnc.atmost(dn, len(D) - 4, top_id=top, encoding=1); top = max(top, e.nv); c.extend(q + [-u] for q in e.clauses)
    if EX: am(ex, EX)
    else: c.extend([-y] for y in ex)
    s = Solver('cadical195', bootstrap_with=c); n = 0; t = time.time(); st = 'limit'
    while n < LIM and time.time() - t < T:
        if not s.solve(): st = 'all'; break
        m = s.get_model(); z = [(b, w) for b in range(nb) for w in range(R) if m[x(b, w) - 1] > 0]; s.add_clause([-x(b, w) for b, w in z]); n += 1
        W = [[] for _ in range(R)]
        for b, w in z: W[w].append(bl[b])
        f.write('30 11 9\n' + ''.join(f'{len(w)} ' + ' '.join(f'{len(g)} ' + ' '.join(map(str, g)) for g in w) + '\n' for w in W))
    tot += n; f.flush(); print(i, pr, n, st, f'{time.time()-t:.0f}s', flush=True)
print('total', tot)
