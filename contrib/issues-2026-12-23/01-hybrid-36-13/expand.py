"""pt.cpp solution -> season with lanes. usage: expand.py season.txt model.mod solutions.txt which out.lan"""
import sys, json; from model import load
v, n, R, W = load(sys.argv[1]); m = json.load(open(sys.argv[2] + '.map')); sol = [l for l in open(sys.argv[3]) if l.startswith('SOL')][int(sys.argv[4])]
at = [[[] for _ in range(m['n'])] for _ in range(R)]
for c, part in zip(m['comps'], sol.split('|')[1:]):
    for p, z in enumerate(part.split()):
        s, t = map(int, z.split(':'))
        for w, i, l in c['moves'][(p*c['ns'] + s)*c['turns'] + t]: at[w][l].append(W[w][i])
with open(sys.argv[5], 'w') as f:
    print(v, m['n'], R, file=f)
    for w in at:
        for l in w: print(*([y for g in l for y in [len(g)] + g] or [0]), file=f)
