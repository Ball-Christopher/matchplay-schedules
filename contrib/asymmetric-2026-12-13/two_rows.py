"""Two orbits of length 13 or 19, one pair per column, no stars.

Run with Python 3.10+. Pipe the resulting full block lists to weeks.cpp.
"""

import sys
from collections import defaultdict
from itertools import combinations


def mask(values):
    return sum(1 << x for x in set(values))


def three_one(n, count):
    """Triples on row 0 and a singleton on row 1, ordered by shortest gap."""

    def visit(inside, across, blocks):
        if len(blocks) == count:
            yield inside, across, blocks
            return
        for a in range(1, n // 2 + 1):
            if blocks and a <= blocks[-1][1]:
                continue
            for b in range(1, n):
                diffs = [min(x % n, -x % n) for x in (a, b, a - b)]
                if min(diffs) != a or len(set(diffs)) != 3:
                    continue
                d = mask(diffs)
                if d & inside:
                    continue
                for s in range(1, n):
                    m = mask((s - x) % n for x in (0, a, b))
                    if m & across:
                        continue
                    yield from visit(
                        inside | d, across | m, blocks + [(0, a, b, n + s)]
                    )

    # A row-pair of equal columns is reserved for its doubles match.
    yield from visit(0, 1, [])


def rectangles(n, gaps):
    """Three 2+2 blocks. Orient each inner pair along its shorter gap."""

    def visit(j, inside, across, blocks):
        if j == len(gaps):
            yield inside, across, blocks
            return
        a = gaps[j]
        for b in range(1, n // 2 + 1):
            if inside >> b & 1 or a == b:
                continue
            for s in range(1, n):
                m = mask((s + x - y) % n for x in (0, b) for y in (0, a))
                if m & across:
                    continue
                block = (0, a, n + s, n + (s + b) % n)
                yield from visit(j + 1, inside | 1 << b, across | m, blocks + [block])

    yield from visit(0, 0, 1, [])


def starters(n):
    gaps = (1 << (n // 2 + 1)) - 2
    cross = (1 << n) - 2

    def opposite(rows):
        table = defaultdict(list)
        for d, m, blocks in rows:
            reverse = mask((-i) % n for i in range(1, n) if m >> i & 1)
            table[d, reverse].append(
                [tuple((x + n) % (2 * n) for x in g) for g in blocks]
            )
        return table

    half = list(three_one(n, (n - 1) // 6))
    other = opposite(half)
    for d, m, blocks in half:
        assert d == gaps
        for tail in other[d, (m - 1) ^ cross]:
            yield blocks + tail
    if n != 19:
        return

    other = opposite(three_one(n, 2))
    for tail in combinations(range(1, n), 3):
        g = (0, *tail)
        if any(tuple(sorted((x - t) % n for x in g)) < g for t in tail):
            continue
        d = mask(min(b - a, n + a - b) for a, b in combinations(g, 2))
        if d.bit_count() != 6:
            continue
        left = [a for a in range(1, n // 2 + 1) if not d >> a & 1]
        for r, m, blocks in rectangles(n, left):
            for rest in other.get((gaps ^ r, (m - 1) ^ cross), ()):
                yield [g] + blocks + rest


def canonical(n, blocks):
    # The first row is distinguished when it has a pure quartet.
    def normal(g, u, flip):
        points = [((x // n) ^ flip, (x * u) % n) for x in g]
        return min(
            tuple(sorted(r * n + (j - t) % n for r, j in points)) for _, t in points
        )

    return min(
        tuple(sorted(normal(g, u, flip) for g in blocks))
        for u in range(1, n)
        for flip in range(1 + int(max(blocks[0]) >= n))
    )


def main(n):
    seen = set()
    count = 0
    for blocks in starters(n):
        count += 1
        key = canonical(n, blocks)
        if key in seen:
            continue
        seen.add(key)
        groups = [
            tuple(x // n * n + (x + t) % n for x in group)
            for group in key
            for t in range(n)
        ]
        groups.extend((i, n + i) for i in range(n))
        print(2 * n, *(mask(g) for g in groups))
    print(2 * n, "raw", count, "normalized", len(seen), file=sys.stderr)


if __name__ == "__main__":
    for size in (13, 19):
        main(size)
