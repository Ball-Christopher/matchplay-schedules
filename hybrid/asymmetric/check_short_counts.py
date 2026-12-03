"""Count anonymous degree profiles of weekly lane groups, then whole seasons.

Run with Python 3. Feasibility here is a necessary condition for a fixture.
The final coordinate counts foursomes scoring a three-edge star.
"""
from itertools import combinations, product


def group_profiles():
    profiles = set()
    for size in (2, 3, 4):
        edges = list(combinations(range(size), 2))
        for flags in product((0, 1), repeat=len(edges)):
            degree = [0] * size
            for (a, b), scored in zip(edges, flags):
                degree[a] += scored
                degree[b] += scored
            if min(degree):
                profiles.add((degree.count(1), degree.count(2),
                              int(sorted(degree) == [1, 1, 1, 3]), size))
    return profiles


def possible_stars(players, weeks, mix):
    target = (players * mix[0], players * mix[1])
    groups = group_profiles()
    by_size = [set() for _ in range(players + 1)]
    by_size[0].add((0, 0, 0))
    for size, options in enumerate(by_size):
        for a, b, stars in options:
            for one, two, star, n in groups:
                if size + n <= players and a + one <= target[0] and b + two <= target[1]:
                    by_size[size + n].add((a + one, b + two, stars + star))
    season = {(0, 0, 0)}
    for _ in range(weeks):
        season = {(a + x, b + y, s + z) for a, b, s in season
                  for x, y, z in by_size[players]
                  if a + x <= target[0] and b + y <= target[1]}
    return sorted(s for a, b, s in season if (a, b) == target)


if __name__ == '__main__':
    for players, weeks in [(29, 10), (30, 10), (38, 13)]:
        for one in range(weeks + 1):
            two = 3 * weeks - (players - 1) - 2 * one
            three = weeks - one - two
            if min(two, three) < 0:
                continue
            mix = (one, two, three)
            stars = possible_stars(players, weeks, mix)
            print(players, weeks, mix, 'possible season star counts', stars)
            assert stars == ([0, 4] if (players, one) == (38, 1) else [])
