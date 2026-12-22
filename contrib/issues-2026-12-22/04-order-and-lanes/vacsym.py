"""Vacancy inputs that keep a symmetry of the full round: bowler p (one per orbit) becomes the empty slot. vacsym.py FULLINPUT(3w27s9) VACFILE(3way/v27_vacant)"""
import sys, json
from measure import measure
import tempfile
src, vf = sys.argv[1], sys.argv[2]
T = open(f'in/{src}.txt').read().split('\n'); h = T[0].split(); v = int(h[0]); W = [list(map(int, x.split())) for x in T[2:] if x]
S = open(f'in/{src}.sym').read().split('\n'); ph = list(map(int, S[1].split())); m = measure(json.load(open(f'../../../{vf}.json'))); seen = set()
base = vf.replace('way/v', 'w'); L = v // int(h[1]); lo, hi = len(W) // L, -(-len(W) // L); vs = sum(max(0, c - hi) + max(0, lo - c) for c in m['vac'])
for p in range(v):
    if p in seen: continue
    x = p
    while x not in seen: seen.add(x); x = ph[x]
    sw = lambda y: v - 1 if y == p else p if y == v - 1 else y
    n = f'{base}_{src[-3:].lstrip("0123456789")}p{p}'; h2 = h[:]; h2[3] = '1'
    if 'patt' not in m: h2 = h2[:4] + ['1', str(len(W))]
    open(f'in/{n}.txt', 'w').write(' '.join(h2) + f"\n{m['spread'][0]} {m['spread'][1]} {m['gap'][0]} {m['gap'][1]} {m['stay']} {m['consec']} {m['walk']} {m['season']} {m.get('patt', 0)} {vs}\n" + '\n'.join(' '.join(str(sw(y)) for y in w) for w in W) + '\n')
    q = [0] * v
    for y in range(v): q[sw(y)] = sw(ph[y])
    open(f'in/{n}.sym', 'w').write(S[0] + '\n' + ' '.join(map(str, q)) + '\n' + S[2] + '\n'); print(n)
