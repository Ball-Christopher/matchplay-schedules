"""Can these weekly groups be assigned to lanes with at most K bowlers off?

For seasons between one and two visits per lane, enumerate legal itineraries for
a single lane, then look for disjoint itineraries that use every weekly group.
"""
import argparse
import json
from collections import defaultdict
from itertools import combinations
from pathlib import Path


def itineraries(draw, budget):
    lanes = draw["lane_pairs"]
    weeks = draw["weeks"]
    if not lanes <= len(weeks) < 2 * lanes:
        raise ValueError("This checker assumes the lane target is one or two visits")
    full = (1 << draw["players"]) - 1
    groups = [
        [sum(1 << (p - 1) for p in entry["group"]) for entry in week]
        + [0] * (lanes - len(week))
        for week in weeks
    ]
    by_off = defaultdict(list)

    def visit(t, seen, twice, thrice, cells):
        if thrice.bit_count() > budget:
            return
        if (full ^ seen).bit_count() > 4 * (len(weeks) - t) + budget:
            return
        if t == len(weeks):
            off = (full ^ seen) | thrice
            if off.bit_count() <= budget:
                by_off[off].append(cells)
            return
        for i, g in enumerate(groups[t]):
            visit(t + 1, seen | g, twice | (seen & g), thrice | (twice & g),
                  cells | (1 << (t * lanes + i)))

    visit(0, 0, 0, 0, 0)
    return by_off


def can_partition(rows, cell_count):
    # A cell identifies one group in one week. Each cell needs exactly one lane.
    columns = [0] * cell_count
    for i, cells in enumerate(rows):
        while cells:
            bit = cells & -cells
            columns[bit.bit_length() - 1] |= 1 << i
            cells ^= bit
    if not all(columns):
        return False
    conflicts = []
    for cells in rows:
        conflict = 0
        while cells:
            bit = cells & -cells
            conflict |= columns[bit.bit_length() - 1]
            cells ^= bit
        conflicts.append(conflict)

    def search(needed, available):
        if not needed:
            return True
        choices = min((columns[k] & available for k in needed), key=int.bit_count)
        while choices:
            bit = choices & -choices
            i = bit.bit_length() - 1
            remaining = [k for k in needed if not (rows[i] >> k & 1)]
            if search(remaining, available & ~conflicts[i]):
                return True
            choices ^= bit
        return False

    return search(range(cell_count), (1 << len(rows)) - 1)


def feasible(draw, budget):
    by_off = itineraries(draw, budget)
    cells = len(draw["weeks"]) * draw["lane_pairs"]
    for ignored in combinations(range(draw["players"]), budget):
        rows = []
        for count in range(budget + 1):
            for subset in combinations(ignored, count):
                mask = sum(1 << p for p in subset)
                rows.extend(by_off.get(mask, ()))
        if can_partition(rows, cells):
            return True
    return False


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("draw", type=Path)
    parser.add_argument("--off", type=int, default=0)
    args = parser.parse_args()
    draw = json.loads(args.draw.read_text())
    if not 0 <= args.off <= draw["players"]:
        parser.error("--off must be between zero and the number of bowlers")
    result = feasible(draw, args.off)
    print(f"At most {args.off} bowlers off on these fixed groups: {result}")
