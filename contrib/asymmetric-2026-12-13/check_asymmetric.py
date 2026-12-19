"""Verify an asymmetric scored collection and bound its compatible weeks."""

import json
from collections import Counter
from itertools import combinations
from pathlib import Path

from check_groups import weeks


def check():
    doc = json.loads(Path(__file__).with_name("v25_asymmetric_groups.json").read_text())
    players = set(range(1, 26))
    groups = []
    scores = Counter()
    mix = {x: [] for x in players}
    relations = {x: [] for x in players}
    for g in doc["groups"]:
        seats = frozenset(g["players"])
        assert len(seats) == len(g["players"]) and seats <= players
        groups.append(seats)
        edges = set(combinations(sorted(seats), 2))
        for a, b in g.get("unscored", []):
            edges.remove((a, b))
        scores.update(edges)
        deg = Counter(x for e in edges for x in e)
        for x in seats:
            mix[x].append(deg[x])
            relations[x].append(
                (
                    deg[x],
                    [(y, deg[y], tuple(sorted((x, y))) in edges) for y in seats - {x}],
                )
            )
    assert scores == Counter(combinations(sorted(players), 2))
    assert all(sorted(v) == [1, 2] + [3] * 7 for v in mix.values())
    assert Counter(map(len, groups)) == {4: 45, 3: 9, 2: 9}

    # Each round gives a player an invariant label using only the previous
    # labels, the degrees in each group and which pairs were scored.
    colors = dict.fromkeys(players, 0)
    while True:
        keys = {
            x: (
                colors[x],
                tuple(
                    sorted(
                        (d, tuple(sorted((colors[y], k, b) for y, k, b in row)))
                        for d, row in relations[x]
                    )
                ),
            )
            for x in players
        }
        ids = {v: i for i, v in enumerate(sorted(set(keys.values())))}
        print(len(ids), "player classes")
        if len(set(colors.values())) == len(ids):
            break
        colors = {x: ids[keys[x]] for x in players}
    assert len(ids) == 25
    options = list(weeks(groups, players))
    shown = [frozenset(i - 1 for i in w) for w in doc["compatible_weeks"]]
    assert len(shown) == 4 and all(w in options for w in shown)
    assert len(set().union(*shown)) == 28
    assert not any(len(set().union(*rows)) == 35 for rows in combinations(options, 5))
    print(
        "All 300 pairs, correct mixes, trivial symmetry,",
        len(options),
        "candidate weeks, maximum 4 compatible.",
    )


if __name__ == "__main__":
    check()
