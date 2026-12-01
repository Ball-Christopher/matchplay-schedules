"""Count admissible third fours weeks for every possible type of starting pair."""
from functools import lru_cache
from itertools import combinations


def count_thirds(cycles):
    # An edge (a,b) represents the player in group a of week 1 and group b of week 2.
    # The absent edges form disjoint even cycles, specified by their half-lengths.
    missing = set()
    start = 0
    for size in cycles:
        for i in range(size):
            missing.update([(start + i, start + i), (start + i, start + (i + 1) % size)])
        start += size
    players = [(a, b) for a in range(6) for b in range(6) if (a, b) not in missing]
    starting_at = [[] for _ in players]
    for group in combinations(range(24), 4):
        if all(len({players[p][week] for p in group}) == 4 for week in (0, 1)):
            starting_at[group[0]].append(sum(1 << p for p in group))

    @lru_cache(None)
    def fill(left):
        if not left:
            return 1
        first = (left & -left).bit_length() - 1
        return sum(fill(left ^ g) for g in starting_at[first] if left & g == g)

    count = fill((1 << 24) - 1)
    fill.cache_clear()
    return count


if __name__ == '__main__':
    for cycles in ((6,), (4, 2), (3, 3), (2, 2, 2)):
        print(tuple(2 * n for n in cycles), count_thirds(cycles), flush=True)
