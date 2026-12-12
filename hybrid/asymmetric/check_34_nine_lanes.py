"""Check the 0/3/9 nine-lane target with the saved fully scored foursomes fixed.

Uses python-sat. The necessary conditions ignore week assignments.
"""
from itertools import combinations
import json
from pathlib import Path

from pysat.card import CardEnc, IDPool
from pysat.solvers import Solver
from check_33_nine_lanes import cycles


def main():
    path = Path(__file__).resolve().parent / 'draws/v34_12w_0-3-9.json'
    weeks = json.loads(path.read_text())['weeks']
    fixed = [group['group'] for week in weeks for group in week if len(group['scored']) == 6]
    points = range(1, 35)
    remaining = set(combinations(points, 2)).difference(
        e for g in fixed for e in combinations(sorted(g), 2))
    high = {a: 9 - sum(a in g for g in fixed) for a in points}
    choices = [(g, e, ()) for g, e in cycles(points, remaining)]
    for group in combinations(points, 4):
        edges = frozenset(combinations(group, 2))
        for missing in [None, *edges]:
            scored = edges if missing is None else edges - {missing}
            centres = tuple(a for a in group if missing is None or a not in missing)
            if scored <= remaining and all(high[a] > 0 for a in centres):
                choices.append((group, scored, centres))
    pool = IDPool(start_from=len(choices) + 1)
    with Solver(name='cadical195') as solver:
        def exactly(options, count):
            if len(options) < count:
                solver.add_clause([])
            else:
                solver.append_formula(CardEnc.equals(options, count, vpool=pool).clauses)
        for edge in remaining:
            exactly([i for i, (_, edges, _) in enumerate(choices, 1) if edge in edges], 1)
        for a in points:
            exactly([i for i, (_, _, centres) in enumerate(choices, 1) if a in centres], high[a])
        exactly([i for i, (g, _, _) in enumerate(choices, 1) if len(g) == 4], 84 - len(fixed))
        print('Retained full foursomes:', len(fixed))
        print('Feasible residual decomposition:', solver.solve())


if __name__ == '__main__':
    main()
