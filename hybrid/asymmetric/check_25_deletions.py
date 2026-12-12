"""Test 25 in nine with the surviving intact v28 foursomes scored in place."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path


def obstruction(weeks, removed):
    points = set(range(1, 29)).difference(removed)
    available = {a: set() for a in points}
    required = set(combinations(sorted(points), 2))
    for t, week in enumerate(weeks):
        fixed = set()
        for group in week:
            if points.issuperset(group):
                fixed.update(group)
                required.difference_update(combinations(sorted(group), 2))
        free = points - fixed
        if len(free) == 1:
            return 'singleton'
        for a in free:
            available[a].add(t)

    forced = Counter()
    for a, b in required:
        shared = available[a] & available[b]
        assert shared
        if len(shared) == 1:
            t, = shared
            forced[a, t] += 1
            forced[b, t] += 1
    if any(all(forced[a, t] >= 2 for t in available[a]) for a in points):
        return 'cannot have a one-opponent night'
    return 'undecided'


if __name__ == '__main__':
    path = Path(__file__).resolve().parents[2] / '4way/v28.json'
    weeks = [[row[i:i+4] for i in range(0, 28, 4)] for row in json.loads(path.read_text())['weeks']]
    print(Counter(obstruction(weeks, removed) for removed in combinations(range(1, 29), 3)))
