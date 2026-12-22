"""Exact week order (fewest same-lane moves, then distance) for lanes already fixed, rounds kept in turn: reorder.py lanes.txt R out"""
import json, sys
W = json.load(open('weeks_b.json')); R = int(sys.argv[2]); L = open(sys.argv[1]).read().splitlines(); names = [list(map(int, x.split())) for x in L[13 * R:]]; rounds = [L[13 * r:13 * r + 13] for r in range(R)]
def at(line):
    r, w, *l = map(int, line.split()); return {names[r][p - 1]: x for g, x in zip(W[w], l) for p in g}
cost = lambda a, b: sum(100000 if a[p] == b[p] else abs(a[p] - b[p]) for p in a)
state = None
for rd in rounds:
    A = [at(x) for x in rd]; c = [[cost(a, b) for b in A] for a in A]
    f = {(1 << j, j): (0, ()) if state is None else min((v + cost(E, A[j]), o) for v, o, E in state) for j in range(13)}
    for q in range(1, 8192):
        for w in range(13):
            if (q, w) in f:
                v, o = f[q, w]
                for u in range(13):
                    if not q >> u & 1:
                        k = (q | 1 << u, u)
                        if k not in f or f[k][0] > v + c[w][u]: f[k] = (v + c[w][u], (o, rd[w]))
    state = [(f[8191, j][0], (f[8191, j][1], rd[j]), A[j]) for j in range(13)]
v, o, _ = min(state, key=lambda s: s[0]); out = []
while o: o, x = o; out.append(x)
print('same-lane', v // 100000, 'walk', v % 100000); open(sys.argv[3], 'w').write('\n'.join(out[::-1] + L[13 * R:]) + '\n')
