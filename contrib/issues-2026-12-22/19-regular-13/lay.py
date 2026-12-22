"""Join three rounds from tmp/found*.txt into a season and lay lanes with issue 17's lanes3 (copied binary tmp/lanes3).
python3 lay.py LANES SEED TRIES ITER RESTARTS OUT.json   weights from the environment. Keeps the best over random choices of rounds.
Only the number of fours per bowler matters for joining, so bowlers are renamed by a small backtracking match (sum 4 each)."""
import json, random, subprocess, sys, glob, os
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../../../tools'); import positions
n, seed, tries, IT, RS, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6]
rng = random.Random(seed); pool = {}
for f in glob.glob(HERE + '/tmp/found*.txt'):
    for l in open(f):
        w, F, rest = l.split(' ', 2); d, *wk = rest.strip().split(' / ')
        pool.setdefault((int(w), int(F)), {}).setdefault(d, set()).add(tuple(wk))
pool = {k: {d: sorted(s) for d, s in v.items()} for k, v in pool.items()}
def join(ds):
    """assignments of (fours in round 1, 2, 3) triples summing to 4, or None"""
    c = [Counter(map(int, d)) for d in ds]; res = []
    T = [(a, b, 4 - a - b) for a in c[0] for b in c[1] if 4 - a - b in c[2]]
    def go(left, i, acc):
        if left == 0: res.append(list(acc)); return
        if i == len(T): return
        t = T[i]; m = min(c[j][t[j]] for j in range(3))
        for k in range(m + 1):
            for j in range(3): c[j][t[j]] -= k
            go(left - k, i + 1, acc + [t] * k)
            for j in range(3): c[j][t[j]] += k
    go(13, 0, []); return res
SPL = [((6, 3), (6, 6), (7, 4)), ((6, 6), (6, 6), (7, 1)), ((5, 8), (7, 1), (7, 4)), ((5, 8), (6, 3), (8, 2))]
def options():
    o = []
    for s in SPL:
        if all(k in pool for k in s):
            for a in pool[s[0]]:
                for b in pool[s[1]]:
                    for c in pool[s[2]]:
                        j = join((a, b, c))
                        if j: o.append((s, (a, b, c), j))
    return o
O = options()
if os.environ.get('SPLIT'): O = [o for o in O if '+'.join(str(w) for w, _ in o[0]) == os.environ['SPLIT'] and os.environ.get('DIST', '') in o[1]]
for s, d, j in O: print('possible', s, d, len(j), 'joins;', [len(pool[k][x]) for k, x in zip(s, d)], 'rounds')
def make():
    s, d, js = rng.choice(O); j = rng.choice(js); rng.shuffle(j); weeks = []; order = [0, 1, 2]; rng.shuffle(order); blocks = []
    for r in order:
        wk = [[[ord(c) - 65 for c in g] for g in w.split()] for w in rng.choice(pool[s[r]][d[r]])]
        k = Counter(p for w in wk for g in w if len(g) == 4 for p in g); by = {}
        for p in range(13): by.setdefault(k[p], []).append(p)
        for x in by.values(): rng.shuffle(x)
        name = {by[t[r]].pop(): i for i, t in enumerate(j)}
        weeks += [[[name[p] for p in g] for g in w] for w in wk]; blocks.append(len(wk))
    return blocks, weeks
def text(blocks, weeks):
    """first lane layout: big groups alone, 2-way matches share only when groups outnumber lane pairs"""
    s = f"13 {n} 3\n{' '.join(map(str, blocks))}\n"
    for w in weeks:
        w.sort(key=len, reverse=True); K = len(w); x = max(0, K - n); L = list(range(K - 2*x)) + [K - 2*x + i // 2 for i in range(2*x)]
        assert all(len(g) == 2 for g in w[K - 2*x:]) or not x
        s += f"{K}\n" + ''.join(f"{l} {len(g)} {' '.join(map(str, g))}\n" for l, g in zip(L, w))
    t = 0
    for b in blocks:
        c = Counter(p for w in weeks[t:t+b] for g in w if len(g) == 4 for p in g); s += ' '.join(str(c[p]) for p in range(13)) + '\n'; t += b
    return s
def write(blocks, weeks, line):
    _, o, l, nm = line.split('|'); l = iter(map(int, l.split())); nm = list(map(int, nm.split())); rd = [r for r, b in enumerate(blocks) for _ in range(b)]
    new = [[(next(l), [nm[rd[t]*13 + p] + 1 for p in g]) for g in w] for t, w in enumerate(weeks)]; new = [new[i] for i in map(int, o.split())]
    for k in (2, 3, 4):
        for w, nw in zip(new, positions.assign([[g for _, g in w if len(g) == k] for w in new], k)):
            q = iter(nw)
            for i, (x, g) in enumerate(w):
                if len(g) == k: w[i] = (x, next(q))
    W = []
    for w in new:
        row = [None] * n
        for x, g in w: row[x] = g if row[x] is None else {'wrapped': [row[x], g]}
        W.append(row)
    d = {'players': 13, 'lane_pairs': n, 'lambda': 3, 'blocks': blocks, 'method': 'Three one-meeting rounds annealed separately, joined by matching the number of 4-way weeks per bowler (4 each over the season), then lanes, week order and names annealed together (contrib/issues-2026-12-22/19-regular-13).'}
    body = ',\n'.join('  [' + ', '.join(json.dumps(e) for e in w) + ']' for w in W)
    open(out, 'w').write('{\n' + ''.join(f' {json.dumps(k)}: {json.dumps(x)},\n' for k, x in d.items()) + ' "weeks": [\n' + body + '\n ]\n}\n')
best = 1e9
for z in range(tries):
    b, w = make()
    r = subprocess.run(['nice', '-n', '10', HERE + '/tmp/lanes3', str(seed*1000 + z), IT, RS], input=text(b, w), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True).stdout.strip().split('\n')
    if not r[-1].startswith('BEST'): continue
    c = float(r[-1].split()[1])
    if c < best: best = c; print(z, b, r[-1].split('|')[0], 'wraps', sum(max(0, len(x) - n) for x in w), flush=True); write(b, w, r[-1])
