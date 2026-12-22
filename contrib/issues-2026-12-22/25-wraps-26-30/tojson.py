"""lanefast output -> library JSON grid. usage: tojson.py problems.in lanefast_out index out.json"""
import sys, json
from climb_read import read
W, (v, R, n) = read(sys.argv[1])[int(sys.argv[3])]; L = open(sys.argv[2]).read().split('\n'); j = next(i for i, l in enumerate(L) if l.startswith(sys.argv[3] + ' wraps')); G = [[None] * n for _ in range(R)]
for w in range(R):
    for g, l in zip(W[w], map(int, L[j+1+w].split())): G[w][l] = list(g) if G[w][l] is None else {'wrapped': [G[w][l], list(g)]}
json.dump({'players': v, 'lane_pairs': n, 'weeks': G}, open(sys.argv[4], 'w'))
