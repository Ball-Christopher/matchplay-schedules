"""Verify the printed schedules from the seats alone, independently of build.py."""

import json
import tomllib
from collections import Counter
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent


def verify(v):
    data = json.loads((HERE / f"v{v}.json").read_text())
    weeks = data["weeks"]
    assert (
        weeks == tomllib.loads((HERE / f"v{v}.toml").read_text())["schedule"]["weeks"]
    )
    assert (data["players"], data["group"], data["rounds"], data["lambda"]) == (
        v,
        4,
        1,
        3,
    )
    assert len(weeks) == v - 1
    players = list(range(1, v + 1))
    lanes = {str(p): [0] * (v // 4) for p in players}
    positions = {str(p): [0] * 4 for p in players}
    met = Counter(dict.fromkeys(combinations(players, 2), 0))
    groups = set()
    spreads, gaps, blocks = [], [], [0]
    high = 0
    current = set()
    for i, week in enumerate(weeks, 1):
        assert sorted(week) == players
        pairs = set()
        for start in range(0, v, 4):
            g = tuple(sorted(week[start : start + 4]))
            assert g not in groups
            groups.add(g)
            pairs.update(combinations(g, 2))
        if pairs & current:
            current.clear()
            blocks.append(0)
        current.update(pairs)
        blocks[-1] += 1
        met.update(pairs)
        spreads.append(max(met.values()) - min(met.values()))
        for seat, p in enumerate(week):
            lanes[str(p)][seat // 4] += 1
            positions[str(p)][seat % 4] += 1
        assert all(max(row) - min(row) <= 1 for row in positions.values())
        diffs = [max(row) - min(row) for row in lanes.values()]
        gaps.append(max(diffs))
        high += sum(g >= 3 for g in diffs)
        if v == 24 and i in (11, 12):
            assert set(met.values()) == {1, 2}

    assert set(met.values()) == {3}
    assert all(set(row) == {3, 4} for row in lanes.values())
    assert data["lane_balance_exact"] and data["lane_off_bowlers"] == 0
    assert data["lane_counts"] == lanes and data["position_counts"] == positions
    assert data["prefix_spread"] == spreads and max(spreads) == 2
    if v == 24:
        assert spreads[:5] == spreads[-6:-1] == [1] * 5
        assert max(gaps) == 2 and len(blocks) == 15
    else:
        assert max(gaps) == 3 and gaps.count(3) == 4 and high == 10
        assert blocks == [9, 9, 9, 8]
    print(
        f"{v} bowlers, {len(groups)} distinct foursomes, {len(met)} couples, "
        f"peak spread {max(spreads)}, peak lane gap {max(gaps)}, "
        f"{high} bowler-weeks at gap 3, blocks {blocks}"
    )


if __name__ == "__main__":
    for size in (24, 36):
        verify(size)
