"""Complete scored lists for the short list from week_capacity.cpp.

The first 43 groups are full. The remaining ordered groups are diamond,
star or paw, triangles, paths and pairs. The two diamond high seats and
the path centre come last. Bit zero is the lowest-numbered player.
"""

import sys
from collections import Counter
from itertools import combinations

ALL = (1 << 25) - 1


def bits(m):
    while m:
        x = m & -m
        yield x.bit_length() - 1
        m -= x


def expand(line):
    f, *masks = map(int, line.split())
    assert f in (1, 4) and len(masks) == 23

    def rot(g, k):
        return sum(
            1 << (x // 3 * 3 + (x + k) % 3 if x < 25 - f else x) for x in bits(g)
        )

    groups = [rot(g, k) for g in masks[:10] for k in range(3)] + masks[10:]
    return residual(groups)


def residual(groups):
    assert len(groups) == 43
    high = [7] * 25
    left = [ALL ^ 1 << x for x in range(25)]
    for g in groups:
        assert 0 < g <= ALL and g.bit_count() == 4
        for x in bits(g):
            high[x] -= 1
            other = g ^ 1 << x
            assert left[x] & other == other
            left[x] ^= other
    assert min(high) >= 0 and sum(high) == 3
    h = [i for i, n in enumerate(high) for _ in range(n)]
    return groups, left, h


def toggle(left, edges):
    for x, y in edges:
        left[x] ^= 1 << y
        left[y] ^= 1 << x


def low(left, one, two, n):
    """Both low roles occur exactly once. After the paths only pairs remain."""
    # Choose triangles first, then remaining degree-two players are path centres.
    triangles = [
        (x, y, z)
        for x in bits(two)
        for y in bits(left[x] & two & -(2 << x))
        for z in bits(left[x] & left[y] & two & -(2 << y))
    ]
    for ts in combinations(triangles, n):
        mask = 0
        for x, y, z in ts:
            mask |= 1 << x | 1 << y | 1 << z
        if mask.bit_count() != 3 * n:
            continue
        edges = [e for t in ts for e in combinations(t, 2)]
        toggle(left, edges)

        def paths(a, b):
            if b:
                c = (b & -b).bit_length() - 1
                for x, y in combinations(bits(a & left[c]), 2):
                    es = [(x, c), (y, c)]
                    toggle(left, es)
                    for tail in paths(a ^ (1 << x | 1 << y), b ^ 1 << c):
                        yield [(x, y, c)] + tail
                    toggle(left, es)
            else:
                assert a.bit_count() == 18
                assert all(m.bit_count() == ((a >> x) & 1) for x, m in enumerate(left))
                yield [(x, y) for x in bits(a) for y in bits(left[x]) if x < y]

        for tail in paths(one, two ^ mask):
            yield list(ts) + tail
        toggle(left, edges)


def finish(left, high):
    """Try each diamond, then each possible star or paw using the last high seat."""
    for a, b in combinations(sorted(set(high)), 2):
        if not (left[a] >> b) & 1:
            continue
        h = sum(high) - a - b
        for x, y in combinations(bits(left[a] & left[b]), 2):
            diamond = [(a, b), (a, x), (a, y), (b, x), (b, y)]
            toggle(left, diamond)
            for t in combinations(bits(left[h]), 3):
                star = [(h, u) for u in t]
                toggle(left, star)
                for rows in low(
                    left, ALL ^ sum(1 << u for u in t), ALL ^ (1 << x | 1 << y), 7
                ):
                    yield 7, [(x, y, a, b), t + (h,)] + rows
                for leaf in t:
                    z, w = [u for u in t if u != leaf]
                    if not (left[z] >> w) & 1 or {z, w} & {x, y}:
                        continue
                    toggle(left, [(z, w)])
                    for rows in low(
                        left,
                        ALL ^ 1 << leaf,
                        ALL ^ (1 << x | 1 << y | 1 << z | 1 << w),
                        6,
                    ):
                        yield 6, [(x, y, a, b), (leaf, z, w, h)] + rows
                    toggle(left, [(z, w)])
                toggle(left, star)
            toggle(left, diamond)


def weeks(groups):
    """Use exactly one pair and one trio. The other seats force five quads."""
    by = [[] for _ in range(25)]
    for i, g in enumerate(groups):
        for x in bits(g):
            by[x].append((i, g, g.bit_count()))

    def rec(left, seen, kinds):
        if not left:
            if kinds == 12:
                yield seen
            return
        x = (left & -left).bit_length() - 1
        for i, g, k in by[x]:
            if g & ~left:
                continue
            if k < 4 and kinds >> k & 1:
                continue
            yield from rec(left ^ g, seen | 1 << i, kinds | (1 << k if k < 4 else 0))

    return list(rec(ALL, 0, 0))


def best(W, k):
    if k == 0:
        return []
    for i, w in enumerate(W):
        if len(W) - i < k:
            break
        r = best([v for v in W[i + 1 :] if not v & w], k - 1)
        if r is not None:
            return [w] + r


def main():
    stats = Counter()
    for row in sys.stdin:
        bound, line = row.split(maxsplit=1)
        bucket = 2 if int(bound) == 2 else 3
        assert int(bound) >= 2
        g, l, h = expand(line)
        stats[bucket, "packings"] += 1
        solved = False
        for _, tail in finish(l, h):
            solved = True
            stats[bucket, "lists"] += 1
            groups = g + [sum(1 << u for u in t) for t in tail]
            assert len(groups) == 63
            W = weeks(groups)
            assert best(W, bucket + 1) is None
            if not stats[bucket, "attained"] and best(W, bucket) is not None:
                stats[bucket, "attained"] = 1
        stats[bucket, "with lists"] += solved
    for b in (2, 3):
        print(b, {k: v for (n, k), v in stats.items() if n == b})


if __name__ == "__main__":
    main()
