"""Can two rotating seats improve the common-mix 522-pair draw from the 36 covering?"""
from collections import Counter
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path

PARENT = Path(__file__).resolve().parent / 'draws/v36_12w_0-1-11.json'
TARGET = 523
FIRST, SECOND = 37, 38


def mask(players):
    return sum(1 << p for p in players)


def rotate(p):
    return 9 * ((p - 1) // 9) + p % 9 + 1


def weekly_choices(row):
    vacancies = [i for i, group in enumerate(row) if len(group) < 4]
    options = []
    for a, b in combinations_with_replacement(vacancies, 2):
        sizes = [len(g) + (i == a) + (i == b) for i, g in enumerate(row)]
        if min(sizes) < 3 or max(sizes) > 4:
            continue
        anchored_trios = mask(p for i, g in enumerate(row) if sizes[i] == 3 for p in g)
        for i, j in ((a, b), (b, a)) if a != b else ((a, b),):
            trios = anchored_trios
            if sizes[i] == 3:
                trios |= 1 << FIRST
            if sizes[j] == 3:
                trios |= 1 << SECOND
            options.append((i, j, trios))
    return options


def paths(rows, choices, fixed_mask, allowed_misses):
    """Place one bowler and require enough distinct anchored opponents and at most four trios."""
    order = sorted(range(12), key=lambda t: len(choices[t]))
    slots = []
    for t in order:
        slots.append([(j, mask(rows[t][j]), in_trio) for j, in_trio in choices[t]])
    available = [0] * 13
    capacity = [0] * 13
    for i in reversed(range(12)):
        if not slots[i]:
            return
        available[i] = available[i + 1]
        for _, opponents, _ in slots[i]:
            available[i] |= opponents
        capacity[i] = capacity[i + 1] + max(m.bit_count() for _, m, _ in slots[i])
    path = [0] * 12

    def visit(i, missing, trios):
        if trios > 4 or (missing & ~available[i]).bit_count() > allowed_misses:
            return
        if missing.bit_count() > capacity[i] + allowed_misses:
            return
        if i == 12:
            yield tuple(path), missing.bit_count()
            return
        for j, opponents, in_trio in slots[i]:
            path[order[i]] = j
            yield from visit(i + 1, missing & ~opponents, trios + in_trio)

    yield from visit(0, fixed_mask, 0)


def placements(rows, options, fixed_mask):
    limit = 528 - TARGET
    # One of the two bowlers misses at most floor(limit / 2) anchored opponents.
    first = [[(a, all(trios & (1 << FIRST) for i, _, trios in opts if i == a))
              for a in sorted({i for i, _, _ in opts})] for opts in options]
    for a, missed_a in paths(rows, first, fixed_mask, limit // 2):
        second = [[(j, bool(trios & (1 << SECOND))) for i, j, trios in opts if i == a[t]]
                  for t, opts in enumerate(options)]
        for b, missed_b in paths(rows, second, fixed_mask, limit - missed_a):
            if missed_b < missed_a or (missed_a == missed_b and b < a):
                continue
            if missed_a + missed_b + int(all(i != j for i, j in zip(a, b))) > limit:
                continue
            counts = Counter()
            for opts, i, j in zip(options, a, b):
                trios = next(m for x, y, m in opts if x == i and y == j)
                while trios:
                    bit = trios & -trios
                    counts[bit] += 1
                    trios ^= bit
            if max(counts.values()) <= 4:
                yield a, b


def can_repeat(need, extra):
    """Select repeated encounters with exactly the degrees of the missing matches."""
    player = next((p for p, n in need.items() if n), None)
    if player is None:
        return True
    for pair, capacity in extra.items():
        a, b = pair
        if capacity and player in pair and need[a] and need[b]:
            extra[pair] -= 1
            need[a] -= 1
            need[b] -= 1
            fits = can_repeat(need, extra)
            need[a] += 1
            need[b] += 1
            extra[pair] += 1
            if fits:
                return True
    return False


def score_bound(counts, pairs):
    absent = pairs - counts.keys()
    need = Counter(p for e in absent for p in e)
    extra = {e: n - 1 for e, n in counts.items() if n > 1}
    if can_repeat(need, extra):
        return True
    # In this covering every surviving placement misses at least four pairs.
    assert len(absent) >= 4
    if len(absent) == 4:
        eligible = {p for e in extra for p in e}
        for a, b in combinations(sorted(eligible), 2):
            if (a, b) in absent:
                continue
            capacity = extra.get((a, b), 0)
            extra[a, b] = 0
            need[a] += 1
            need[b] += 1
            fits = can_repeat(need, extra)
            need[a] -= 1
            need[b] -= 1
            extra[a, b] = capacity
            if fits:
                return True
    return False


def main():
    parent = [[tuple(sorted(g['group'])) for g in row] for row in json.loads(PARENT.read_text())['weeks']]
    classes = {frozenset(w) for w in parent}
    assert {frozenset(tuple(sorted(rotate(p) for p in g)) for g in w) for w in parent} == classes
    roster = set(range(1, 37))
    assert set(combinations(sorted(roster), 2)) == {e for w in parent for g in w for e in combinations(g, 2)}
    visited = set()
    layouts = Counter()
    surviving = 0
    for removed in combinations(sorted(roster), 5):
        if removed in visited:
            continue
        orbit = set()
        current = removed
        while current not in orbit:
            orbit.add(current)
            current = tuple(sorted(rotate(p) for p in current))
        visited.update(orbit)
        fixed = roster.difference(removed)
        rows = [[tuple(p for p in g if p in fixed) for g in row] for row in parent]
        minimum = [sum(max(0, 3 - len(g)) for g in row) for row in rows]
        if max(minimum) > 2 or sum(minimum) > 8:
            continue
        options = [weekly_choices(row) for row in rows]
        fixed_pairs = Counter(e for row in rows for g in row for e in combinations(g, 2))
        all_pairs = set(combinations(sorted(fixed | {FIRST, SECOND}), 2))
        for a, b in placements(rows, options, mask(fixed)):
            counts = fixed_pairs.copy()
            for row, i, j in zip(rows, a, b):
                counts.update((p, FIRST) for p in row[i])
                counts.update((p, SECOND) for p in row[j])
                if i == j:
                    counts[FIRST, SECOND] += 1
            layouts[528 - len(counts)] += len(orbit)
            if score_bound(counts, all_pairs):
                surviving += len(orbit)
    print(f'{len(visited)} deletions. Layouts by physically missing pairs: {dict(sorted(layouts.items()))}')
    print(f'{surviving} layouts pass the match-count bound for {TARGET} distinct pairs.')
    assert len(visited) == 376992 and not surviving


if __name__ == '__main__':
    main()
