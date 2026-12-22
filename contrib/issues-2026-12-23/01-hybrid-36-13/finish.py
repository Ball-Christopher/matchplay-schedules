"""Season with lanes -> library JSON: week order and lane-pair names from walk.c (issue 21: fewest same-lane moves first, then least walking), then positions with tools/positions.py per group size.
usage: finish.py in.lan out.json seconds seed "method" """
import json, sys, subprocess, random
sys.dont_write_bytecode = True; sys.path.insert(0, '../../../tools'); from positions import assign
L = [list(map(int, x.split())) for x in open(sys.argv[1]) if x.strip()]; v, n, R = L[0]; L = L[1:]; S = []
for w in range(R):
    wk = []
    for r in L[w*n:(w+1)*n]:
        g = []; i = 0
        while i < len(r):
            if r[i]: g.append([x + 1 for x in r[i+1:i+1+r[i]]])
            i += r[i] + 1
        wk.append(g)
    S.append(wk)
T = [[0]*v for _ in range(R)]
for w in range(R):
    for l in range(n):
        for g in S[w][l]:
            for p in g: T[w][p-1] = l
o = subprocess.run(['tmp/walk', sys.argv[3], sys.argv[4], '1'], input=f"{v} {n} {R}\n" + '\n'.join(' '.join(map(str, t)) for t in T), text=True, capture_output=True).stdout.strip().split('\n')[-1]; print(o)
a, b, c = o.split('|'); perm = list(map(int, b.split()[1:])); order = list(map(int, c.split()[1:]))
S = [[S[w][perm.index(l)] for l in range(n)] for w in order]
def spread(weeks, k):
    from collections import defaultdict
    c = defaultdict(lambda: [0]*k); m = 0
    for w in weeks:
        for g in w:
            for i, p in enumerate(g): c[p][i] += 1; m = max(m, max(c[p]) - min(c[p]))
    return max(max(x) - min(x) for x in c.values()), m
for k in (2, 3, 4):
    q = [[(l, i) for l in range(n) for i, g in enumerate(w[l]) if len(g) == k] for w in S]; r = assign([[w[l][i] for l, i in z] for w, z in zip(S, q)], k); print('size', k, 'position spread (season, during)', spread(r, k))
    for w, z, y in zip(S, q, r):
        for (l, i), g in zip(z, y): w[l][i] = list(g)
rows = [json.dumps([None if not e else e[0] if len(e) == 1 else {'wrapped': e} for e in w], separators=(',', ':')) for w in S]
open(sys.argv[2], 'w').write('{"players": %d, "lane_pairs": %d, "method": %s,\n "weeks": [\n  %s\n ]}\n' % (v, n, json.dumps(sys.argv[5]), ',\n  '.join(rows)))
