"""3w18_oil: of the equally good new orders, take one whose last week also joins 3w18_oil_x2_5pat's round 2 with no more same-lane moves than now."""
import json
from pick import C, score
from measure import measure, LIB
from finish import build
o1 = json.loads((LIB / '3way/v18_oil.json').read_text()); x = json.loads((LIB / '3way/v18_oil_x2_5pat.json').read_text()); mo = measure(o1); G = lambda w: [w[i:i + 3] for i in range(0, 18, 3)]
at = {tuple(sorted(tuple(sorted(g)) for g in G(w))): G(w) for w in x['weeks'][:17]}; O = [G(w) for w in x['weeks']]; best = []
for q, b, c in C['3way/v18_oil']:
    if (q[0], q[1]) > (2, 4) or (q[2], q[3]) >= (2, 51) or q[4] > 1 or q[5] or q[6] > 650 or q[7]: continue
    f = [int(z) + 1 for z in c.split()]; W = [G(f[i:i + 18]) for i in range(0, len(f), 18)]; mp = {}; ok = list(b) == [7, 5, 5]
    for w in W:
        p = at[tuple(sorted(tuple(sorted(g)) for g in w))]
        for l, g in enumerate(p):
            ok &= mp.setdefault(l, [sorted(z) for z in w].index(sorted(g))) == [sorted(z) for z in w].index(sorted(g))
    if not ok: continue
    R = [[None] * 6 for _ in O[17:]]
    for i, w in enumerate(O[17:]):
        for l in range(6): R[i][mp[l]] = w[l]
    m = measure(dict(x, weeks=[[z for g in w for z in g] for w in W + R])); best.append(((m['stay'], m['consec'], m['gap'], q[3], m['walk']), c, b))
best.sort(); print(len(best), best[0][0], 'now', measure(x)['stay'], measure(x)['consec'], measure(x)['gap'], measure(x)['walk']); build('3way/v18_oil', [int(z) for z in best[0][1].split()], list(best[0][2]))
