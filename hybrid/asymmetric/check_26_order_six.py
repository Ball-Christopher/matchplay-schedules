"""Check cyclic and dihedral symmetries of order six for 26 in nine weeks.

Run with Python 3. The brief derives the five week orbits and thirteen doubles
matches used below. A row selects a group together with its translates.
"""
from collections import Counter
from itertools import chain, combinations, product


def exact_cover(ncolumns, rows):
    by_column = [0] * ncolumns
    for j, row in enumerate(rows):
        bit = 1 << j
        for i in row:
            by_column[i] |= bit
    columns = sorted(set(by_column), key=int.bit_count)
    if not columns[0]:
        return None
    conflicts = [0] * len(rows)
    covered = [0] * len(rows)
    for i, mask in enumerate(columns):
        remaining = mask
        while remaining:
            bit = remaining & -remaining
            j = bit.bit_length() - 1
            covered[j] |= 1 << i
            conflicts[j] |= mask
            remaining ^= bit

    def search(uncovered, available):
        if not uncovered:
            return []
        remaining = uncovered
        smallest = len(rows) + 1
        while remaining:
            bit = remaining & -remaining
            remaining ^= bit
            choices = columns[bit.bit_length() - 1] & available
            size = choices.bit_count()
            if not size:
                return None
            if size < smallest:
                smallest, branch = size, choices
        while branch:
            bit = branch & -branch
            branch ^= bit
            j = bit.bit_length() - 1
            solution = search(uncovered ^ covered[j], available & ~conflicts[j])
            if solution is not None:
                return [j, *solution]
        return None

    return search((1 << len(columns)) - 1, (1 << len(rows)) - 1)


def rotate(group, t):
    return tuple(sorted(3 * (a // 3) + (a + t) % 3 if a < 24 else a for a in group))


def order_three_rows():
    columns = {}
    rows, placements = [], []

    def column(key):
        return columns.setdefault(key, len(columns))

    def pair_key(pair):
        return min(rotate(pair, t) for t in range(3))

    for pair in combinations(range(26), 2):
        column(('pair', pair_key(pair)))
    mates = tuple(3 * ((a // 3) ^ 1) + a % 3 if a < 24 else 49 - a for a in range(26))
    for week, period in enumerate((1, 1, 1, 3, 3)):
        def seat(a):
            return 3 * (a // 3) if period == 1 and a < 24 else a

        def translates(group):
            return sorted({(t % period, rotate(group, t)) for t in range(3)})

        for a in range(26):
            column((week, seat(a)))
        pair = (24, 25) if week == 0 else (6 * (week - 1), 6 * (week - 1) + 3)
        occupied = {a for t, g in translates(pair) if t == 0 for a in g}
        for g in chain([pair], combinations(range(26), 4)):
            if len(g) == 4 and (occupied.intersection(g) or any(mates[a] in g for a in g)):
                continue
            orbit = translates(g)
            first_week = [group for t, group in orbit if t == 0]
            if first_week[0] != g:
                continue
            people = [a for group in first_week for a in group]
            edges = [e for _, group in orbit for e in combinations(group, 2)]
            if len(set(people)) != len(people) or len(set(edges)) != len(edges):
                continue
            entries = {column((week, seat(a))) for a in people}
            entries.update(column(('pair', pair_key(e))) for e in edges)
            rows.append(entries)
            placements.append((week, orbit))
    return len(columns), rows, placements


def involutions():
    for sign, short, long, a, b, c, d, swap_fixed in product((1, -1), *[(0, 1)] * 7):
        # Conjugate by exchanging the two triples in a pair of triples,
        # or by exchanging the two pairs of triples of the same week type.
        if (short and (a or b)) or (not short and a > b):
            continue
        if (long and (c or d)) or (not long and c > d):
            continue
        flips = (a, b, c, d)
        mapping = []
        for player in range(24):
            triple, position = divmod(player, 3)
            pair, side = divmod(triple, 2)
            target_pair = pair ^ (short if pair < 2 else long)
            mapping.append(3 * (2 * target_pair + (side ^ flips[pair])) + sign * position % 3)
        mapping.extend((24 + swap_fixed, 25 - swap_fixed))
        fixed = sum(i == j for i, j in enumerate(mapping))
        moved_weeks = 2 * short + (6 if long else 4 if sign == -1 else 0)
        movers = 26 - fixed
        if fixed == 26 or fixed % 2:
            continue
        if moved_weeks and (3 * fixed > movers or (fixed and 3 * moved_weeks > movers)):
            continue
        if fixed * (movers - 3 * moved_weeks) > 2 * movers:
            continue
        yield sign, short, long, mapping


def main():
    assert exact_cover(3, [{0, 1}, {1, 2}, {2}]) is not None
    assert exact_cover(3, [{0, 1}, {1, 2}]) is None
    ncolumns, rows, placements = order_three_rows()
    lookup = {(week, t, group): j for j, (week, orbit) in enumerate(placements)
              for t, group in orbit}
    results = Counter()
    for sign, short, long, mapping in involutions():
        def image(j):
            week, orbit = placements[j]
            t, group = orbit[0]
            target = [0, 1 + short, 2 - short, 3 + long, 4 - long][week]
            return lookup[target, (sign * t) % 3, tuple(sorted(mapping[a] for a in group))]

        choices, originals = [], []
        for j, row in enumerate(rows):
            other = image(j)
            assert image(other) == j
            if other < j or (other != j and row & rows[other]):
                continue
            choices.append(row | rows[other])
            originals.append({j, other})
        solution = exact_cover(ncolumns, choices)
        results['cyclic' if sign == 1 else 'dihedral', solution is not None] += 1
        if solution is not None:
            print('Witness placements:', [placements[j] for i in solution for j in originals[i]])
    print('Normal forms by group and existence:', sorted(results.items()))


if __name__ == '__main__':
    main()
