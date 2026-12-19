"""Recount the saved nine-week star trials, including lanes and positions."""

import json
from collections import Counter, defaultdict
from itertools import combinations, pairwise
from pathlib import Path

from trial_quads import scores


def verify(target=291, alternate=False):
    assert target in (291, 292)
    improved = target == 292
    assert not alternate or improved
    data = json.loads(
        Path(__file__)
        .with_name(
            "v25_292b.json"
            if alternate
            else "v25_292.json"
            if improved
            else "v25_star.json"
        )
        .read_text()
    )
    weeks = data["weeks"]
    if alternate:
        prior = json.loads(Path(__file__).with_name("v25_292.json").read_text())[
            "weeks"
        ]
        assert weeks[:7] == prior[:7]
        changes = [
            (t, g["lane"])
            for t, (u, v) in enumerate(zip(prior, weeks), 1)
            for g, h in zip(u, v)
            if g["scored"] != h["scored"]
        ]
        assert changes == [(8, 3), (8, 6)]
    roster = list(range(1, 26))
    assert (
        len(weeks) == data["weeks_count"] == 9
        and data["players"] == 25
        and data["lane_pairs"] == 7
    )
    coverage = Counter()
    appearances = defaultdict(list)
    roles = defaultdict(Counter)
    positions = defaultdict(Counter)
    sizes = Counter()
    prefix = []

    def key(w):
        return tuple(sorted(tuple(sorted(g)) for g in w))

    old_weeks = [key(w) for w in scores("original")]
    old = set(old_weeks)
    for w in weeks:
        assert sorted(g["lane"] for g in w) == list(range(1, 8))
        assert sorted(x for g in w for x in g["group"]) == roster
        assert sorted(len(g["group"]) for g in w) == [2, 3] + 5 * [4]
        actual = []
        for row in w:
            g = row["group"]
            edges = [tuple(sorted(e)) for e in row["scored"]]
            assert set(edges) <= set(combinations(sorted(g), 2))
            assert len(edges) == len(set(edges))
            actual.append(edges)
            d = Counter(x for e in edges for x in e)
            assert set(d) == set(g)
            coverage.update(edges)
            sizes[tuple(sorted(d.values()))] += 1
            for j, x in enumerate(g):
                appearances[x].append(row["lane"])
                positions[x, len(g)][j] += 1
                roles[x][d[x]] += 1
        prefix.append(len(coverage))
        old.discard(key(actual))
    assert old == {old_weeks[5 if improved else 6], *old_weeks[7:]}
    assert sizes == {
        (1, 1): 9,
        (1, 1, 2): 2,
        (2, 2, 2): 7,
        (1, 1, 1, 3): 1,
        (2, 2, 3, 3): 1,
        (3, 3, 3, 3): 43,
    }
    assert prefix == (
        [34, 68, 102, 136, 170, 203, 233, 263 if alternate else 262, 292]
        if improved
        else [34, 68, 102, 136, 170, 204, 237, 264, 291]
    )
    assert len(coverage) == data["distinct_opponent_pairs"] == target
    assert max(coverage.values()) == 2
    missing = set(combinations(roster, 2)) - coverage.keys()
    assert sorted(missing) == list(map(tuple, data["missing"]))
    assert sorted(e for e, n in coverage.items() if n > 1) == list(
        map(tuple, data["repeated"])
    )
    assert Counter(sum(x in e for e in missing) for x in roster) == (
        {0: 13, 1: 8, 2: 4} if improved else {0: 12, 1: 8, 2: 5}
    )
    assert all(
        [roles[x][i] for i in range(1, 4)] == data["mix_1_2_3"] == [1, 1, 7]
        for x in roster
    )
    for (_, k), v in positions.items():
        a = [v[i] for i in range(k)]
        assert max(a) - min(a) <= 1
    bad = [
        (x, lane)
        for x in roster
        for lane in range(1, 8)
        if not 1 <= appearances[x].count(lane) <= 2
    ]
    assert (
        bad == ([(6, 4), (14, 6)] if improved else [(7, 3), (14, 7)])
        and data["lane_bowlers_off"] == 2
    )
    assert all(max(Counter(a).values()) == 2 for a in appearances.values())
    same = [
        (x, j + 1)
        for x, a in appearances.items()
        for j, (p, q) in enumerate(pairwise(a))
        if p == q
    ]
    assert sorted(same) == ([(11, 5), (18, 1)] if improved else [(18, 8)])
    print(
        target,
        "pairs, balanced positions. After eight",
        prefix[7],
        "Missed lanes",
        bad,
        "successive visits (player, first week)",
        same,
    )


if __name__ == "__main__":
    verify()
    verify(292)
    verify(292, alternate=True)
