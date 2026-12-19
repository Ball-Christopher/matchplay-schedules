"""How many weekly low-night patterns can an exact asymmetric-25 draw have?

Pattern: the 9 x 9 table N[s][t] = number of bowlers whose one-opponent night
is in week s and two-opponent night in week t, together with each week's type
(trio a triangle K3 or a path P3; which week holds the diamond; which holds the
star or paw). Necessary conditions used:
- N[s][s] = 0 (one night a week);
- row s sums to the one-opponent seats of week s: pair 2, path ends 2, star
  leaves 3, paw pendant 1; column t sums to the two-opponent seats of week t:
  triangle 3, path centre 1, diamond low corners 2, paw's two degree-2 seats 2;
- caps from "each couple is scored once": two bowlers who are both in the pair
  of week s and both in the triangle (or the paw's adjacent degree-2 seats) of
  week t would be scored twice, so each such piece-pair shares at most one
  bowler; other piece-pairs share at most min of their sizes.
Weeks are labelled; the count up to relabelling weeks is about labelled / 9!
(exact up to the few patterns with symmetry).
"""
from functools import lru_cache
from itertools import permutations, product
from math import factorial

def pieces1(wk):    # one-opponent pieces in a week: (size, scored clique?)
    out = [(2, True)]                         # the pair
    if wk["trio"] == "P3": out.append((2, False))   # path ends
    if wk.get("star"): out.append((3, False))
    if wk.get("paw"): out.append((1, True))
    return out

def pieces2(wk):    # two-opponent pieces
    out = []
    if wk["trio"] == "K3": out.append((3, True))
    else: out.append((1, True))               # path centre
    if wk.get("diamond"): out.append((2, False))
    if wk.get("paw"): out.append((2, True))   # the paw's two degree-2 seats are adjacent
    return out

def cap(ws, wt):
    c = 0
    for a, sa in pieces1(ws):
        for b, sb in pieces2(wt):
            c += 1 if (sa and sb) else min(a, b)
    return c

def count(weeks):
    rows = [sum(a for a, _ in pieces1(w)) for w in weeks]
    cols = tuple(sum(b for b, _ in pieces2(w)) for w in weeks)
    assert sum(rows) == sum(cols) == 25, (rows, cols)
    caps = [[0 if s == t else cap(weeks[s], weeks[t]) for t in range(9)] for s in range(9)]

    @lru_cache(maxsize=None)
    def rec(s, left):
        if s == 9:
            return 1 if not any(left) else 0
        total = 0
        # distribute rows[s] over columns t with N <= min(cap, left[t])
        def dist(t, rem, cur):
            nonlocal total
            if t == 9:
                if rem == 0:
                    total += rec(s + 1, tuple(cur))
                return
            for v in range(min(rem, caps[s][t], cur[t]) + 1):
                cur[t] -= v
                dist(t + 1, rem - v, cur)
                cur[t] += v
        dist(0, rows[s], list(left))
        return total
    return rec(0, cols)

def week_types(case):
    """All labelled type vectors: 9 weeks, P3 count, diamond week, star/paw week."""
    np3 = 2 if case == "star" else 3
    from itertools import combinations
    for p3 in combinations(range(9), np3):
        for d in range(9):
            for x in range(9):
                weeks = []
                for t in range(9):
                    w = {"trio": "P3" if t in p3 else "K3"}
                    if t == d: w["diamond"] = True
                    if t == x: w[case] = True
                    weeks.append(w)
                yield weeks

if __name__ == "__main__":
    for case in ("star", "paw"):
        # count one representative per type multiset, times the number of labellings
        seen = {}
        for weeks in week_types(case):
            key = tuple(sorted(tuple(sorted(w.items())) for w in weeks))
            seen.setdefault(key, [weeks, 0])[1] += 1
        labelled = 0
        for key, (weeks, mult) in seen.items():
            n = count(weeks)
            # count() is per labelled type vector; all labellings of a multiset give the same n
            labelled += n * mult
            print(case, "type multiset with", mult, "labellings:", n, "tables", flush=True)
        print(f"{case}: labelled patterns {labelled:.3e}, up to relabelling weeks about {labelled / factorial(9):.3e}")
