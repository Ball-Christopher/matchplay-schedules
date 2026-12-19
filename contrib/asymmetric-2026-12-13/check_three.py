"""Cross-check the three-fixed inputs directly from the roles of A, B and C.

This bypasses fixed_counts.py, the fixed-seat test and the assignment
search in stationary.py. The comparison uses the same explicit relabelling
key as reduce_groups.py, including all the remaining group counts.
"""

import argparse
from collections import Counter
from itertools import combinations, product
from pathlib import Path

from reduce_groups import key

A, B, C = FIXED = (1, 2, 4)
AXES = tuple(1 << i for i in range(11))


def assignments(paw, u, bottom, bc_diamond, paths, pairs):
    """bottom is a mask of fixed players on the missing edge, or zero."""
    moving_diamond = not bottom and not bc_diamond
    trios = [r for r in FIXED if not bottom & r]
    npaths = (2 + paw - paths.bit_count()) // 2
    counts = (
        18,
        (25 - bool(bottom) - u) // 2,
        (8 - pairs) // 2,
        npaths,
        (9 - len(trios)) // 2 - npaths,
    )

    # Name axes by their internal match. First place the groups scoring
    # such a match, then fill the omitted matches from all eleven axes.
    axes = iter(AXES)
    groups = [(2, A | C, 0)]
    low = [0, 0, 0]
    seen = [0, 0, 0]
    slots = []

    def group(fixed, opponents, degree, internal):
        size = fixed.bit_count() + 2
        if not internal:
            slots.append((size, fixed, opponents, degree))
            return
        x = next(axes)
        groups.append((size, fixed, x))
        for i, r in enumerate(FIXED):
            if r & opponents:
                seen[i] |= x
        if degree < 3:
            low[degree] |= x

    group(A | B, A, 1 + paw, paw)
    group(B | C, B | C, 2 if bc_diamond else 3, not bc_diamond)
    if bottom:
        group(bottom, bottom, 3, True)
    for r in trios:
        path = paths & r
        group(r, r, 1 if path else 2, not path)
    for _ in range(pairs):
        group(0, 0, 1, True)
    for _ in range(u - moving_diamond):
        groups.append((4, 0, next(axes) | next(axes)))
    top = next(axes) if moving_diamond else 0
    if moving_diamond:
        slots.append((4, 0, 0, 2))
    assert not list(axes)

    for choices in product(AXES, repeat=len(slots)):
        met, used, rows = seen.copy(), low.copy(), groups.copy()
        for x, (size, fixed, opponents, degree) in zip(choices, slots, strict=True):
            if used[degree] & x or (not fixed and x == top):
                break
            if any(r & opponents and mask & x for r, mask in zip(FIXED, met)):
                break
            used[degree] |= x
            for i, r in enumerate(FIXED):
                if r & opponents:
                    met[i] |= x
            rows.append((size, fixed, x if fixed else x | top))
        else:
            yield key(3, counts, used[1], used[2], met, rows)


def generate():
    for paw in (0, 1):
        for u in (0, 2, 4):
            for x, y in combinations(FIXED, 2):
                # Only the third player has an invariant trio.
                paths = (7 ^ x ^ y) if paw else 0
                yield from assignments(paw, u, x | y, False, paths, 8 - 2 * u)
        for u in (1, 3, 5):
            for k in (0, 1):
                pairs = 8 - 2 * u + 2 * k
                if pairs < 0:
                    continue
                for trios in combinations(FIXED, paw + 2 * k):
                    for bc in (False, True):
                        yield from assignments(paw, u, 0, bc, sum(trios), pairs)


def read(path):
    with path.open() as source:
        for line in source:
            row = tuple(map(int, line.split()))
            groups = list(zip(*[iter(row[13:])] * 3, strict=True))
            assert row[0] == 3 and row[12] == len(groups)
            yield key(3, row[2:7], row[7], row[8], row[9:12], groups)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("reduced", type=Path)
    args = parser.parse_args()
    expected = Counter(generate())
    assert expected == Counter(read(args.raw))
    assert Counter(expected.keys()) == Counter(read(args.reduced))
    print(f"Matched {expected.total():,} inputs and {len(expected):,} representatives.")
