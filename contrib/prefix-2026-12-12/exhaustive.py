"""Search all lane assignments for the oil weeks and a new design."""
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from search import HERE, WEEKS, assign, order, stats, write


def revised():
    # Translate each starter five times within the four rows of five.
    starters = [
        [[1, 6, 11, 16], [2, 5, 8, 9], [12, 15, 18, 19], [7, 10, 13, 14], [3, 4, 17, 20]],
        [[7, 10, 19, 20], [3, 4, 18, 16], [2, 5, 14, 15], [1, 6, 12, 17], [8, 9, 13, 11]],
        [[2, 5, 10, 6], [9, 7, 18, 19], [1, 8, 13, 16], [15, 11, 17, 20], [3, 4, 14, 12]],
    ]

    def translate(p, t):
        row, column = divmod(p - 1, 5)
        return 5 * row + (column + t) % 5 + 1

    weeks = [[[translate(p, t) for p in g] for g in starter]
             for starter in starters for t in range(5)]
    # Four transversal weeks use the nonzero slopes modulo five.
    for slope in range(1, 5):
        weeks.append([[5 * r + (x + slope * r) % 5 + 1 for r in range(4)]
                      for x in range(5)])
    return weeks


def partitions(left, options):
    # Picking the least uncovered element avoids counting reorderings.
    if not left:
        yield ()
        return
    first = min(left)
    for part in options:
        if first in part and part <= left:
            for rest in partitions(left - part, options):
                yield (part,) + rest


def resolutions(design):
    groups = frozenset(frozenset(g) for w in design for g in w)
    assert len(groups) == 95
    weeks = [frozenset(w) for w in partitions(set(range(1, 21)), groups)]
    return len(weeks), sum(1 for _ in partitions(groups, weeks))


def exact_lanes(program, weeks):
    masks = [sum(1 << (p - 1) for p in g) for w in weeks for g in w]
    result = subprocess.run([program], input=' '.join(map(str, masks)), text=True,
                            capture_output=True, check=True)
    for line in result.stdout.splitlines():
        lanes = line.split()
        yield [[w[int(lane[i])] for lane in lanes] for i, w in enumerate(weeks)]


def main():
    best = None
    total = 0
    with TemporaryDirectory() as tmp:
        program = Path(tmp) / 'lanes'
        subprocess.run(['c++', '-std=c++17', '-O3', HERE / 'lanes.cpp', '-o', program],
                       check=True)
        for i, design in enumerate((WEEKS, revised())):
            original = i == 0
            possible, count = resolutions(design)
            assert count == 1
            print("Possible weeks and resolutions:", possible, count)
            candidates = list(exact_lanes(program, design))
            total += len(candidates)
            scores = []
            for j, weeks in enumerate(candidates):
                metrics = stats(weeks, 20, 4)
                assert metrics['lane_off'] == 0 and metrics['meet'] == [3]
                if order(weeks, 2, 0) is not None:
                    raise RuntimeError(f'Both gaps at most two in design {i}, assignment {j}')
                score = order(weeks, 3, 5)
                if score is None:
                    continue
                scores.append(score[:3])
                if best is None or score < best:
                    best = score
                    winner = [weeks[k] for k in score[-1]]
            expected = (100, 21, (7, 39, 9)) if original else (137, 60, (7, 25, 8))
            assert (len(candidates), len(scores), min(scores)) == expected
            print(i, 'oil' if original else 'variant', len(candidates), 'assignments,',
                  len(scores), 'feasible, best', min(scores, default=None), flush=True)
    print(total, 'assignments, overall best', best)
    write(HERE, 'v20_revised', assign(winner, 4), 20, 4, 1,
          'Three translated starters and four transversal weeks, exhaustive lane covers and week orders (exhaustive.py).',
          '# 20 bowlers in fours, 19 weeks. Each couple meets three times.\n'
          '# Opponent spread at most 2 and lane gap at most 3 after every week.\n')


if __name__ == '__main__':
    main()
