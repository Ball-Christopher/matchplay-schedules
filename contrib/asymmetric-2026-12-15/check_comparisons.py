"""Verify the comparison files directly from group lists, without a solver."""

import json
from collections import Counter, defaultdict
from itertools import combinations, pairwise
from pathlib import Path

here = Path(__file__).resolve().parent
players = range(1, 26)


def read(name):
    return json.loads((here / f"v25_{name}.json").read_text())


def week_sets(data, mode):
    def group(g):
        if mode == "physical":
            return tuple(sorted(g["group"]))
        return tuple(sorted(tuple(sorted(e)) for e in g["scored"]))

    return [
        frozenset(group(g) for g in w if mode != "full" or len(g["scored"]) == 6)
        for w in data["weeks"]
    ]


def verify(
    name, exceptions, reference, held, common, off, returns, extra=None, misses=4
):
    data = read(name)
    assert (
        data["players"] == 25
        and len(data["weeks"]) == data["weeks_count"] == 9
        and data["lane_pairs"] == 7
    )
    if exceptions:
        assert data["default_mix_1_2_3"] == [1, 1, 7]
        assert data["mix_exceptions"] == {str(x): [0, 3, 6] for x in exceptions}
        assert "mix_1_2_3" not in data
    else:
        assert data["mix_1_2_3"] == [1, 1, 7]
        assert Counter(week_sets(data, "scored")) == Counter(
            week_sets(read(reference), "scored")
        )
    tally = Counter()
    visits = defaultdict(list)
    roles = defaultdict(Counter)
    positions = defaultdict(Counter)
    prefix = []
    for w in data["weeks"]:
        assert sorted(g["lane"] for g in w) == list(range(1, 8))
        assert sorted(len(g["group"]) for g in w) == [2, 3] + 5 * [4]
        assert sorted(x for g in w for x in g["group"]) == list(players)
        for g in w:
            members = g["group"]
            edges = {tuple(sorted(e)) for e in g["scored"]}
            assert len(edges) == len(g["scored"]) and edges <= set(
                combinations(sorted(members), 2)
            )
            tally.update(edges)
            degree = Counter(x for e in edges for x in e)
            for j, x in enumerate(members):
                visits[x].append(g["lane"])
                positions[x, len(members)][j] += 1
                roles[x][degree[x]] += 1
        prefix.append(len(tally))
    for x in players:
        assert roles[x] == ({2: 3, 3: 6} if x in exceptions else {1: 1, 2: 1, 3: 7})
        assert sum(k * v for k, v in roles[x].items()) == 24
    over = {
        (x, i): n for x, r in visits.items() for i, n in Counter(r).items() if n > 2
    }
    assert over == (extra or {})
    for (_, k), counts in positions.items():
        vals = [counts[i] for i in range(k)]
        assert max(vals) - min(vals) <= 1
    assert len(tally) == data["distinct_opponent_pairs"] == int(name[:3])
    assert tally.total() == 300 and max(tally.values()) == 2
    assert sorted(set(combinations(players, 2)) - tally.keys()) == list(
        map(tuple, data["missing"])
    )
    assert sorted(e for e, n in tally.items() if n > 1) == list(
        map(tuple, data["repeated"])
    )
    assert data["scored_three_times"] == []
    missing = [(x, i) for x in players for i in range(1, 8) if i not in visits[x]]
    same = [
        (x, t)
        for x in players
        for t, (a, b) in enumerate(pairwise(visits[x]), 1)
        if a == b
    ]
    assert (
        len(missing) == misses
        and len({x for x, i in missing} | {x for x, i in over})
        == data["lane_bowlers_off"]
        == off
    )
    assert len(same) == returns
    base = read(reference)
    assert (
        len(set(week_sets(base, "physical")) & set(week_sets(data, "physical")))
        == common
    )
    # The reference uses 43 distinct full groups. Their retained intersections
    # must extend to a bijection between the two orders of weeks.
    a, b = (week_sets(d, "full") for d in (data, base))
    assert len(set.union(set(), *a) & set.union(set(), *b)) == held
    match = [{i for i, v in enumerate(b) if w & v} for w in a]
    assert all(len(m) == 1 for m in match) and set.union(*match) == set(range(9))
    print(
        name, "distinct by week", prefix, "missed lanes", missing, "returns after", same
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    verify("294_lanes", set(), "294c", 43, 9, 3, 2)
    verify("294_two_off", set(), "294c", 43, 9, 2, 4, {(9, 1): 3})
    verify("294_two_misses", set(), "294c", 43, 9, 3, 5, {(9, 3): 3, (10, 2): 3}, 2)
    verify("296_individual", {16}, "294", 43, 7, 3, 1)
    verify("297_individual", {3, 9}, "294", 42, 8, 4, 1)
