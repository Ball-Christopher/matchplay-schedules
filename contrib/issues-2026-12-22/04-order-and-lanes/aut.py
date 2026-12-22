"""Automorphism group size of each file's groups (weeks unordered, lanes ignored), and of groups with lanes."""
import sys, json, pynauty
from pathlib import Path
def G(d, lanes=False):
    v, k, W = d['players'], d['group'], d['weeks']; n = v // k; r = len(W); N = v + r + r * n + (n if lanes else 0); adj = {}
    vac = d.get('vacant')
    for w in range(r):
        adj[v + w] = [v + r + w * n + l for l in range(n)]
        for l in range(n): adj[v + r + w * n + l] = [x - 1 for x in W[w][l * k:l * k + k]] + ([v + r + r * n + l] if lanes else [])
    col = [set(x for x in range(v) if x + 1 != vac)] + ([{vac - 1}] if vac else []) + [set(range(v, v + r)), set(range(v + r, v + r + r * n))] + ([set(range(v + r + r * n, N))] if lanes else [])
    return pynauty.Graph(N, adjacency_dict=adj, vertex_coloring=col)
if __name__ == '__main__':
    for p in sys.argv[1:]:
        d = json.loads(Path(p).read_text()); o = []
        for ln in (False, True):
            a = pynauty.autgrp(G(d, ln)); o.append((round(a[1] * 10 ** a[2]), len(a[0])))
        print(Path(p).parent.name, Path(p).stem, 'groups', o[0], 'with lanes', o[1], flush=True)
