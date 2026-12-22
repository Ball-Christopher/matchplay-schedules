"""Season text + lan output -> library JSON. Puts the weeks in the order with the fewest same-lane moves (exact, dynamic programme over sets of
weeks), then evens the positions (tools/positions.py). usage: finish.py season.txt lan.out out.json "method" """
import json, sys
import numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, '../../../tools'); from positions import assign
t = open(sys.argv[1]).read().split('\n'); v, G, R = map(int, t[0].split()); W = []
for l in t[1:R + 1]:
    x = list(map(int, l.split())); n = x[0]; i = 1; w = []
    for _ in range(n): k = x[i]; w.append([p + 1 for p in x[i + 1:i + 1 + k]]); i += k + 1
    W.append(w)
o = open(sys.argv[2]).read().split('\n')[1:]; L = []
for w in range(R):
    L.append([[W[w][g] for g in map(int, o[w * G + i].split()[1:])] for i in range(G)])
at = np.zeros((R, v + 1), int)
for w in range(R):
    for l in range(G):
        for g in L[w][l]:
            for p in g: at[w][p] = l
s = [[int((at[a][1:] == at[b][1:]).sum()) for b in range(R)] for a in range(R)]
F = 1 << R; C = np.full((F, R), 999); P = np.full((F, R), -1)
for i in range(R): C[1 << i][i] = 0
S = np.array(s)
for m in range(1, F):
    if m & (m - 1) == 0: continue
    for i in range(R):
        if m >> i & 1: c = C[m ^ (1 << i)] + S[i]; j = int(c.argmin()); C[m][i] = c[j]; P[m][i] = j
m = F - 1; i = int(C[m].argmin()); best = int(C[m][i]); order = []
while i >= 0: order.append(i); j = int(P[m][i]); m ^= 1 << i; i = j
L = [L[w] for w in order]
for k in (2, 3, 4):
    pos = [[(l, i) for l in range(G) for i, g in enumerate(wk[l]) if len(g) == k] for wk in L]
    a = assign([[wk[l][i] for l, i in q] for wk, q in zip(L, pos)], k)
    for wk, q, r in zip(L, pos, a):
        for (l, i), g in zip(q, r): wk[l][i] = list(g)
json.dump({'players': v, 'lane_pairs': G, 'method': sys.argv[4], 'weeks': [[None if not e else e[0] if len(e) == 1 else {'wrapped': e} for e in wk] for wk in L]}, open(sys.argv[3], 'w'))
print(sys.argv[3], 'same-lane moves', best)
