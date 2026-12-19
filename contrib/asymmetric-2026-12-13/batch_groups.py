"""Relabel starting cases to share prefixes in unordered.cpp.

Read reduced cases on stdin. The default batches the five-fixed L=8
cases. With --three, split all three-fixed cases into batches and
individual searches. Each case retains all its invariant groups.
"""

import argparse
import sys
from collections import defaultdict
from itertools import pairwise, permutations
from pathlib import Path


def image(mask, order):
    return sum(1 << i for i, j in enumerate(order) if mask >> j & 1)


def classify(row):
    f, kind, mixed, pure, pairs, paths, triangles, low1, low2, *rest = row
    assert (f == 5 and pure == 8) or f == 3
    seen = rest[:f]
    groups = list(zip(*[iter(rest[f + 1 :])] * 3, strict=True))
    assert len(groups) == rest[f]
    u = sum(axes.bit_count() == 2 for _, _, axes in groups)
    n = (25 - f) // 2
    need = [
        7
        - f
        + sum(mask >> i & 1 for mask in [low1, low2, *seen])
        - sum(axes >> i & 1 for _, _, axes in groups)
        for i in range(n)
    ]

    mode = "batch"
    suffix = ""
    if f == 5:
        assert u == 0
        key, axes, order = five_fixed(need, seen, low1, low2)
    else:
        assert 0 <= u <= 5 and pure == 12 - u // 2
        assert max(need) <= 6 and need.count(6) <= 2
        if u % 2:
            if need.count(6) == 2:
                return f"sixes-u{u}-paths{paths}", row
            if u in (1, 3) and max(need) < 6:
                mode = "expand"
            suffix, (key, axes, order) = mover_components(
                need, seen, low1, low2, groups
            )
        elif u == 4 or (u == 2 and max(need) == 6):
            # Independent searches can exploit permutations of isolated pairs.
            return f"single-u{u}", row
        else:
            key, axes, order = three_fixed(need, seen, low1, low2)
    assert sorted(axes) == list(range(n)) and sorted(order) == list(range(f))
    rows = [(size, image(y, order), image(z, axes)) for size, y, z in groups]
    if f == 5:
        rows.sort()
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
    name = tuple(need[i] for i in axes) if f == 5 else f"{mode}-u{u}{suffix}"
    return name, result


def five_fixed(need, seen, low1, low2):
    f, n = len(seen), len(need)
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

    return best


def three_fixed(need, seen, low1, low2):
    # Only the three axes of highest quota need to change places.
    ranked = sorted(range(len(need)), key=lambda i: -need[i])
    assert need[ranked[2]] > need[ranked[3]]
    heads = [ranked[:3]] if max(need) == 6 else permutations(ranked[:3])
    best = None
    for head in heads:
        axes = [*head, *ranked[3:]]
        masks = [image(x, axes) for x in seen]
        order = sorted(range(3), key=lambda i: masks[i])
        key = tuple(masks[i] for i in order) + (image(low1, axes), image(low2, axes))
        if best is None or key < best[0]:
            best = key, axes, order
    return best


def mover_components(need, seen, low1, low2, groups):
    # The saturated graph has disjoint edges, singletons and at most
    # one two-edge path. Only the diamond can reuse an axis.
    neighbours = [set() for _ in need]
    for _, _, mask in groups:
        if mask.bit_count() == 2:
            i, j = (i for i in range(len(need)) if mask >> i & 1)
            neighbours[i].add(j)
            neighbours[j].add(i)
    components = []
    for i, adj in enumerate(neighbours):
        if not adj:
            components.append([i])
        elif len(adj) == 2:
            components.append([i, *adj])
        else:
            (j,) = adj
            if i < j and len(neighbours[j]) == 1:
                components.append([i, j])
    assert sorted(i for part in components for i in part) == list(range(len(need)))

    best = None
    for order in permutations(range(len(seen))):
        masks = [seen[j] for j in order] + [low1, low2]
        bits = [tuple(m >> i & 1 for m in masks) for i in range(len(need))]
        parts = []
        for component in components:
            # Put the centre of a path first, then break quota ties by
            # fixed opponents and low masks to align the later partitions.
            part = sorted(
                component, key=lambda i: (-len(neighbours[i]), -need[i], bits[i])
            )
            parts.append(
                (
                    len(part),
                    tuple(need[i] for i in part),
                    tuple(bits[i] for i in part),
                    part,
                )
            )
        parts.sort()
        axes = [i for _, _, _, part in parts for i in part]
        key = tuple(image(mask, axes) for mask in masks)
        if best is None or key < best[0]:
            best = key, axes, order
            suffix = "".join(
                "-" + "".join(map(str, quotas)) for _, quotas, _, _ in parts
            )
    return suffix, best


def batch(source, dest, three=False):
    batches = defaultdict(list)
    for line in source:
        row = tuple(map(int, line.split()))
        assert row[0] == (3 if three else 5)
        if three or row[3] == 8:
            key, result = classify(row)
            batches[key].append(result)
    dest.mkdir(exist_ok=True, parents=True)
    for i, key in enumerate(sorted(batches)):
        rows = batches[key]
        name = key if three else f"eight-{i}"
        path = dest / f"{name}.in"
        print(path, key, len(rows), file=sys.stderr)
        with path.open("w") as out:
            for row in rows:
                print(*row, file=out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument(
        "--three", action="store_true", help="classify all three-fixed cases"
    )
    args = parser.parse_args()
    batch(sys.stdin, args.directory, args.three)
