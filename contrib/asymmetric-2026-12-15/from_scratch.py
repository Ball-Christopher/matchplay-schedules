"""Build full foursomes from long orbits without fixing a trial or any weeks."""

import sys
from itertools import combinations, product
from math import gcd


def build(rows, order, n):
    assert sum(rows) == 25 and all(order % k == 0 for k in rows)
    players = range(25)
    intervals = []
    for k in rows:
        intervals.extend([(len(intervals), k)] * k)

    def rotate(x, h):
        a, b = intervals[x]
        return a + (x - a + h) % b

    def block(g, h):
        return sum(1 << rotate(x, h) for x in g)

    edges = {}
    for e in combinations(players, 2):
        if e in edges:
            continue
        orbit = {tuple(sorted(rotate(x, h) for x in e)) for h in range(order)}
        tag = 1 << len(edges) if len(orbit) == order else 0
        for p in orbit:
            edges[p] = tag
    masks = {}
    for g in combinations(players, 4):
        if any(order > 7 * intervals[x][1] for x in g):
            continue
        tags = {edges[e] for e in combinations(g, 2)}
        if len(tags) != 6 or not min(tags):
            continue
        a = min(block(g, h) for h in range(order))
        masks[a] = g, sum(tags)
    print("orbits", len(masks), file=sys.stderr)
    # Renaming within a row by translation, swapping equal rows and
    # multiplying all coordinates by a unit preserve the construction.
    generators = []
    for a, k in sorted(set(intervals)):
        if k > 1:
            generators.append([rotate(x, 1) if a <= x < a + k else x for x in players])
        if a + k < 25 and intervals[a + k][1] == k:
            generators.append(
                [
                    x + k if a <= x < a + k else x - k if a + k <= x < a + k + k else x
                    for x in players
                ]
            )

    for u in range(2, order):
        if gcd(u, order) == 1:
            generators.append(
                [a + ((x - a) * u) % k for x, (a, k) in enumerate(intervals)]
            )
    maps = [
        {
            m: min(block([p[x] for x in g], h) for h in range(order))
            for m, (g, _) in masks.items()
        }
        for p in generators
    ]
    seen = set()
    raw = 0
    kept = 0
    layouts = []

    def rec(group, options):
        nonlocal raw, kept
        if len(group) < n:
            for j, m in enumerate(options):
                rec(
                    group + (m,),
                    [k for k in options[j + 1 :] if not masks[m][1] & masks[k][1]],
                )
            return
        raw += 1
        if group in seen:
            return
        stack = [group]
        seen.add(group)
        while stack:
            a = stack.pop()
            for p in maps:
                nxt = tuple(sorted(p[v] for v in a))
                if nxt not in seen:
                    stack.append(nxt)
                    seen.add(nxt)
        full = [block(masks[m][0], h) for m in group for h in range(order)]
        if any(sum((g >> x) & 1 for g in full) > 7 for x in players):
            return
        kept += 1
        # Align the three orbits. A shift of the whole calendar
        # fixes the representative of the first one in week one.
        for shifts in product(range(order), repeat=n - 1):
            weeks = [
                [
                    full[j * order + (h + offset) % order]
                    for j, offset in enumerate((0, *shifts))
                ]
                for h in range(order)
            ]
            if all(sum(w).bit_count() == 4 * n for w in weeks):
                layouts.append(weeks)

    rec((), sorted(masks))
    assert raw == len(seen)
    print("raw", raw, "kept", kept, "layouts", len(layouts), file=sys.stderr)
    return layouts


if __name__ == "__main__":
    for weeks in build([9, 9, 3, 3, 1], 9, 3):
        print(*(m for w in weeks for m in w))
