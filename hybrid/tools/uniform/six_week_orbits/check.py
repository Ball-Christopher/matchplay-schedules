"""Test whether a group of order six can generate six fours weeks of either 24-bowler hybrid.

Usage: python3 hybrid/tools/uniform/six_week_orbits/check.py
Requires Python 3 and a C++20 compiler.
"""
import itertools
import subprocess
import tempfile
from pathlib import Path


def point_actions():
    # Transitive actions are coset actions. Both groups have one type on
    # each of 1, 2, 3 and 6 points (up to equivalence).
    perms = list(itertools.permutations(range(3)))
    for name in ('C6', 'S3'):
        for sixes, threes, twos in itertools.product(range(5), range(9), range(13)):
            ones = 24 - 6 * sixes - 3 * threes - 2 * twos
            if ones < 0:
                continue
            sizes = [1] * ones + [2] * twos + [3] * threes + [6] * sixes
            actions = []
            for h, perm in enumerate(perms):
                row = []
                for size in sizes:
                    offset = len(row)
                    if name == 'C6':
                        action = [(i + h) % size for i in range(size)]
                    elif size == 1:
                        action = [0]
                    elif size == 2:
                        parity = sum(perm[i] > perm[j] for i, j in itertools.combinations(range(3), 2)) % 2
                        action = [parity, 1 - parity]
                    elif size == 3:
                        action = perm
                    else:
                        action = [perms.index(tuple(perm[i] for i in q)) for q in perms]
                    row.extend(offset + x for x in action)
                actions.append(row)
            # Fixed players can meet one another only outside the six
            # developed weeks. Six such players cannot complete either mix.
            if all(sum(i == p for i, p in enumerate(row)) < 6 for row in actions[1:]):
                yield name, sizes, actions


def bitmask(points):
    return sum(1 << p for p in points)


def instance(actions):
    pair_key = {}
    for pair in itertools.combinations(range(24), 2):
        orbit = {tuple(sorted(action[p] for p in pair)) for action in actions}
        if len(orbit) == 6 and pair == min(orbit):
            key = len(pair_key) // 6
            pair_key.update((e, key) for e in orbit)
    assert len(pair_key) // 6 <= 64

    groups = []
    for group in itertools.combinations(range(24), 4):
        keys = {pair_key.get(pair) for pair in itertools.combinations(group, 2)}
        if None not in keys and len(keys) == 6:
            groups.append((bitmask(group), bitmask(keys)))
    return groups


def check_control(actions, base):
    # Count actual meetings in the positive control, independently of orbit keys.
    meetings = set()
    for action in actions:
        seen = set()
        for mask in base:
            group = sorted(action[p] for p in range(24) if mask & (1 << p))
            assert len(group) == 4 and seen.isdisjoint(group)
            seen.update(group)
            for pair in itertools.combinations(group, 2):
                assert pair not in meetings
                meetings.add(pair)
    assert len(meetings) == 6 * len(base) * 6


def main():
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / 'pack'
        subprocess.run(['c++', '-O3', '-std=c++20', str(Path(__file__).with_name('pack.cpp')),
                        '-o', str(exe)], check=True)
        for name, sizes, actions in point_actions():
            groups = instance(actions)
            lines = [f'{points} {keys}' for points, keys in groups]
            result = subprocess.run([str(exe)], input='\n'.join(lines), text=True,
                                    capture_output=True, check=True)
            base = list(map(int, result.stdout.split()))
            check_control(actions, base)
            if len(base) == 6:
                raise SystemExit(f'{name}: full base week found: {base}')
            if sizes == [6] * 4:
                assert len(base) == 5
            print(f'{name} with player orbits {sizes}: {len(groups)} candidate foursomes, no full week.', flush=True)


if __name__ == '__main__':
    main()
