"""Checks every solution of inv, sorts them into different foursome sets, and tries to split each into weeks with NO symmetry assumed.
usage: weeks.py bowlers fixed weeks sol_files...   (pynauty)"""
import sys, collections, itertools
from pynauty import Graph, certificate, autgrp
V, F, R = map(int, sys.argv[1:4]); n = (V - F) // 2; FULL = (1 << V) - 1; sw = lambda p: p ^ 1 if p < 2 * n else p
def graph(B): return Graph(V + len(B), adjacency_dict={V + i: list(b) for i, b in enumerate(B)}, vertex_coloring=[set(range(V)), set(range(V, V + len(B)))])
def quotient(B):
    P = collections.Counter(tuple(sorted({p // 2 if p < 2 * n else n + p - 2 * n for p in b})) for b in B); L = sorted(P.elements())
    m = n + F; return certificate(Graph(m + len(L), adjacency_dict={m + i: list(b) for i, b in enumerate(L)}, vertex_coloring=[set(range(m)), set(range(m, m + len(L)))]))
def weeks(B, D, count=True):
    """all possible weeks (disjoint foursomes, the rest whole doubles, at least one), then the most that fit together"""
    bm = [sum(1 << p for p in b) for b in B]; dm = [sum(1 << p for p in d) for d in D]; mate = {}
    for a, b in D: mate[a] = b; mate[b] = a
    kmax = len(D) - (R - 1); by = [[i for i, m in enumerate(bm) if m >> p & 1] for p in range(V)]; W = []
    def rec(free, ch, dd):
        if not free: W.append((tuple(ch), dd)); return
        p = (free & -free).bit_length() - 1
        for i in by[p]:
            if bm[i] & free == bm[i]: ch.append(i); rec(free ^ bm[i], ch, dd); ch.pop()
        if len(dd) < kmax and free >> mate[p] & 1: rec(free ^ (1 << p) ^ (1 << mate[p]), ch, dd + (D.index(tuple(sorted((p, mate[p])))),))
    rec(FULL, [], ()); W = [w for w in W if w[1]]
    M = [sum(1 << i for i in c) | sum(1 << (len(B) + i) for i in d) for c, d in W]; best = 0; ALL = (1 << (len(B) + len(D))) - 1; sols = []
    cov = 0
    for m in M: cov |= m
    def full(u, L, ch):
        if sols: return
        if u == ALL: sols.append(ch); return
        c = collections.Counter()
        o = min((sum(m >> i & 1 for m in L), i) for i in range(len(B) + len(D)) if not u >> i & 1)
        if not o[0]: return
        for m in L:
            if m >> o[1] & 1: full(u | m, [x for x in L if not x & m], ch + [m])
    def most(k, L):
        nonlocal best
        best = max(best, k)
        while L and k + len(L) > best: m = L.pop(); most(k + 1, [x for x in L if not x & m])
    if cov == ALL: full(0, M, [])
    if count: most(0, M[:])
    return len(W), best, cov == ALL, [[W[M.index(m)] for m in s] for s in sols]
if __name__ == '__main__':
    seen = {}; tot = 0; Qs = set(); hist = collections.Counter(); cand = 0; cv = 0; aut = collections.Counter()
    for f in sys.argv[4:]:
        for l in open(f):
            x = list(map(int, l.split())); B = set()
            for i in range(0, len(x), 4): b = tuple(sorted(x[i:i + 4])); B |= {b, tuple(sorted(map(sw, b)))}
            B = sorted(B); C = collections.Counter(p for b in B for p in itertools.combinations(b, 2)); D = [p for p in itertools.combinations(range(V), 2) if p not in C]
            assert set(C.values()) == {1} and len(D) == V // 2 and len({p for d in D for p in d}) == V and len(B) == (V * (V - 2) // 12); tot += 1
            c = certificate(graph(B))
            Qs.add(quotient(B))
            if c in seen: continue
            a = autgrp(graph(B)); g = round(a[1] * 10 ** a[2]); aut[g] += 1; w, best, cover, sol = weeks(B, D); seen[c] = g; hist[best] += 1; cand += w; cv += cover
            if sol: print('RESOLVABLE', sol[0], B, D)
    print(f'{V} bowlers, {F} fixed: {tot} solutions, {len(seen)} different foursome sets, {len(Qs)} different quotients; symmetry group orders {dict(sorted(aut.items()))}; '
          f'possible weeks {cand}, sets with every group in one {cv}, most weeks that fit together {dict(sorted(hist.items()))}')
