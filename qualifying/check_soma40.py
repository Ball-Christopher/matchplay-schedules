"""Check whether an eleven-block draw can retain eight blocks of the SOMA(4,10)."""
import json
from itertools import combinations
from pathlib import Path


def meetings(block):
    return {p for group in block for p in combinations(sorted(group), 2)}


def partitions(remaining, groups):
    if not remaining:
        yield []
        return
    # Branch on one bowler so each unordered partition occurs exactly once.
    player = min(remaining, key=lambda p: sum(p in group for group in groups))
    for group in groups:
        if player in group:
            rest = remaining.difference(group)
            compatible = [g for g in groups if rest.issuperset(g)]
            for tail in partitions(rest, compatible):
                yield [group, *tail]


def main():
    library = json.loads(Path(__file__).with_name('schemes.json').read_text())
    draw = next(s['draw'] for s in library['schemes'] if s['id'] == 'M10_K4_B10')
    players = set(range(1, 41))
    all_groups = list(combinations(sorted(players), 4))
    used = [meetings(block) for block in draw]
    met = set.union(*used)
    if any(met.isdisjoint(combinations(g, 2)) for g in all_groups):
        raise ValueError('A clash-free foursome can be added to the ten blocks')

    for omitted in combinations(range(10), 2):
        met = set.union(*(pairs for i, pairs in enumerate(used) if i not in omitted))
        eligible = [g for g in all_groups if met.isdisjoint(combinations(g, 2))]
        rows = [meetings(row) for row in partitions(players, eligible)]
        # An extension needs three partitions with pairwise disjoint meeting sets.
        later = [{j for j in range(i + 1, len(rows)) if row.isdisjoint(rows[j])}
                 for i, row in enumerate(rows)]
        if not any(later):
            raise ValueError('Could not recover the two omitted blocks')
        if any(neighbours & later[j] for neighbours in later for j in neighbours):
            raise ValueError(f'Three compatible blocks found after removing {omitted}')
    print('None of the 45 choices of eight retained blocks admits three more clash-free blocks.')


if __name__ == '__main__':
    main()
