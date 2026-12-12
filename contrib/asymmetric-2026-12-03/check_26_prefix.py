"""Verify the eight saved weeks and bound new opponents in the final week."""

import json
from collections import Counter
from itertools import combinations
from pathlib import Path


def matches(group):
    return set(combinations(sorted(group), 2))


def bonus_bound(quartets, used=0):
    """Maximum disjoint bonuses above the baseline three edges per quartet."""
    for i, (mask, bonus) in enumerate(quartets):
        if not mask & used:
            rest = quartets[i + 1:]
            return max(bonus_bound(rest, used),
                       bonus + bonus_bound(rest, used | mask))
    return 0


def main():
    draw = json.loads(Path(__file__).with_name("v26_8w_prefix.json").read_text())
    players = set(range(1, 27))
    seen = set()
    doubles = Counter()
    assert (draw["players"], draw["weeks_count"], draw["lane_pairs"]) == (26, 8, 7)
    assert len(draw["weeks"]) == 8
    for week in draw["weeks"]:
        assert sorted(lane["lane"] for lane in week) == list(range(1, 8))
        assert sorted(p for lane in week for p in lane["group"]) == sorted(players)
        for lane in week:
            group = lane["group"]
            scored = {tuple(sorted(edge)) for edge in lane["scored"]}
            assert len(scored) == len(lane["scored"])
            assert scored <= matches(group) and seen.isdisjoint(scored)
            degree = Counter(p for edge in scored for p in edge)
            if len(group) == 4 and scored == matches(group):
                pass
            else:
                assert len(group) in (2, 4) and degree == Counter(group)
                doubles.update(group)
            seen.update(scored)

    assert doubles == Counter(range(1, 25))
    missing = matches(players) - seen
    assert len(seen) == 288 and (25, 26) in missing
    assert Counter(p for e in missing for p in e) == Counter(
        {p: 3 if p <= 24 else 1 for p in players})

    # Bowlers 25 and 26 still need their doubles night. All others need a four.
    dense = []
    for group in combinations(range(1, 25), 4):
        score = len(missing & matches(group))
        if score > 3:
            dense.append((sum(1 << p for p in group), score - 3))
    upper = 1 + 6 * 3 + bonus_bound(dense)
    witness = draw["trial_ninth_week"]
    assert sorted(p for group in witness for p in group) == sorted(players)
    assert witness[0] == [25, 26] and list(map(len, witness[1:])) == [4] * 6
    achieved = sum(len(missing & matches(group)) for group in witness)
    print(f"8 weeks, 7 lane pairs, {len(seen)} unique matches, {len(missing)} missing.")
    print(f"Trial ninth week adds {achieved} unique matches. Upper bound {upper}.")
    assert upper < len(missing)


if __name__ == "__main__":
    main()
