"""Check the lane optimum and hybrid completions of the published 24-bowler groups."""
from collections import Counter
from itertools import combinations
import json
import subprocess
import tempfile
from pathlib import Path


def mask(group):
    return sum(1 << (p - 1) for p in group)


def check_four_repeats(path):
    draw = json.loads(path.read_text())
    players = range(1, 25)
    couples = set(combinations(players, 2))
    counts = Counter()
    sizes = [4] * 6 + [3, 3, 2]
    assert len(draw['weeks']) == len(sizes)
    for week, (size, row) in enumerate(zip(sizes, draw['weeks']), 1):
        groups = [g for entry in row if entry
                  for g in (entry['wrapped'] if isinstance(entry, dict) else [entry])]
        assert sorted(p for g in groups for p in g) == list(players)
        assert all(len(g) == size for g in groups)
        if week == 8:
            assert len(counts) == 240
            unmet = couples - counts.keys()
            triangles = [t for t in combinations(players, 3)
                         if all(e in unmet for e in combinations(t, 2))]
            assert len({p for t in triangles for p in t}) == 12
        counts.update(pair for group in groups for pair in combinations(sorted(group), 2))
    misses = sorted(couples - counts.keys())
    repeats = sorted(pair for pair, n in counts.items() if n == 2)
    assert len(misses) == len(repeats) == 4 and max(counts.values()) == 2
    assert misses == list(map(tuple, draw['missing_couples']))
    assert repeats == list(map(tuple, draw['repeated_couples']))
    print('1/2/6 draw covers 272 couples; four repeats are optimal for its first seven weeks.')


def main():
    here = Path(__file__).resolve().parent
    check_four_repeats(here / 'v24_1-2-6_four_repeats.json')
    weeks = json.loads((here.parents[2] / 'files/v24_0-1-7.json').read_text())['weeks']
    groups = [[frozenset(g) for g in week if g] for week in weeks]
    trios, = [w for w in groups if all(len(g) == 3 for g in w)]
    fours = [w for w in groups if all(len(g) == 4 for g in w)]
    assert len(trios) == 8 and len(fours) == 7 and all(len(w) == 6 for w in fours)
    partition = {frozenset(w) for w in groups}

    # The C++ search skips translated copies of a target set. Check that the
    # simultaneous shift on 1..7, 8..14 and 15..21 preserves the input design.
    def shift(p):
        return p if p > 21 else p + 1 if p % 7 else p - 6

    assert {frozenset(frozenset(map(shift, g)) for g in w) for w in groups} == partition
    visits = [set() for _ in range(25)]
    for week in weeks:
        for lane, group in enumerate(week):
            for player in group or []:
                visits[player].add(lane)
    exact = [p for p in range(1, 25) if len(visits[p]) == 8]
    assert len(exact) == 12
    numbers = [mask(g) for w in fours for g in w] + [mask(g) for g in trios] + [mask(exact)]
    with tempfile.TemporaryDirectory() as tmp:
        for source in ('check', 'completions'):
            exe = Path(tmp) / source
            subprocess.run(['c++', '-O3', '-std=c++20', str(here / f'{source}.cpp'), '-o', str(exe)], check=True)
            subprocess.run([str(exe)], input=' '.join(map(str, numbers)), text=True, check=True)


if __name__ == '__main__':
    main()
