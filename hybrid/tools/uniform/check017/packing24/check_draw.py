"""Verify the near draw, then try all completions retaining three fours weeks."""

import json
import subprocess
from collections import Counter
from itertools import chain, combinations
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent


def check():
    draw = json.loads((HERE.parent / "v24_1-2-6_two_repeats.json").read_text())
    players = range(1, 25)
    meetings, lanes, seats = Counter(), Counter(), Counter()
    fours = []
    assert draw["players"] == 24 and draw["lane_pairs"] == 8
    for size, week in zip([4] * 6 + [3, 3, 2], draw["weeks"], strict=True):
        assert len(week) == 8
        groups = []
        for lane, entry in enumerate(week):
            if not entry:
                continue
            if isinstance(entry, dict):
                assert size == 2 and len(entry["wrapped"]) == 2
                matches = entry["wrapped"]
            else:
                matches = [entry]
            for g in matches:
                assert len(g) == size
                groups.append(g)
                meetings.update(combinations(sorted(g), 2))
                for seat, p in enumerate(g):
                    lanes[p, lane] += 1
                    seats[p, size, seat] += 1
        assert sorted(chain.from_iterable(groups)) == list(players)
        if size == 4:
            fours.append([sum(1 << (p - 1) for p in g) for g in groups])
            assert max(meetings.values()) == 1
            if len(fours) == 6:
                # Both remaining possible trios for bowler 24 need bowler 14.
                assert [
                    g
                    for g in combinations(players, 3)
                    if 24 in g and meetings.keys().isdisjoint(combinations(g, 2))
                ] == [(3, 14, 24), (7, 14, 24)]
    assert sum(meetings.values()) == 276 and len(meetings) == 274
    assert (
        sorted(list(e) for e, n in meetings.items() if n > 1)
        == draw["repeated_couples"]
        == [[1, 15], [2, 16]]
    )
    assert (
        sorted(list(e) for e in combinations(players, 2) if e not in meetings)
        == draw["missing_couples"]
        == [[1, 16], [2, 15]]
    )
    for p in players:
        for size in (2, 3, 4):
            counts = [seats[p, size, i] for i in range(size)]
            assert max(counts) - min(counts) <= 1
    exact = [p for p in players if all(1 <= lanes[p, l] <= 2 for l in range(8))]
    print("274 couples, balanced positions, exact lanes for", len(exact), "bowlers.")
    assert len(exact) == 20
    return fours


if __name__ == "__main__":
    fours = check()
    starts = [
        " ".join(map(str, chain.from_iterable(triple)))
        for triple in combinations(fours, 3)
    ]
    with TemporaryDirectory() as tmp:
        exe = Path(tmp) / "check"
        subprocess.run(
            ["c++", "-std=c++20", "-O3", HERE / "check.cpp", "-o", exe], check=True
        )
        result = subprocess.run(
            [exe, "3"],
            input="\n".join(starts),
            text=True,
            check=True,
            stdout=subprocess.PIPE,
        )
        print(result.stdout)
        assert result.stdout.startswith(
            "20 starts, 855 six-week packings, 0 seven-week packings"
        )
