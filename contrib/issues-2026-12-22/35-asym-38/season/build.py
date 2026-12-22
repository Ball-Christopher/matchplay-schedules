"""Season files from join.cpp or rounds.cpp output, both formats. usage: build.py join.out R L out_hybrid.json out_asym.json
Lane pairs of the whole season are renamed at the end to shorten walks; positions by tools/positions.py over the whole season."""
import json, sys, random
from itertools import combinations
sys.dont_write_bytecode = True; sys.path.insert(0, '../../../../tools')
from positions import assign
W = json.load(open('weeks_b.json')); src, R, L, fh, fa = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]
rows = [list(map(int, l.split())) for l in open(src)]; names = rows[13 * R:]; rows = rows[:13 * R]; cells = []
for r, w, *l in rows:
    c = [[] for _ in range(L)]
    for g, x in zip(W[w], l): c[x].append(sorted(names[r][p - 1] for p in g))
    cells.append(c)
n = len(cells); at = [{p: l for l, c in enumerate(r) for g in c for p in g} for r in cells]
F = [[sum(at[t][p] == a and at[t + 1][p] == b or at[t][p] == b and at[t + 1][p] == a for t in range(n - 1) for p in range(1, 39)) for b in range(L)] for a in range(L)]
cost = lambda q: sum(F[a][b] * abs(q[a] - q[b]) for a in range(L) for b in range(a)); random.seed(1); best = (10**9,)
for _ in range(200):
    q = list(range(L)); random.shuffle(q); c = cost(q); go = True
    while go:
        go = False
        for a, b in combinations(range(L), 2):
            q[a], q[b] = q[b], q[a]; d = cost(q)
            if d < c: c = d; go = True
            else: q[a], q[b] = q[b], q[a]
    best = min(best, (c, q[:]))
new = []
for r in cells:
    x = [None] * L
    for l, c in enumerate(r): x[best[1][l]] = c
    new.append(x)
cells = new
def pos(weeks):   # weeks: list of dict key -> group; balanced positions within each group size
    out = [dict() for _ in weeks]
    for k in (2, 4):
        z = [{i: g for i, g in w.items() if len(g) == k} for w in weeks]; o = assign([list(w.values()) for w in z], k)
        for d, w, r in zip(out, z, o): d.update(zip(w, map(list, r)))
    return out
H = pos([{(l, i): g for l, c in enumerate(r) for i, g in enumerate(c)} for r in cells])
A = pos([{l: sorted(p for g in c for p in g) for l, c in enumerate(r) if c} for r in cells])
hy = [[None if not c else h[l, 0] if len(c) == 1 else {'wrapped': [h[l, 0], h[l, 1]]} for l, c in enumerate(r)] for r, h in zip(cells, H)]
asy = [[None if not c else a[l] if len(c) == 1 else {'group': a[l], 'scored': sorted(c)} for l, c in enumerate(r)] for r, a in zip(cells, A)]
m = ('Copies of the 13-week one-meeting round (`rounds`), the later ones with new names and lane pairs, chosen by annealing so that no bowler doubles up on the same lane pair in two rounds '
     '(so the season is exact as well as each round) and no group is repeated. Week order by exact path search inside every round and over the joins. Positions by equitable edge-colouring (tools/positions.py).')
if len(sys.argv) > 6: m = sys.argv[6]
for f, w, s in ((fh, hy, 'hybrid/files/v38_1-0-12_mixed.json'), (fa, asy, 'hybrid/asymmetric/draws/v38_13w_1-0-12.json')):
    d = {'players': 38, 'lane_pairs': L, 'lambda': R, 'blocks': [13] * R, 'rounds': [s] * R, 'method': m}
    open(f, 'w').write('{\n ' + ',\n '.join([json.dumps(k) + ': ' + json.dumps(v) for k, v in d.items()] + ['"weeks": [\n' + ',\n'.join('  ' + json.dumps(x) for x in w) + '\n ]']) + '\n}\n')
