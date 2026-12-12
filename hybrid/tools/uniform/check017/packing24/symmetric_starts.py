"""Enumerate triples of fours weeks admitting an automorphism of prime order."""

import subprocess
from itertools import combinations, product
from tempfile import TemporaryDirectory

from boards import SIX, build, fixed_board
from symmetry import actions, swap_masks


def invariant_weeks(cells, sigma):
    """All partitions into compatible quartet orbits for the chosen two weeks."""
    groups = {
        sum(1 << i for i in g)
        for g in combinations(range(24), 4)
        if all(len({cells[i][k] for i in g}) == 4 for k in (0, 1))
    }
    options = [[] for _ in cells]
    while groups:
        group = groups.pop()
        orbit = [group]
        cover = group
        while True:
            group = sum(1 << sigma[i] for i in range(24) if group >> i & 1)
            if group == orbit[0]:
                break
            groups.remove(group)
            orbit.append(group)
            cover |= group
        if cover.bit_count() == 4 * len(orbit):
            options[(cover & -cover).bit_length() - 1].append((cover, orbit))

    def partition(left, week):
        if not left:
            yield week
            return
        for cover, orbit in options[(left & -left).bit_length() - 1]:
            if left & cover == cover:
                yield from partition(left ^ cover, week + orbit)

    yield from partition((1 << 24) - 1, [])


def boards():
    for cycles in ((6,), (4, 2), (3, 3), (2, 2, 2)):
        cells, aut = fixed_board(cycles)
        for order in (2, 3):
            for sigma in actions(aut, order):
                yield cells, sigma
    for mask in swap_masks():
        cells = [(i, j) for i, j in product(SIX, repeat=2) if mask >> (6 * i + j) & 1]
        yield cells, [cells.index((j, i)) for i, j in cells]


def starts():
    for cells, sigma in boards():
        pair = [
            sum(1 << t for t, cell in enumerate(cells) if cell[side] == i)
            for side in (0, 1)
            for i in SIX
        ]
        prefix = " ".join(map(str, pair)) + " "
        for third in invariant_weeks(cells, sigma):
            yield prefix + " ".join(map(str, third))


def generate(tmp):
    canonical = build(tmp, "canonical")
    triples = build(tmp, "triples")
    with subprocess.Popen([canonical], stdin=subprocess.PIPE, text=True) as proc:
        subprocess.run([triples], stdout=proc.stdin, check=True)
        for row in starts():
            print(row, file=proc.stdin)
    if proc.returncode:
        raise RuntimeError("failed to reduce triples")


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        generate(tmp)
