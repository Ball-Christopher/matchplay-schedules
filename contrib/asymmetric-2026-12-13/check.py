"""Recount the two incomplete trials and certify the last-week bound at 26."""

import json
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
from pathlib import Path


def edges(group):
    return set(combinations(sorted(group), 2))


def last_week(missing):
    # 25 and 26 must score one match each. The other 24 need full fours.
    assert (25, 26) in missing
    assert Counter(x for e in missing for x in e) == Counter(
        {x: 3 if x <= 24 else 1 for x in range(1, 27)}
    )
    fours = [g for g in combinations(range(1, 25), 4) if edges(g) <= missing]
    inside = set().union(*fours)
    assert len(fours) == 3 and len(inside) == 12
    rest = frozenset(range(1, 25)) - inside
    assert not any((x in rest) != (y in rest) for x, y in missing)
    # Splitting even one K4 loses at least three matches. The other 12
    # split into two six-vertex components, each contributing at most six
    # edges among groups of size <= 4 (check all possible partitions).
    start = {min(rest)}
    while True:
        step = start | {y for edge in missing if start.intersection(edge) for y in edge}
        if step == start:
            break
        start = step
    assert len(start) == 6

    @lru_cache(None)
    def best(left):
        if not left:
            return 0
        return max(
            len(edges(g) & missing) + best(left.difference(g))
            for size in range(1, min(4, len(left)) + 1)
            for tail in combinations(sorted(left)[1:], size - 1)
            for g in [(min(left), *tail)]
        )

    bound = best(frozenset(start)) + best(rest - start)
    assert bound <= 12

    # With all three K4 components intact, the other twelve must form three fours.
    @lru_cache(None)
    def exact(left):
        if not left:
            return 0
        return max(
            len(edges(g) & missing) + exact(left.difference(g))
            for tail in combinations(sorted(left)[1:], 3)
            for g in [(min(left), *tail)]
        )

    return 1 + max(15 + bound, 18 + exact(rest))


def check(v):
    doc = json.loads(Path(__file__).with_name(f"v{v}_trial.json").read_text())
    roster = set(range(1, v + 1))
    mix = [1, 1, 7] if v == 25 else [1, 0, 8]
    assert doc["players"] == v and doc["mix_1_2_3"] == mix
    assert doc["weeks_count"] == len(doc["weeks"]) == 9 and doc["lane_pairs"] == 7
    pairs = Counter()
    levels = defaultdict(Counter)
    visits = defaultdict(Counter)
    positions = defaultdict(Counter)
    shapes = Counter()
    totals = []
    for i, week in enumerate(doc["weeks"]):
        assert sorted(g["lane"] for g in week) == list(range(1, 8))
        assert sorted(x for g in week for x in g["group"]) == sorted(roster)
        if i == 8 and v == 26:
            assert all(levels[x][1] == int(x <= 24) for x in roster)
            assert last_week(edges(roster) - pairs.keys()) == 29
        for lane in week:
            g = lane["group"]
            assert len(g) in (2, 3, 4)
            scored = [tuple(sorted(e)) for e in lane["scored"]]
            assert set(scored) <= edges(g) and len(set(scored)) == len(scored)
            pairs.update(scored)
            degrees = Counter(x for e in scored for x in e)
            assert set(degrees) == set(g)
            shapes[tuple(sorted(degrees.values()))] += 1
            for j, x in enumerate(g):
                levels[x][degrees[x]] += 1
                visits[x][lane["lane"]] += 1
                positions[x, len(g)][j] += 1
        totals.append(len(pairs))
    expected = (
        [34, 68, 102, 136, 170, 204, 237, 266, 291]
        if v == 25
        else [33, 66, 103, 140, 177, 214, 251, 288, 317]
    )
    assert totals == expected and len(pairs) == doc["distinct_opponent_pairs"]
    assert sorted(edges(roster) - pairs.keys()) == list(map(tuple, doc["missing"]))
    assert sorted(e for e, count in pairs.items() if count == 2) == list(
        map(tuple, doc["repeated"])
    )
    assert max(pairs.values()) == 2
    assert all([levels[x][d] for d in (1, 2, 3)] == mix for x in roster)
    for (_, size), c in positions.items():
        counts = [c[j] for j in range(size)]
        assert max(counts) - min(counts) <= 1
    assert max(max(c.values()) for c in visits.values()) == 3
    off = sorted(x for x, c in visits.items() if len(c) != 7 or max(c.values()) > 2)
    assert len(off) == 3
    assert shapes[(3, 3, 3, 3)] == (43 if v == 25 else 52)
    print(v, "coverage", totals, "off lanes", off, "score shapes", dict(shapes))
    return doc["weeks"]


def check_construction(small, large):
    # Compare scored pairs so independent doubles may share a physical lane.
    def scored(week):
        return {tuple(sorted(e)) for g in week for e in g["scored"]}

    def rotate(x):
        return x if x > 24 else (x - 1) // 3 * 3 + x % 3 + 1

    for i, j in [(0, 0), (1, 1), (2, 3), (3, 4), (4, 2), (5, 6), (6, 7), (7, 5)]:
        assert {tuple(sorted(map(rotate, e))) for e in scored(large[i])} == scored(
            large[j]
        )

    def without_four(e):
        return tuple(x - int(x > 4) for x in e)

    for i in range(6):
        assert scored(small[i]) == {
            without_four(e) for e in scored(large[i + 2]) if 4 not in e
        }
    for i in range(2):
        for g in large[i]:
            if len(g["scored"]) == 6 and 4 not in g["group"]:
                assert edges(without_four(g["group"])) <= scored(small[i + 6])


if __name__ == "__main__":
    check_construction(check(25), check(26))
