"""Bound local 0/4/8 repairs using GLPK and verify its certificates with integers."""
import argparse
from array import array
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from check_33_three_week_repairs import DRAW, PLAYERS


def scorings(group):
    edges = frozenset(combinations(group, 2))
    yield edges
    if len(group) == 4:
        for e in sorted(edges):
            yield edges - {e}
        for partner in group[1:]:
            other_pair = tuple(p for p in group if p not in (group[0], partner))
            yield edges - {(group[0], partner), other_pair}


def fixed_scorings(groups):
    options = [list(scorings(g)) for g in groups]
    while True:
        forced = [frozenset.intersection(*choices) for choices in options]
        updated = []
        for i, choices in enumerate(options):
            elsewhere = frozenset.union(frozenset(), *(f for j, f in enumerate(forced) if j != i))
            choices = [edges for edges in choices if not edges & elsewhere]
            if not choices:
                return None
            updated.append(choices)
        if options == updated:
            return options, frozenset.union(frozenset(), *forced)
        options = updated


def equations(weeks, released):
    fixed = [g for t, week in enumerate(weeks) if t not in released for g in week]
    assert all(len(g) in (3, 4) for g in fixed)
    result = fixed_scorings(fixed)
    if result is None:
        return None
    options, compulsory = result
    pairs = set(combinations(PLAYERS, 2))
    missing = pairs.difference(e for choices in options for edges in choices for e in edges)
    needed = {p: {e for e in missing if p in e} for p in PLAYERS}
    future = 3 * (len(released) - 1)

    # Each column is a possible scored group. Rows list the columns that
    # contribute one unit to a fixed lane, a match, a player's mix, or the trio count.
    rows = defaultdict(lambda: array('I'))
    target = {}
    for i in range(len(fixed)):
        target['fixed', i] = 1
    for a, b in sorted(pairs):
        target['match', a, b] = 1
    for p in PLAYERS:
        target['nights', p, 2] = 4
        target['nights', p, 3] = 8
    target['free trios'] = 3 * len(released)
    column = 0

    def add(group, edges, lane=None):
        nonlocal column
        column += 1
        if lane is not None:
            rows['fixed', lane].append(column)
        elif len(group) == 3:
            rows['free trios'].append(column)
        for a, b in edges:
            rows['match', a, b].append(column)
        for p in group:
            degree = sum(p in edge for edge in edges)
            rows['nights', p, degree].append(column)

    for i, (g, choices) in enumerate(zip(fixed, options)):
        for edges in choices:
            add(g, edges, i)
    for size in (3, 4):
        for g in combinations(PLAYERS, size):
            if any(len(needed[p]) > future + size - 1 for p in g):
                continue
            for edges in scorings(g):
                if not edges & compulsory and all(len(needed[p] - edges) <= future for p in g):
                    add(g, edges)

    return [(rows[k], b) for k, b in target.items()], column


def certify(equations, columns):
    # Allow a positive or negative deviation on each equality. If the minimum
    # total deviation is positive, the dual prices can certify infeasibility.
    with TemporaryDirectory() as tmp:
        model = Path(tmp) / 'model.lp'
        solution = Path(tmp) / 'solution.txt'
        with model.open('w') as f:
            f.write('Minimize\n ' + ' + '.join(f'p{i} + n{i}' for i in range(len(equations))))
            f.write('\nSubject To\n')
            for i, (row, rhs) in enumerate(equations):
                terms = ' + '.join(f'x{j}' for j in row)
                f.write(f'p{i} - n{i} + {terms} = {rhs}\n')
            f.write('End\n')
        subprocess.run(['glpsol', '--lp', str(model), '--write', str(solution)],
                       stdout=subprocess.DEVNULL, check=True)
        lines = solution.read_text().splitlines()
    weights = {int(v[1]) - 1: round(float(v[-1]) * 1_000_000)
               for line in lines if (v := line.split()) and v[0] == 'i'}
    assert len(weights) == len(equations)
    totals = [0] * (columns + 1)
    for i, (row, _) in enumerate(equations):
        for j in row:
            totals[j] += weights[i]
    # Every column has at least one positive entry. Subtracting the maximum
    # positive column total from every row weight makes every column nonpositive.
    correction = max(totals)
    return sum((weights[i] - correction) * rhs
               for i, (_, rhs) in enumerate(equations)) > 0


def check(case):
    weeks, released = case
    system = equations(weeks, released)
    if system is None:
        return released, True
    rows, columns = system
    return released, any(not row and rhs for row, rhs in rows) or certify(rows, columns)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--weeks', type=int, choices=(4, 5), default=5)
    parser.add_argument('--jobs', type=int, default=1)
    args = parser.parse_args()
    weeks = [[tuple(sorted(g['group'])) for g in w] for w in json.loads(DRAW.read_text())['weeks']]
    required = {t for t, w in enumerate(weeks) if any(len(g) == 2 for g in w)}
    cases = [(weeks, ts) for ts in combinations(range(12), args.weeks) if required.issubset(ts)]
    count = 0
    with ProcessPoolExecutor(max_workers=args.jobs) as workers:
        for ts, certified in workers.map(check, cases):
            count += certified
            print(tuple(t + 1 for t in ts), 'excluded' if certified else 'unresolved', flush=True)
    print(f'{count} of {len(cases)} cases have verified exclusions.')


if __name__ == '__main__':
    main()
