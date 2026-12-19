"""Can the 43 full foursomes of an exact asymmetric 25 draw be blocks of an S(2,4,25)?

If so, the other 42 scored edges R are the edges of the 7 remaining blocks:
7 edge-disjoint K4s, any two sharing at most one point. A point v in m(v) of
those blocks lies in 8 - m(v) of the 43 foursomes, so it needs m(v) - 1
three-opponent nights from the pieces of R, plus its one 1-night and one
2-night. sum(m) = 28 over 25 points, so the multiplicities are
22 x 1 + 3 x 2, or 23 x 1 + 1 x 3 + 1 x 2.

This enumerates every way the 7 blocks can overlap (up to relabelling) and asks
CP-SAT whether R splits into 9 pairs, the trios (6 K3 + 3 P3 with a paw, or
7 K3 + 2 P3 with a star), one diamond and the paw or star, with exactly those
night counts. Weeks are ignored, so "infeasible" proves the subset claim, while
"feasible" would not by itself give a draw.

Run: uv run --with ortools python steiner_subset.py
"""
from itertools import combinations, permutations
from ortools.sat.python import cp_model


def overlap_patterns():
    """Each pattern: list of (point multiplicity, blocks containing it) for the multi-points."""
    blocks = range(7)
    seen, out = set(), []
    pairs = list(combinations(blocks, 2))
    cands = [[(2, p), (2, q), (2, r)] for p, q, r in combinations(pairs, 3)]
    for t in combinations(blocks, 3):
        for p in pairs:
            if len(set(p) & set(t)) <= 1:
                cands.append([(3, t), (2, p)])
    for c in cands:
        # canonical form under block relabelling
        key = min(tuple(sorted((m, tuple(sorted(perm[b] for b in bs))) for m, bs in c))
                  for perm in permutations(blocks))
        if key not in seen:
            seen.add(key)
            out.append(c)
    return out


def build(pattern):
    members = [[] for _ in range(7)]
    mult = {}
    v = 0
    for m, bs in pattern:
        for b in bs:
            members[b].append(v)
        mult[v] = m
        v += 1
    for b in range(7):
        while len(members[b]) < 4:
            members[b].append(v)
            mult[v] = 1
            v += 1
    assert v == 25
    edges = set()
    for B in members:
        for e in combinations(sorted(B), 2):
            assert e not in edges
            edges.add(e)
    return members, mult, edges


def adj(edges):
    a = {}
    for x, y in edges:
        a.setdefault(x, set()).add(y)
        a.setdefault(y, set()).add(x)
    return a


def pieces(edges):
    """All subgraphs of R of each allowed type, as (type, edge tuple)."""
    A = adj(edges)
    E = lambda x, y: (min(x, y), max(x, y))
    out = []
    for e in edges:
        out.append(("K2", (e,)))
    V = sorted(A)
    for a, b, c in combinations(V, 3):
        es = [E(*p) for p in combinations((a, b, c), 2) if E(*p) in edges]
        if len(es) == 3:
            out.append(("K3", tuple(es)))
        # a trio may score just two of its three couples, even if the third is in R
        for sub in combinations(es, 2):
            out.append(("P3", sub))
    for q in combinations(V, 4):
        es = [E(*p) for p in combinations(q, 2) if E(*p) in edges]
        deg = {x: sum(x in e for e in es) for x in q}
        if min(deg.values()) == 0:
            continue
        ds = tuple(sorted(deg.values()))
        # the needed four-vertex graphs, as subgraphs on those 4 points
        for sub in combinations(es, 5):
            if tuple(sorted(sum(x in e for e in sub) for x in q)) == (2, 2, 3, 3):
                out.append(("diamond", sub))
        for sub in combinations(es, 4):
            d = tuple(sorted(sum(x in e for e in sub) for x in q))
            if d == (1, 2, 2, 3):
                out.append(("paw", sub))
        for sub in combinations(es, 3):
            d = tuple(sorted(sum(x in e for e in sub) for x in q))
            if d == (1, 1, 1, 3):
                out.append(("star", sub))
    return out


def solve(pattern, last):
    members, mult, edges = build(pattern)
    P = [p for p in pieces(edges) if p[0] in ("K2", "K3", "P3", "diamond", last)]
    need = {"K2": 9, "diamond": 1, last: 1, "K3": 6 if last == "paw" else 7, "P3": 3 if last == "paw" else 2}
    m = cp_model.CpModel()
    x = [m.NewBoolVar("") for _ in P]
    for e in edges:
        m.AddExactlyOne(x[i] for i, p in enumerate(P) if e in p[1])
    for t, k in need.items():
        m.Add(sum(x[i] for i, p in enumerate(P) if p[0] == t) == k)
    for v in range(25):
        for d, want in ((1, 1), (2, 1), (3, mult[v] - 1)):
            m.Add(sum(x[i] for i, p in enumerate(P) if sum(v in e for e in p[1]) == d) == want)
    s = cp_model.CpSolver()
    s.parameters.num_workers = 8
    st = s.Solve(m)
    return s.StatusName(st)


if __name__ == "__main__":
    pats = overlap_patterns()
    print(len(pats), "overlap patterns")
    any_feasible = False
    for pat in pats:
        for last in ("paw", "star"):
            r = solve(pat, last)
            any_feasible |= r in ("FEASIBLE", "OPTIMAL")
            print(pat, last, r)
    print("some pattern feasible (weeks ignored):", any_feasible)
