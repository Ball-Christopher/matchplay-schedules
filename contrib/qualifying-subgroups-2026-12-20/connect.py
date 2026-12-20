"""Connectedness measures for a qualifying draw (draft, 20 December 2026).

draw[block][pair] = bowlers in bowling order, ids 0..n-1.
- groups:      components of the meeting graph (1 = no separate subgroups)
- pair_groups: components of the pair graph (pairs linked when a bowler bowls both)
- covisit:     for every two pairs, how many bowlers bowl on both (min, max)
- far:         couples who neither met nor met a common bowler (distance > 2)
- diameter:    longest shortest path in the meeting graph
- lambda2:     algebraic connectivity of the meeting graph (second-smallest
               Laplacian eigenvalue); 0 when split, larger = harder to cut into
               subgroups
"""
from itertools import combinations
import numpy as np


def connect(draw):
    M, n = len(draw[0]), sum(len(p) for p in draw[0])
    A = np.zeros((n, n), int)
    visits = [set() for _ in range(n)]
    for blk in draw:
        for p, pr in enumerate(blk):
            for x in pr:
                visits[x].add(p)
            for a, b in combinations(pr, 2):
                A[a, b] += 1; A[b, a] += 1
    adj = (A > 0).astype(int)
    D = np.full((n, n), 99); np.fill_diagonal(D, 0)
    D[adj > 0] = 1
    for k in range(n):
        D = np.minimum(D, D[:, [k]] + D[[k], :])
    groups = len({tuple(row < 99) for row in D})
    far = int(((D > 2).sum()) // 2)
    L = np.diag(adj.sum(1)) - adj
    lam = np.sort(np.linalg.eigvalsh(L))[1]
    co = {e: 0 for e in combinations(range(M), 2)}
    for V in visits:
        for e in combinations(sorted(V), 2):
            co[e] += 1
    P = np.eye(M, dtype=int)
    for (p, q), c in co.items():
        if c: P[p, q] = P[q, p] = 1
    R = P.copy()
    for _ in range(M): R = ((R @ P) > 0).astype(int)
    pair_groups = len({tuple(r) for r in R})
    return dict(groups=groups, pair_groups=pair_groups, covisit=(min(co.values()), max(co.values())),
                far=far, diameter=int(D.max()) if D.max() < 99 else None, lambda2=round(float(lam), 3))
