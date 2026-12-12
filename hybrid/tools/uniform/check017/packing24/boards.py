"""Two-week boards and build helpers for the 24-player packing checks."""

import subprocess
from itertools import permutations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
SIX = range(6)


def fixed_board(cycles):
    # The complement of the two-week board is a disjoint union of even cycles.
    # For each row permutation, the hole pairs constrain the column choices.
    holes = set()
    offset = 0
    for k in cycles:
        for j in range(k):
            holes.update([(offset + j, offset + j), (offset + j, offset + (j + 1) % k)])
        offset += k
    cells = [p for p in product(SIX, repeat=2) if p not in holes]
    columns = [{j for x, j in holes if x == i} for i in SIX]
    aut = []
    for a in permutations(SIX):
        options = [
            set.intersection(*(columns[a[i]] for i in SIX if j in columns[i]))
            for j in SIX
        ]
        for b in product(*options):
            if len(set(b)) == 6:
                aut.append(tuple(cells.index((a[i], b[j])) for i, j in cells))
    return cells, aut


def build(tmp, name):
    exe = Path(tmp) / name
    subprocess.run(
        ["c++", "-std=c++20", "-O3", HERE / (name + ".cpp"), "-o", exe], check=True
    )
    return exe
