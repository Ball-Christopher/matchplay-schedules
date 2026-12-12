"""Can three regrouped weeks preserve every encounter with at most four doubles bowlers?"""
from itertools import combinations
import json
from pathlib import Path


DRAW = Path(__file__).resolve().parents[2] / 'contrib/asymmetric-2026-12-03/v33_12w_9lanes_parent_individual.json'
PLAYERS = range(1, 34)
ROSTER = sum(1 << p for p in PLAYERS)
PAIRS = set(combinations(PLAYERS, 2))


def mask(players):
    return sum(1 << p for p in players)


def supported_groups(candidates, neighbours):
    """In three weeks, the other two groups must cover all remaining neighbours."""
    while candidates:
        rejected = set()
        for player, required in neighbours.items():
            incident = [(i, members & required) for i, (_, members, _) in enumerate(candidates)
                        if members & (1 << player)]
            parts = {neighbours_met for _, neighbours_met in incident}
            possible = {a | b for a in parts for b in parts}
            for p in PLAYERS:
                bit = 1 << p
                if required & bit:
                    possible.update([m ^ bit for m in possible if m & bit])
            rejected.update(i for i, met in incident if (required ^ met) not in possible)
        if not rejected:
            break
        candidates = [group for i, group in enumerate(candidates) if i not in rejected]
    return candidates


def can_repair(weeks, released, groups, maximum_doubles=4):
    fixed = [g for i, w in enumerate(weeks) if i not in released for g in w]
    doubles = mask({p for g in fixed if len(g) == 2 for p in g})
    if doubles.bit_count() > maximum_doubles:
        return False
    missing = sorted(PAIRS - {e for g in fixed for e in combinations(g, 2)})
    edge_bits = {e: 1 << j for j, e in enumerate(missing)}
    neighbours = {p: mask(q for a, b in missing if p in (a, b)
                          for q in (a, b) if q != p) for p in PLAYERS}
    minimum = {p: m.bit_count() - 6 for p, m in neighbours.items()}
    candidates = [(g, m, sum(edge_bits.get(e, 0) for e in combinations(g, 2))) for g, m in groups
                  if (len(g) != 2 or (doubles | m).bit_count() <= maximum_doubles)
                  and all((m & neighbours[p]).bit_count() >= minimum[p] for p in g)]
    candidates = supported_groups(candidates, neighbours)
    incident = {p: [g for g in candidates if p in g[0]] for p in PLAYERS}
    rows = set()

    def form_week(left, slots, covered, forced):
        if not left:
            if slots == 0:
                rows.add((covered, forced))
            return
        if left.bit_count() > 4 * slots:
            return
        options = min(([g for g in incident[p] if left & g[1] == g[1]]
                       for p in PLAYERS if left & (1 << p)), key=len)
        for group, members, edges in options:
            new_forced = forced | members if len(group) == 2 else forced
            if new_forced.bit_count() <= maximum_doubles:
                form_week(left ^ members, slots - 1, covered | edges, new_forced)

    form_week(ROSTER, 9, 0, doubles)
    by_edge = [[row for row in rows if row[0] & (1 << j)] for j in range(len(missing))]

    def cover(left, forced, slots):
        if not left:
            return True
        if not slots:
            return False
        options = min((rows for j, rows in enumerate(by_edge) if left & (1 << j)), key=len)
        return any((forced | used).bit_count() <= maximum_doubles and cover(left & ~edges, forced | used, slots - 1)
                   for edges, used in options)

    return cover((1 << len(missing)) - 1, doubles, 3)


def main():
    groups = [(g, mask(g)) for size in (2, 3, 4) for g in combinations(PLAYERS, size)]
    for path in (DRAW, DRAW.with_name('v33_12w_9lanes_mobile_4off.json')):
        weeks = [[tuple(sorted(g['group'])) for g in w] for w in json.loads(path.read_text())['weeks']]
        if path == DRAW:
            assert can_repair(weeks, (0, 6, 9), groups, maximum_doubles=5)
        found = [ts for ts in combinations(range(12), 3) if can_repair(weeks, ts, groups)]
        print(f'{path.name}: {len(found)} of 220 three-week choices permit the repair.')
        assert not found


if __name__ == '__main__':
    main()
