"""Turn a "SOL n ..." line of two_plus_one (or a starter.py JSON) into a library-format file.
Chooses the order of the patterns, of the weeks inside each pattern and the names of the lane pairs (none of which changes the
season or pattern lane balance) to cut same-lane repeats, couples meeting in consecutive weeks, weeks with spread 2 and walking.
usage: finish.py sols.txt|start.json[,start2.json...] out.json iterations seed"""
import sys, json, re, math, random
from collections import Counter
from itertools import combinations
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'tools'))
from positions import assign
src, out, iters, seed = sys.argv[1], Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); rng = random.Random(seed)
def expand(line):
    q = [int(x) for x in line.split()[1:]]; n = q.pop(0); m = n - 1; v = 3 * n
    nm = lambda p: 'ijk'[p - 3 * m] if p >= 3 * m else 'abc'[p // m] + str(p % m)
    sh = lambda p, s: p if p >= 3 * m else p // m * m + (p % m + s) % m
    blocks, desc = [], []
    for k in range(3):
        b, q = q[:v], q[v:]; W = []
        for s in range(m):
            w = [None] * n
            for l in range(n): w[l if l == m else (l + s) % m] = [sh(p, s) + 1 for p in b[3 * l:3 * l + 3]]
            W.append(w)
        desc.append('pattern base week ' + ' '.join('{' + ','.join(nm(p) for p in sorted(b[3 * l:3 * l + 3])) + '}' for l in range(n)))
        if k < 2:
            f, q = q[:4], q[4:]; w = [None] * n; w[m] = [3 * m + 1, 3 * m + 2, 3 * m + 3]
            for s in range(m): w[(f[0] + s) % m] = [sh(f[1], s) + 1, sh(m + f[2], s) + 1, sh(2 * m + f[3], s) + 1]
            W.append(w); desc[-1] += ' plus the fixed week {a%d,b%d,c%d} from lane %d, {i,j,k} on lane %d' % (f[1], f[2], f[3], f[0], m)
        blocks.append(W)
    return n, blocks, desc
if src.endswith('.json'):
    cands = []                                  # one file or several, comma separated
    for one in src.split(','):
      d = json.load(open(one)); n = d['players'] // 3; a = 0; cands.append((n, [], [d['method']]))
      for b in d['blocks']: cands[-1][1].append([[w[3 * l:3 * l + 3] for l in range(n)] for w in d['weeks'][a:a + b]]); a += b
else: cands = [expand(x) for x in open(src) if x.startswith('SOL')]
best = None
for ci, (n, blocks, desc) in enumerate(cands):
    v = 3 * n; m = n - 1; P = list(combinations(range(v), 2)); ix = {p: i for i, p in enumerate(P)}
    pos = [np.array([[next(l for l in range(n) if p + 1 in w[l]) for p in range(v)] for w in B]) for B in blocks]
    mt = []
    for B in blocks:
        M = np.zeros((len(B), len(P)), int)
        for i, w in enumerate(B):
            for t in w:
                for c in combinations(sorted(x - 1 for x in t), 2): M[i, ix[c]] += 1
        mt.append(M)
    def order_cost(bo, wo):
        L = np.concatenate([pos[k][wo[k]] for k in bo]); M = np.concatenate([mt[k][wo[k]] for k in bo])
        cs = M.cumsum(0); sp = cs.max(1) - cs.min(1)
        return 100 * int((L[1:] == L[:-1]).sum()) + 100 * int((M[1:] & M[:-1]).sum()) + 1000 * int((sp > 2).sum()) + 10 * int((sp == 2).sum()), L
    for bo in ([0, 1, 2], [1, 0, 2], [0, 2, 1], [1, 2, 0], [2, 0, 1], [2, 1, 0]):
        wo = [list(range(len(B))) for B in blocks]
        for w in wo: rng.shuffle(w)
        c, _ = order_cost(bo, wo); T = 60
        for it in range(iters):
            T = 60 * (1 - it / iters) + 1; k = rng.randrange(3); i, j = rng.sample(range(len(wo[k])), 2); wo[k][i], wo[k][j] = wo[k][j], wo[k][i]
            c2, _ = order_cost(bo, wo)
            if c2 <= c or rng.random() < math.exp((c - c2) / T): c = c2
            else: wo[k][i], wo[k][j] = wo[k][j], wo[k][i]
        if best is None or c < best[0]: best = (c, ci, list(bo), [list(w) for w in wo]); print('cand', ci, 'order', bo, 'cost', c, flush=True)
c, ci, bo, wo = best; n, blocks, desc = cands[ci]; v = 3 * n
pos = [np.array([[next(l for l in range(n) if p + 1 in w[l]) for p in range(v)] for w in B]) for B in blocks]
L = np.concatenate([pos[k][wo[k]] for k in bo]); A = np.zeros((n, n), int); np.add.at(A, (L[:-1].ravel(), L[1:].ravel()), 1)
wk = lambda q: int((A * np.abs(np.subtract.outer(q, q))).sum()); q = np.arange(n); w = wk(q); bw, bq = w, q.copy()
for it in range(20000):
    T = 30 * (1 - it / 20000) + .1; i, j = rng.sample(range(n), 2); q[[i, j]] = q[[j, i]]; w2 = wk(q)
    if w2 <= w or rng.random() < math.exp((w - w2) / T): w = w2
    else: q[[i, j]] = q[[j, i]]
    if w < bw: bw, bq = w, q.copy()
weeks = []
for k in bo:
    for i in wo[k]:
        row = [None] * n
        for l, t in enumerate(blocks[k][i]): row[bq[l]] = sorted(t)
        weeks.append(row)
weeks = assign(weeks, 3); real = range(1, v + 1); lane, ps, meet, spread, psp = Counter(), Counter(), Counter(), [], []
for w in weeks:
    for l, g in enumerate(w):
        for z, p in enumerate(g): lane[p, l] += 1; ps[p, z] += 1
        meet.update(combinations(sorted(g), 2))
    vals = [meet[x] for x in combinations(real, 2)]; spread.append(max(vals) - min(vals)); psp.append(max(max(ps[p, z] for z in range(3)) - min(ps[p, z] for z in range(3)) for p in real))
bl = [len(blocks[k]) for k in bo]; m = n - 1
exc, a = 0, 0
for b in bl:
    c = Counter((p, l) for w in weeks[a:a + b] for l, g in enumerate(w) for p in g); a += b
    exc += sum(max(0, c[p, l] - -(-b // n)) + max(0, b // n - c[p, l]) for p in real for l in range(n))
END = " Found 22 December 2026 (contrib/issues-2026-12-22/05-pattern-lanes-trios)."
if src.endswith('.json'): method = desc[0] + '. Then the weeks were put in this order and the lane pairs renamed.' + END
else: method = "Every bowler has each lane pair exactly once in each %d-week pattern and at most once in the %d-week one. Bowlers Z_%d x {a,b,c} (bowler = %d*class + x + 1) plus three fixed bowlers i,j,k (%d-%d); x -> x+1 rotates %d lane pairs and fixes one. Trios in lane order before the weeks were put in this order and the lane pairs renamed: " % (n, m, m, m, 3*m+1, 3*m+3, m) + '; '.join(desc[k] for k in bo) + "." + END
d = {"players": v, "group": 3, "rounds": 1, "lambda": 2, "blocks": bl, "lane_balance_exact": True, "lane_off_bowlers": 0,
     "lane_counts": {str(p): [lane[p, l] for l in range(n)] for p in real}, "position_counts": {str(p): [ps[p, z] for z in range(3)] for p in real},
     "prefix_spread": spread, "worst_prefix_spread": max(spread[:-1]), "position_prefix_spread": psp,
     "method": method,
     "weeks": [[p for g in w for p in g] for w in weeks]}
row = lambda w: '  ' + json.dumps(w)
out.write_text('{\n ' + ',\n '.join(json.dumps(k) + ': ' + json.dumps(x) for k, x in d.items() if k != 'weeks') + ',\n "weeks": [\n' + ',\n'.join(map(row, d['weeks'])) + '\n ]\n}\n')
s = 1; txt = [f'# {v} bowlers, groups of 3, {v-1} weeks, every couple meets exactly twice.', f"# Oil-pattern blocks (consecutive weeks): {' + '.join(map(str, bl))} = {v-1} weeks; no couple meets twice on one pattern."]
for i, b in enumerate(bl): txt.append(f'#   block {i+1}: weeks {s}-{s+b-1}'); s += b
txt += [f'# Lane pairs = consecutive groups of 3 in each week; lane balance exact: true; visits off even within patterns: {exc}. Worst prefix spread {max(spread[:-1])}.', '[schedule]', 'weeks = ['] + [row(w) + ',' for w in d['weeks']] + [']']
out.with_suffix('.toml').write_text('\n'.join(txt) + '\n')
