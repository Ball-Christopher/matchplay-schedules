"""Check whether the candidate 12-bowler groupings admit distinct ordered follows.

Run with python3 qualifying/check_follow12.py. Requires z3-solver.
"""
import json
from collections import defaultdict
from itertools import permutations
from pathlib import Path

import z3


HERE = Path(__file__).resolve().parent


def distinct_follows(blocks):
    solver = z3.Solver()
    uses = defaultdict(list)
    for block in blocks:
        for group in block:
            # The starting seat only rotates a cycle. Fix its first bowler
            # and keep both directions, since follows are ordered.
            choices = []
            for tail in permutations(group[1:]):
                cycle = (group[0], *tail)
                choice = z3.FreshBool()
                choices.append((choice, 1))
                for edge in zip(cycle, cycle[1:] + cycle[:1]):
                    uses[edge].append((choice, 1))
            solver.add(z3.PbEq(choices, 1))
    for choices in uses.values():
        solver.add(z3.PbLe(choices, 1))
    return solver.check()


def candidates():
    schemes = json.loads((HERE / 'schemes.json').read_text())['schemes']
    published = next(s for s in schemes if s['id'] == 'M3_K4_B10')
    yield 'published draw', published['draw']

    archive = HERE.parent / 'contrib/astra-2026-11-24/results/designs12.json'
    for i, design in enumerate(json.loads(archive.read_text()), 1):
        # The archive uses one character per player, including T and E.
        for j in range(len(design)):
            yield f'design {i} without block {j + 1}', design[:j] + design[j + 1:]


if __name__ == '__main__':
    count = 0
    for name, blocks in candidates():
        result = distinct_follows(blocks)
        if result != z3.unsat:
            raise SystemExit(f'{name}: {result}')
        count += 1
    print(f'All {count} candidate groupings force a repeated ordered follow.')
