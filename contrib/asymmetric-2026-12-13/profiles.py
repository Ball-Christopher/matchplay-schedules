"""All possible scoring inventories for the odd rosters, ignoring opponent identities."""

from collections import Counter
from itertools import combinations, combinations_with_replacement


def inventories(v):
    weeks = (v + 2) // 3
    # Each scoring component has 2 to 4 vertices. Split disconnected pairs.
    # Values are (number scoring 1, number scoring 2, number scoring 3).
    shapes = {
        "pair": (2, 0, 0),
        "path3": (2, 1, 0),
        "triangle": (0, 3, 0),
        "star": (3, 0, 1),
        "path4": (2, 2, 0),
        "cycle": (0, 4, 0),
        "paw": (1, 2, 1),
        "diamond": (0, 2, 2),
        "full": (0, 0, 4),
    }
    degrees = set()
    for k in range(2, 5):
        edges = list(combinations(range(k), 2))
        for mask in range(1 << len(edges)):
            counts = Counter(x for j, e in enumerate(edges) if mask >> j & 1 for x in e)
            if len(counts) == k:
                degrees.add(tuple(list(counts.values()).count(d) for d in (1, 2, 3)))
    assert degrees == set(shapes.values()) | {(4, 0, 0)}

    # All possible weekly counts of pairs, trios, foursomes. Bound the
    # total pairs by v/2 and combined pair/trio seats by 2v low appearances.
    options = [
        (p, t, (v - 2 * p - 3 * t) // 4)
        for p in range(v // 2 + 1)
        for t in range(v // 3 + 1)
        if 2 * p + 3 * t <= v and (v - 2 * p - 3 * t) % 4 == 0
    ]
    seasons = {(0, 0, 0): {()}}
    for _ in range(weeks):
        next_seasons = {}
        for (p, t, f), patterns in seasons.items():
            for a, b, c in options:
                if 2 * (p + a) > v or 2 * (p + a) + 3 * (t + b) > 2 * v:
                    continue
                result = next_seasons.setdefault((p + a, t + b, f + c), set())
                result.update(
                    tuple(sorted((*pattern, (a, b, c)))) for pattern in patterns
                )
        seasons = next_seasons

    partial = [
        name for name, shape in shapes.items() if sum(shape) == 4 and name != "full"
    ]
    for (p, t, f), patterns in sorted(seasons.items()):
        spare = 2 * v - 2 * p - 3 * t
        for k in range(min(f, spare // 2) + 1):
            for groups in combinations_with_replacement(partial, k):
                ones = sum(shapes[g][0] for g in groups)
                twos = sum(shapes[g][1] for g in groups)
                if ones + twos != spare:
                    continue
                for paths in range(t + 1):
                    if 2 * p + 2 * paths + ones == v:
                        yield patterns, (p, paths, t - paths, f - k, groups)


if __name__ == "__main__":
    for v, expected in [(25, 2), (37, 14)]:
        rows = list(inventories(v))
        print(v, "inventories", len(rows))
        for weeks, counts in rows:
            print(
                "weekly (2,3,4) counts",
                [dict(Counter(w)) for w in sorted(weeks)],
                "season (pairs, paths on 3, triangles, full fours, partial fours)",
                counts,
            )
        assert len(rows) == expected
        if v == 25:
            assert all(weeks == {((1, 1, 5),) * 9} for weeks, _ in rows)
            assert {counts for _, counts in rows} == {
                (9, 2, 7, 43, ("star", "diamond")),
                (9, 3, 6, 43, ("paw", "diamond")),
            }
        else:
            assert all(
                t >= 8 and f in (100, 101) and 1 <= len(part) <= 4
                for _, (_, _, t, f, part) in rows
            )
            assert all(
                pattern.count((1, 1, 8)) >= 12
                and set(pattern) <= {(1, 1, 8), (0, 3, 7), (3, 1, 7)}
                for weeks, _ in rows
                for pattern in weeks
            )
