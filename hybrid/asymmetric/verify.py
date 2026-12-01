"""Verify both scoring columns in the published 24-bowler draw."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path


def verify(path):
    roster = set(range(1, 25))
    weeks = defaultdict(list)
    lanes = defaultdict(Counter)
    positions = defaultdict(Counter)
    profiles = [(1, 2, 6), (2, 0, 7)]
    meetings = [Counter(), Counter()]
    formats = [defaultdict(Counter), defaultdict(Counter)]
    rows = set()

    for line in path.read_text().splitlines():
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if not line.startswith("|") or not cells[0].isdigit():
            continue
        week, lane, order, *columns = cells
        week, lane = int(week), int(lane)
        players = [int(p) for p in order.split(",")]
        if (week, lane) in rows or len(columns) != 2 or len(set(players)) != 4 or len(players) != 4:
            raise ValueError(f"Malformed or duplicate row at week {week}, lane {lane}")
        rows.add((week, lane))
        weeks[week].extend(players)
        for position, player in enumerate(players):
            lanes[player][lane] += 1
            positions[player][position] += 1
        possible = set(combinations(sorted(players), 2))
        for column, scores in enumerate(columns):
            pairs = possible if scores == "All" else [
                tuple(sorted(map(int, pair.split("-")))) for pair in scores.split(",")
            ]
            if any(pair not in possible for pair in pairs):
                raise ValueError(f"Invalid scoring pair at week {week}, lane {lane}")
            meetings[column].update(pairs)
            counts = Counter(player for pair in pairs for player in pair)
            for player in players:
                formats[column][player][counts[player]] += 1

    if rows != {(week, lane) for week in range(1, 10) for lane in range(1, 7)}:
        raise ValueError("Expected six lane pairs in each of nine weeks")
    for week, players in weeks.items():
        if sorted(players) != sorted(roster):
            raise ValueError(f"Roster mismatch in week {week}")
    for player in roster:
        if any(lanes[player][lane] not in (1, 2) for lane in range(1, 7)):
            raise ValueError(f"Lane imbalance for bowler {player}")
        if any(positions[player][slot] not in (2, 3) for slot in range(4)):
            raise ValueError(f"Position imbalance for bowler {player}")
    expected = Counter(combinations(sorted(roster), 2))
    for column, profile in enumerate(profiles):
        if meetings[column] != expected:
            raise ValueError(f"Scoring column {profile} does not cover every pair once")
        for player in roster:
            if formats[column][player] != Counter(dict(enumerate(profile, 1))):
                raise ValueError(f"Incorrect {profile} mix for bowler {player}")


if __name__ == "__main__":
    verify(Path(__file__).with_name("v24.md"))
    print("Both draws verified: 276 pairs once, all 24 profiles, lanes and positions balanced.")
