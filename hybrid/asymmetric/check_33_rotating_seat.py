"""Test a 33rd bowler rotating among vacancies in a 36-bowler covering."""
from itertools import combinations
import json
from pathlib import Path


PARENT = Path(__file__).resolve().parent / 'draws/v36_12w_0-1-11.json'


def bits(points):
    return sum(1 << p for p in points)


def can_place(weeks, removed, limit):
    fixed = sorted(set(range(1, 37)).difference(removed))
    full = bits(fixed)
    newcomer = 1 << 37
    choices = []
    for week in weeks:
        groups = [g.difference(removed) for g in week]
        options = []
        for i, g in enumerate(groups):
            if not 1 <= len(g) <= 3:
                continue
            others = groups[:i] + groups[i + 1:]
            if any(len(h) < 2 for h in others):
                continue
            doubles = bits(p for h in others if len(h) == 2 for p in h)
            if len(g) == 1:
                doubles |= newcomer | bits(g)
            if doubles.bit_count() <= limit:
                options.append((bits(g), doubles))
        if not options:
            return False
        choices.append(options)

    choices.sort(key=len)
    available = [0] * 13
    compulsory = [0] * 13
    capacity = [0] * 13
    for i in reversed(range(12)):
        available[i] = available[i + 1]
        shared = choices[i][0][1]
        for opponents, doubles in choices[i]:
            available[i] |= opponents
            shared &= doubles
        compulsory[i] = shared | compulsory[i + 1]
        capacity[i] = capacity[i + 1] + max(m.bit_count() for m, _ in choices[i])

    def place(i, missing, doubles):
        if (doubles | compulsory[i]).bit_count() > limit:
            return False
        if missing & ~available[i] or missing.bit_count() > capacity[i]:
            return False
        if i == 12:
            return True
        return any(place(i + 1, missing & ~opponents, doubles | low)
                   for opponents, low in choices[i])

    return place(0, full, 0)


def main():
    weeks = [[set(g['group']) for g in w] for w in json.loads(PARENT.read_text())['weeks']]
    # The published 28-on-mix draw places original bowler 36 back in its own seats.
    assert can_place(weeks, {7, 17, 33, 36}, 5)
    successes = sum(can_place(weeks, set(rm), 4) for rm in combinations(range(1, 37), 4))
    print(f'{successes} of 58,905 deletions permit all pairs and at most four doubles bowlers.')
    assert successes == 0


if __name__ == '__main__':
    main()
