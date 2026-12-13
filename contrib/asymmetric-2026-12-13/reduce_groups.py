"""Filter and relabel the projections from stationary.py before unordered.cpp.

Only the explicit permutation and equality check matter. A different
labelling algorithm might leave more representatives without losing cases.
"""

import argparse
import sys
from collections import Counter, defaultdict

import pynauty


def key(f, counts, low1, low2, seen, rows):
    n = (25 - f) // 2
    colours = defaultdict(set)
    adjacency = {}
    for i in range(n):
        colours[0, low1 >> i & 1, low2 >> i & 1].add(i)
    for j, m in enumerate(seen, n):
        colours[1,].add(j)
        adjacency[j] = [i for i in range(n) if m >> i & 1]
    for j, (size, fixed, axes) in enumerate(rows, n + f):
        colours[2, size].add(j)
        adjacency[j] = [i for i in range(n) if axes >> i & 1] + [
            n + i for i in range(f) if fixed >> i & 1
        ]
    graph = pynauty.Graph(
        n + f + len(rows),
        adjacency_dict=adjacency,
        vertex_coloring=[colours[k] for k in sorted(colours)],
    )
    perm = pynauty.canon_label(graph)
    axes = [i for i in perm if i < n]
    players = [i - n for i in perm if n <= i < n + f]
    assert sorted(axes) == list(range(n)) and sorted(players) == list(range(f))

    def image(m, order=axes):
        return sum(1 << i for i, j in enumerate(order) if m >> j & 1)

    # The star/paw flag is only used to label the output counters. Keep
    # every datum used in the combinatorial test, including multiplicities.
    return (
        f,
        counts,
        image(low1),
        image(low2),
        tuple(image(seen[i]) for i in players),
        tuple(sorted((size, image(y, players), image(z)) for size, y, z in rows)),
    )


def reduce_rows(source, minimum, maximum):
    distinct = set()
    before = Counter()
    after = Counter()
    for line in source:
        row = tuple(map(int, line.split()))
        f = row[0]
        seen = row[9 : 9 + f]
        rows = list(zip(*[iter(row[10 + f :])] * 3, strict=True))
        assert len(rows) == row[9 + f]
        whole = sum(size == 4 and not fixed for size, fixed, _ in rows)
        before[whole] += 1
        if whole < minimum or (maximum is not None and whole > maximum):
            continue
        k = key(f, row[2:7], row[7], row[8], seen, rows)
        if k not in distinct:
            after[whole] += 1
            distinct.add(k)
            print(line, end="")
    print(
        "Invariant foursomes on movers, before",
        sorted(before.items()),
        "after",
        sorted(after.items()),
        file=sys.stderr,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--minimum", type=int, default=0, help="minimum invariant foursomes on movers"
    )
    parser.add_argument(
        "--maximum", type=int, help="maximum invariant foursomes on movers"
    )
    args = parser.parse_args()
    reduce_rows(sys.stdin, args.minimum, args.maximum)
