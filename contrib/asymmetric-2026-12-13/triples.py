"""Reduce order-three invariant 26-player quartet sets to small exact covers.

The two fixed points are 24 and 25. Points 3*i+j advance j mod 3, and
triples i and i^1 are partners, paired at the same j. Pipe to quartets.cpp.
"""

import sys
from itertools import combinations, permutations, product


def shift(x, t):
    return x if x >= 24 else x // 3 * 3 + (x + t) % 3


def normal(group):
    return min(tuple(sorted(shift(x, t) for x in group)) for t in range(3))


def orbit(block):
    return [tuple(shift(x, t) for x in block) for t in range(3)]


def mask(group):
    return sum(1 << x for x in group)


def axis_maps():
    for order in permutations(range(4)):
        for flips in product(range(2), repeat=4):
            yield tuple(2 * order[i // 2] + (i % 2 ^ flips[i // 2]) for i in range(8))


def patterns(maps):
    # Roles 1 and 2 indicate a whole triple playing with 24 or 25.
    for roles in product(range(3), repeat=8):
        if (roles.count(1), roles.count(2)) not in ((2, 2), (2, 5)):
            continue
        if any(tuple(roles[i] for i in p) < roles for p in maps):
            continue
        if roles.count(2) == 2 and any(
            tuple(-roles[i] % 3 for i in p) < roles for p in maps
        ):
            continue
        yield roles


def reduce_first(roles, maps, choices):
    autos = [p for p in maps if tuple(roles[i] for i in p) == roles]
    seen = set()
    for blocks in choices:
        if blocks in seen:
            continue
        yield blocks
        for p, sign, offsets in product(autos, (1, -1), product(range(3), repeat=3)):
            z = (0, *offsets)

            def image(x, p=p, sign=sign, z=z):
                if x >= 24:
                    return x
                return 3 * p[x // 3] + (sign * x + z[x // 6]) % 3

            seen.add(tuple(sorted(normal(tuple(map(image, b))) for b in blocks)))


def main():
    pairs = [(x, x + 3) for x in range(24) if x // 3 % 2 == 0] + [(24, 25)]
    edges = sorted({normal(e) for e in combinations(range(26), 2) if e not in pairs})
    index = {e: i for i, e in enumerate(edges)}
    assert len(edges) == 104

    def columns(g):
        return [index.get(normal(e), -1) for e in combinations(g, 2)]

    def starters(points):
        for g in combinations(points, 4):
            if normal(g) != g:
                continue
            cols = columns(g)
            if -1 not in cols and len(set(cols)) == 6:
                yield g, cols

    # Only the moving quartets without either fixed point remain for C++.
    # Each uses six edge orbits, represented by six different columns.
    rows = list(starters(range(24)))
    print(len(rows))
    for g, cols in rows:
        print(*map(mask, orbit(g)), *cols)

    by_fixed = {24: [], 25: []}
    for g, cols in starters(range(26)):
        if g[-1] >= 24:
            by_fixed[g[-1]].append(g)

    def fill(roles, point):
        left = {i for i, r in enumerate(roles) if r != point - 23}
        by_axes = {}
        for g in by_fixed[point]:
            axes = frozenset(x // 3 for x in g[:3])
            assert len(axes) == 3
            by_axes.setdefault(axes, []).append(g)
        if len(left) == 3:
            for g in by_axes.get(frozenset(left), []):
                yield (g,)
        else:
            for a, groups in by_axes.items():
                if min(left) in a and a <= left:
                    for g, h in product(groups, by_axes.get(frozenset(left - a), [])):
                        yield tuple(sorted((g, h)))

    maps = list(axis_maps())
    cases = first = seeds = 0
    for roles in patterns(maps):
        cases += 1
        whole = [(*range(3 * i, 3 * i + 3), 23 + r) for i, r in enumerate(roles) if r]
        for a in reduce_first(roles, maps, fill(roles, 24)):
            first += 1
            for b in fill(roles, 25):
                fixed = whole + [g for h in a + b for g in orbit(h)]
                covered = {e for g in fixed for e in combinations(sorted(g), 2)}
                if len(covered) != 6 * len(fixed):
                    continue
                ban = sorted({c for g in fixed for c in columns(g)})
                assert len(fixed) == 16 and len(ban) == 32 and -1 not in ban
                print(*map(mask, fixed), *map(mask, pairs), *ban)
                seeds += 1
    print("patterns", cases, "first choices", first, "seeds", seeds, file=sys.stderr)
    assert (cases, first, seeds) == (8, 48, 13179)


if __name__ == "__main__":
    main()
