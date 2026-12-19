"""Lemma check: the 43 full foursomes of an exact draw are never 43 blocks of an S(2,4,25).

If they were, the other 42 couples would be the edges of the 7 missing blocks.
Each player is in 8 blocks of the Steiner system and in 7 full foursomes (22
players) or 6 (the 3 players with a three-opponent night in the diamond, star or
paw).  So the 7 missing blocks cover 22 players once and 3 players twice.  Two
blocks share at most one player, so the three doubled players are three edges
of a simple graph on the 7 blocks: five shapes.  For each shape we ask whether
the union of the 7 K4s splits into pairs, trios (triangle or path), one diamond
and a star or paw (one diamond, one star with two paths or one paw with
three paths, nine pairs, nine trios) so that every player has exactly one
one-opponent role and one two-opponent role.  No week structure is used.

uv run --with ortools python steiner_leave.py
"""
import itertools
from ortools.sat.python import cp_model
E = lambda a, b: (min(a, b), max(a, b))
shapes = {"triangle": [(0, 1), (1, 2), (0, 2)], "path": [(0, 1), (1, 2), (2, 3)], "star": [(0, 1), (0, 2), (0, 3)],
          "path+edge": [(0, 1), (1, 2), (3, 4)], "matching": [(0, 1), (2, 3), (4, 5)]}
for name, sh in shapes.items():
    blocks = [[] for _ in range(7)]; n = 0
    for a, b in sh:
        blocks[a].append(n); blocks[b].append(n); n += 1
    for b in blocks:
        while len(b) < 4: b.append(n); n += 1
    assert n == 25
    H = set()
    for b in blocks:
        for a, c in itertools.combinations(b, 2):
            assert E(a, c) not in H; H.add(E(a, c))
    adj = {p: {q for q in range(25) if E(p, q) in H} for p in range(25)}
    M = cp_model.CpModel(); cover = {e: [] for e in H}; deg = {(p, d): [] for p in range(25) for d in (1, 2)}
    cnt = {}
    def add(kind, edges):
        if not all(E(*e) in H for e in edges): return
        v = M.NewBoolVar(""); d = {}
        for a, b in edges:
            cover[E(a, b)].append(v); d[a] = d.get(a, 0) + 1; d[b] = d.get(b, 0) + 1
        for p, k in d.items():
            if k < 3: deg[p, k].append(v)
        cnt.setdefault(kind, []).append(v)
    for a, b in H: add("pair", [(a, b)])
    for t in itertools.combinations(range(25), 3):
        add("triangle", list(itertools.combinations(t, 2)))
        for c in t: add("path", [(c, q) for q in t if q != c])
    for g in itertools.combinations(range(25), 4):
        if sum(E(a, b) in H for a, b in itertools.combinations(g, 2)) < 3: continue
        for miss in itertools.combinations(g, 2):
            add("diamond", [e for e in itertools.combinations(g, 2) if e != miss])
        for c in g:
            add("star", [(c, q) for q in g if q != c])
            for pend in g:
                if pend != c:
                    add("paw", [(c, pend)] + list(itertools.combinations([q for q in g if q != pend], 2)))
    for e, vs in cover.items(): M.AddExactlyOne(vs)
    for k, vs in deg.items(): M.AddExactlyOne(vs)
    g = lambda k: sum(cnt.get(k, []))
    M.Add(g("diamond") == 1); M.Add(g("star") + g("paw") == 1); M.Add(g("pair") == 9)
    M.Add(g("path") == 2 * g("star") + 3 * g("paw")); M.Add(g("triangle") + g("path") == 9)
    S = cp_model.CpSolver(); st = S.Solve(M)
    print(f"{name:10s} {S.StatusName(st)}", {k: len(v) for k, v in cnt.items()})
