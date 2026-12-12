"""Necessary fixed-week conditions for prime-order symmetries of a scored season.

For primes greater than four, moving and fixed bowlers cannot share a group in
a fixed week. A moving group meets each bowler orbit in at most one member.
Split wrapped independent matches into two scored components.
"""
from itertools import combinations


def group_profiles(size):
    pairs = list(combinations(range(size), 2))
    profiles = set()
    for mask in range(1 << len(pairs)):
        degrees = [0] * size
        for i, (a, b) in enumerate(pairs):
            if mask >> i & 1:
                degrees[a] += 1
                degrees[b] += 1
        if min(degrees) > 0:
            profiles.add(tuple(degrees.count(d) for d in (1, 2, 3)))
    return profiles


def fits(roster, mix, prime, cycles, moved_weeks, lanes=None):
    weeks = sum(mix)
    movers = cycles * prime
    # Each low-degree count is below p, so all low-degree nights of a fixed
    # bowler are fixed. A fixed-fixed edge in a moved week would repeat.
    assert max(mix[:2]) < prime
    if roster > movers and movers != 3 * moved_weeks:
        return False
    fixed_weeks = weeks - moved_weeks
    fixed_players = roster - movers
    if fixed_players and sum(mix[:2]) > fixed_weeks:
        return False
    if fixed_weeks and lanes is not None:
        fixed_groups = (fixed_players + 3) // 4
        moving_group_orbits = (cycles + 3) // 4
        if fixed_groups + prime * moving_group_orbits > lanes:
            return False
    if fixed_players == 8 and fixed_weeks == 3 and mix[:2] == (1, 0):
        # In the fixed subdraw, physical pairs occur in even numbers per week.
        # Thus the number of stars is a multiple of four, but eight low
        # appearances cannot support four stars. Four full quartets are needed.
        # A week with two disjoint quartets leaves no quartet for any other week.
        first = set(range(4))
        assert all(max(len(first & set(q)), len(set(q) - first)) >= 2
                   for q in combinations(range(8), 4))
        return False
    if fixed_weeks == 0 and any(roster * n % prime for n in mix):
        return False
    weekly = [set() for _ in range(cycles + 1)]
    weekly[0].add((0, 0, 0))
    for i in range(cycles):
        for size in (2, 3, 4):
            if i + size <= cycles:
                for row in weekly[i]:
                    for group in group_profiles(size):
                        weekly[i + size].add(tuple(a + b for a, b in zip(row, group)))
    budget = tuple(cycles * n for n in mix)
    totals = {(0, 0, 0)}
    for _ in range(fixed_weeks):
        totals = {tuple(a + b for a, b in zip(total, row))
                  for total in totals for row in weekly[cycles]
                  if all(a + b <= cap for a, b, cap in zip(total, row, budget))}
    return bool(totals)


if __name__ == '__main__':
    for roster, mix, lanes in [(25, (1, 1, 7), None), (26, (1, 0, 8), None),
                               (38, (1, 0, 12), None), (33, (0, 4, 8), 9),
                               (33, (1, 2, 9), 9), (34, (0, 3, 9), 9),
                               (34, (1, 1, 10), 9)]:
        for p in range(5, roster + 1):
            if any(p % q == 0 for q in range(2, int(p ** .5) + 1)):
                continue
            survivors = [(k, w) for k in range(1, roster // p + 1)
                         for w in range(0, sum(mix) + 1, p) if fits(roster, mix, p, k, w, lanes)]
            if survivors:
                print(roster, 'prime', p, 'possible (bowler orbits of size p, moved weeks)', survivors)
            else:
                print(roster, mix, 'excluded prime', p)
