"""Relabel the U=0, L=8 five-fixed cases to share prefixes in unordered.cpp.

Read reduced cases on stdin. Write one file per quota vector in the
given directory, retaining every input, including its invariant groups.
"""

import argparse
import sys
from collections import defaultdict
from itertools import pairwise, permutations
from pathlib import Path


def image(mask, order):
    return sum(1 << i for i, j in enumerate(order) if mask >> j & 1)


def relabel(row):
    f, kind, mixed, pure, pairs, paths, triangles, low1, low2, *rest = row
    assert f == 5 and pure == 8
    seen = rest[:f]
    groups = list(zip(*[iter(rest[f + 1 :])] * 3, strict=True))
    assert len(groups) == rest[f]
    assert all(axes.bit_count() <= 1 for _, _, axes in groups)
    n = (25 - f) // 2
    need = [
        7
        - f
        + sum(mask >> i & 1 for mask in [low1, low2, *seen])
        - sum(axes >> i & 1 for _, _, axes in groups)
        for i in range(n)
    ]

    # Put the six-axis partitions before the nine-axis ones. Within
    # each quota, put axes already met by earlier players first.
    best = None
    ranks = sorted(range(f), key=lambda j: -seen[j].bit_count())
    for order in permutations(ranks):
        if any(seen[x].bit_count() < seen[y].bit_count() for x, y in pairwise(order)):
            continue
        masks = [seen[j] for j in order] + [low1, low2]
        axes = sorted(
            range(n),
            key=lambda i: (need[i], *(mask >> i & 1 for mask in masks)),
            reverse=True,
        )
        key = tuple(image(mask, axes) for mask in masks)
        if best is None or key < best[0]:
            best = key, axes, order

    key, axes, order = best
    assert sorted(axes) == list(range(n)) and sorted(order) == list(range(f))
    rows = sorted((size, image(y, order), image(z, axes)) for size, y, z in groups)
    result = (
        f,
        kind,
        mixed,
        pure,
        pairs,
        paths,
        triangles,
        key[f],
        key[f + 1],
        *key[:f],
        len(groups),
        *(x for group in rows for x in group),
    )
    return tuple(need[i] for i in axes), result


def batch(source, dest):
    batches = defaultdict(list)
    for line in source:
        row = tuple(map(int, line.split()))
        if row[3] == 8:
            quotas, result = relabel(row)
            batches[quotas].append(result)
    dest.mkdir(exist_ok=True, parents=True)
    for i, quotas in enumerate(sorted(batches)):
        rows = batches[quotas]
        path = dest / f"eight-{i}.in"
        print(path, quotas, len(rows), file=sys.stderr)
        with path.open("w") as out:
            for row in rows:
                print(*row, file=out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    batch(sys.stdin, parser.parse_args().directory)
