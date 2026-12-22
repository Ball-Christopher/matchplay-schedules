"""Turn a BEST line of fast into a season file. python3 write.py ROUND_A ROUND_B POLISH_OUT OUT.json METHOD SOURCE_A SOURCE_B
Weeks and lanes come from the line; positions from the library's tools/positions.py, one group size at a time, over the season."""
import sys, json, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../tools')); import positions
def rd(f):
    L = open(f).read().split('\n'); v, n, W = map(int, L[0].split()); R = []
    for l in L[1:W + 1]:
        x = list(map(int, l.split())); i = 0; w = []
        for _ in range(n):
            k = x[i]; i += 1
            for _ in range(k): s = x[i]; w.append(x[i + 1:i + 1 + s]); i += 1 + s
        R.append(w)
    return v, n, R
v, n, A = rd(sys.argv[1]); _, _, B = rd(sys.argv[2]); line = [l for l in open(sys.argv[3]) if l.startswith('BEST')][-1]
_, o, la, pm = line.split('|'); o, la, pm = (list(map(int, z.split())) for z in (o, la, pm)); it = iter(la); W = []
for r, X in enumerate((A, B)):
    for w in X: W.append([(next(it), [(pm[p] if r else p) + 1 for p in g]) for g in w])
W = [W[t] for t in o]
for k in (2, 3, 4):
    new = positions.assign([[g for _, g in w if len(g) == k] for w in W], k)
    for w, nw in zip(W, new):
        q = iter(nw)
        for i, (l, g) in enumerate(w):
            if len(g) == k: w[i] = (l, next(q))
out = []
for w in W:
    row = [None] * n
    for l, g in w: row[l] = g if row[l] is None else {'wrapped': [row[l], g]}
    out.append(row)
d = {'players': v, 'lane_pairs': n, 'lambda': 2, 'blocks': [len(A), len(B)], 'rounds': sys.argv[6:8], 'method': sys.argv[5]}
open(sys.argv[4], 'w').write('{\n' + ''.join(f' {json.dumps(k)}: {json.dumps(x)},\n' for k, x in d.items()) + ' "weeks": [\n' + ',\n'.join('  [' + ', '.join(json.dumps(e) for e in w) + ']' for w in out) + '\n ]\n}\n')
