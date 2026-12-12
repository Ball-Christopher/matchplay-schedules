"""Try nine lanes for mix 0/4/8 after deleting a trio from the 36-bowler hybrid.

Keep all surviving foursomes fully scored, then release one for each roster.
Allow any new weeks and lanes.
Requires Python 3 and python-sat. Run from any directory.
"""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

from pysat.card import CardEnc, IDPool
from pysat.solvers import Solver


PARENT = Path(__file__).resolve().parents[1] / 'files/v36_0-1-11.json'


def edge(a, b):
    return tuple(sorted((a, b)))


def cycles(points, remaining):
    for group in combinations(points, 3):
        edges = frozenset(combinations(group, 2))
        if edges <= remaining:
            yield group, edges
    neighbours = {a: set() for a in points}
    for a, b in remaining:
        neighbours[a].add(b)
        neighbours[b].add(a)
    for a, c in combinations(points, 2):
        # Use the diagonal containing the smallest vertex to visit each cycle once.
        common = sorted(x for x in neighbours[a] & neighbours[c] if x > a)
        for b, d in combinations(common, 2):
            group = tuple(sorted((a, b, c, d)))
            yield group, frozenset((edge(a, b), edge(b, c), edge(c, d), edge(d, a)))


def decompositions(points, remaining, released=()):
    choices = list(cycles(points, remaining))
    squares = [i for i, (group, _) in enumerate(choices, 1) if len(group) == 4]
    high = {a: [] for a in released}
    for a, b in combinations(released, 2):
        common = [p for p in points if p not in (a, b)
                  and edge(a, p) in remaining and edge(b, p) in remaining]
        for c, d in combinations(common, 2):
            group = tuple(sorted((a, b, c, d)))
            edges = frozenset(combinations(group, 2)) - {edge(c, d)}
            choices.append((group, edges))
            for point in (a, b):
                high[point].append(len(choices))
    pool = IDPool(start_from=len(choices) + 1)
    with Solver(name='cadical195') as solver:
        for pair in sorted(remaining):
            options = [i for i, (_, edges) in enumerate(choices, 1) if pair in edges]
            solver.add_clause(options)
            solver.append_formula(CardEnc.atmost(options, 1, vpool=pool).clauses)
        for options in high.values():
            solver.add_clause(options)
            solver.append_formula(CardEnc.atmost(options, 1, vpool=pool).clauses)
        solver.append_formula(CardEnc.equals(squares, 5 if released else 6, vpool=pool).clauses)
        while solver.solve():
            model = set(solver.get_model())
            used = [i for i in range(1, len(choices) + 1) if i in model]
            yield [choices[i - 1][0] for i in used]
            solver.add_clause([-i for i in used])


def can_form_week(groups, points, required):
    masks = [sum(1 << a for a in g) for g in groups]
    incidence = {a: [i for i, g in enumerate(groups) if a in g] for a in points}

    def complete(left, threes, fours):
        if not left:
            return threes == fours == 0
        best = None
        for a in points:
            if left & (1 << a):
                options = [i for i in incidence[a] if masks[i] & left == masks[i]
                           and (threes if len(groups[i]) == 3 else fours)]
                if not options:
                    return False
                if best is None or len(options) < len(best):
                    best = options
        return any(complete(left ^ masks[i], threes - (len(groups[i]) == 3),
                            fours - (len(groups[i]) == 4)) for i in best)

    left = sum(1 << a for a in points) ^ masks[required]
    return complete(left, 3 - (len(groups[required]) == 3), 6 - (len(groups[required]) == 4))


def check(points, fours, remaining, released=()):
    tested = survivors = 0
    for low in decompositions(points, remaining, released):
        tested += 1
        blocks = low + fours
        order = sorted(range(len(blocks)), key=lambda i: (i >= len(low), -len(blocks[i])))
        if all(can_form_week(blocks, points, i) for i in order):
            survivors += 1
    return tested, survivors


def main():
    weeks = json.loads(PARENT.read_text())['weeks']
    roster = set(range(1, 37))
    totals = Counter()
    for removed in sorted(sorted(g) for g in weeks[-1] if g):
        points = sorted(roster.difference(removed))
        groups = [tuple(sorted(set(g).intersection(points))) for wk in weeks for g in wk if g]
        fours = [g for g in groups if len(g) == 4]
        assert len(fours) == 66 and all(sum(a in g for g in fours) == 8 for a in points)
        remaining = set(combinations(points, 2)).difference(e for g in fours for e in combinations(g, 2))
        tested, survivors = check(points, fours, remaining)
        totals.update(decompositions=tested, survivors=survivors)
        print(removed, tested, survivors)
        released_counts = Counter()
        # The parent construction rotates every roster triple simultaneously.
        # Check the symmetry on these actual blocks before using one representative.
        def rotate(block):
            return tuple(sorted(3 * ((a - 1) // 3) + a % 3 + 1 for a in block))
        assert {rotate(block) for block in fours} == set(fours)
        unseen = set(fours)
        while unseen:
            block = min(unseen)
            orbit = {block, rotate(block), rotate(rotate(block))}
            unseen.difference_update(orbit)
            tested, survivors = check(points, [g for g in fours if g != block],
                                      remaining | set(combinations(block, 2)), block)
            released_counts.update(decompositions=len(orbit) * tested,
                                   survivors=len(orbit) * survivors)
        print('Release one original foursome:', dict(released_counts))
    print(dict(totals))


if __name__ == '__main__':
    main()
