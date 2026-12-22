"""Size of the full symmetry group of a draw (bowlers, lane pairs and blocks moved together). usage: aut.py < SOL lines"""
import sys, pynauty
for line in sys.stdin:
    if not line.startswith('SOL'): continue
    v = list(map(int, line.split()[2:])); L = [v[50*b:50*b+50] for b in range(9)]
    # vertices: 50 bowlers, 90 groups, 10 lanes, 9 blocks
    adj = {50+10*b+l: [p for p in range(50) if L[b][p] == l]+[140+l, 150+b] for b in range(9) for l in range(10)}
    g = pynauty.Graph(159, adjacency_dict=adj, vertex_coloring=[set(range(50)), set(range(50, 140)), set(range(140, 150)), set(range(150, 159))])
    a = pynauty.autgrp(g); print(line.split()[1], 'group order', a[1]*10**a[2], 'bowler orbits', len({a[3][p] for p in range(50)}), 'certificate', hash(pynauty.certificate(g)) % 10**8)
