"""Verify both symmetric collections and their maximum numbers of compatible weeks."""

import json
from collections import Counter
from itertools import combinations
from pathlib import Path


def weeks(groups, remaining, used=()):
    if not remaining:
        yield frozenset(used)
        return
    if len(used) >= 7:
        return
    x = min(remaining)
    for i, g in enumerate(groups):
        if x not in g or not g <= remaining:
            continue
        if len(g) < 4 and any(len(groups[j]) == len(g) for j in used):
            continue
        yield from weeks(groups, remaining - g, (*used, i))


def check(filename, fixed, expected, maximum):
    doc = json.loads(Path(__file__).with_name(filename).read_text())
    print(filename)
    players = set(range(1, 26))
    swap = {x: x for x in doc["fixed"]}
    for a, b in doc["swapped"]:
        swap[a], swap[b] = b, a
    assert set(swap) == players and all(swap[swap[x]] == x for x in players)
    assert {x for x in players if x == swap[x]} == set(range(1, fixed + 1))
    scores = Counter()
    mix = {x: [] for x in players}
    blocks = []
    groups = []
    for g in doc["groups"]:
        seats = frozenset(g["players"])
        assert len(seats) == len(g["players"]) and seats <= players
        groups.append(seats)
        edges = set(combinations(sorted(seats), 2))
        for a, b in g.get("unscored", []):
            edges.remove((a, b))
        blocks.append(frozenset(edges))
        scores.update(edges)
        for x in seats:
            mix[x].append(sum(x in e for e in edges))
    assert scores == Counter(combinations(sorted(players), 2))
    assert all(sorted(row) == [1, 2] + [3] * 7 for row in mix.values())
    assert Counter(map(len, groups)) == {2: 9, 3: 9, 4: 45}
    assert len(set(blocks)) == len(blocks)
    image = [
        blocks.index(frozenset(tuple(sorted((swap[x], swap[y]))) for x, y in block))
        for block in blocks
    ]
    print("All 300 pairs score once. All 25 mixes and the involution check out.")
    options = list(weeks(groups, players))
    assert len(options) == expected
    for week in options:
        assert sorted(len(groups[i]) for i in week) == [2, 3, 4, 4, 4, 4, 4]
        other = frozenset(image[i] for i in week)
        print(
            "Group numbers",
            sorted(i + 1 for i in week),
            "map to week",
            options.index(other) + 1,
        )
    for k in range(len(options), 0, -1):
        for rows in combinations(options, k):
            if len(set.union(set(), *rows)) == 7 * k:
                assert k == maximum
                print(
                    "Maximum compatible weeks",
                    k,
                    "using",
                    [options.index(w) + 1 for w in rows],
                )
                return
    raise AssertionError("no packing")


if __name__ == "__main__":
    check("v25_groups.json", 3, 5, 4)
    check("v25_groups_f5.json", 5, 3, 3)
