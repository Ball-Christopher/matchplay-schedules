"""S(2,4,25) list -> one line per (design, bowler to remove up to symmetry): design, removed point, group order, 42 fours, 8 trios (0..23). usage: orbpts.py sts.json out"""
import json, sys, pynauty
f = open(sys.argv[2], 'w'); n = 0
for i, B in enumerate(json.load(open(sys.argv[1]))):
    g = pynauty.autgrp(pynauty.Graph(75, adjacency_dict={25 + j: list(b) for j, b in enumerate(B)}, vertex_coloring=[set(range(25)), set(range(25, 75))]))
    for p in sorted(set(g[3][:25])):
        r = lambda x: x - (x > p)
        F = [[r(x) for x in b] for b in B if p not in b]; T = [[r(x) for x in b if x != p] for b in B if p in b]; assert len(F) == 42 and len(T) == 8
        f.write(f'{i} {p} {round(g[1]*10**g[2])} ' + ' '.join(str(x) for b in F + T for x in b) + '\n'); n += 1
print(n)
