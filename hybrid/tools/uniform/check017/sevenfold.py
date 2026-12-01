"""Enumerate every sevenfold 24-player 0/1/7 design, then check lane assignments.

Run with python3 hybrid/tools/uniform/check017/sevenfold.py (C++20 compiler required).
"""
from itertools import combinations, permutations, product
from pathlib import Path
import subprocess
import tempfile

from check import mask


def shift(player, step):
    return player if player >= 21 else 7 * (player // 7) + (player + step) % 7


def orbit(group):
    return tuple(sorted({tuple(sorted(shift(p, h) for p in group)) for h in range(7)}))


TRIOS = [(x, x + 7, x + 14) for x in range(7)] + [(21, 22, 23)]


def base_weeks():
    used = {pair for trio in TRIOS for pair in combinations(trio, 2)}
    pair_orbits = sorted({orbit(pair) for pair in combinations(range(24), 2) if pair not in used})
    assert len(pair_orbits) == 36 and all(len(o) == 7 for o in pair_orbits)
    bit = {pair: 1 << i for i, o in enumerate(pair_orbits) for pair in o}
    shifts = []
    keys = []
    for group in combinations(range(24), 4):
        o = orbit(group)
        if group != o[0]:
            continue
        pairs = [bit.get(pair, 0) for pair in combinations(group, 2)]
        if 0 in pairs or len(set(pairs)) != 6:
            continue
        keys.append(sum(pairs))
        shifts.append([sum(1 << p for p in g) for g in o])

    # Cover the 36 opponent-pair orbits with six block orbits. For each such
    # cover, independently shift the blocks to partition the 24 players.
    containing = [sum(1 << j for j, k in enumerate(keys) if k & (1 << i)) for i in range(36)]
    conflict = []
    for k in keys:
        others = 0
        for i in range(36):
            if k & (1 << i):
                others |= containing[i]
        conflict.append(others)

    def place(selected, taken, groups):
        if not selected:
            assert taken.bit_count() == 24
            yield groups
            return
        choices = shifts[selected[0]]
        # A common shift changes only which of the seven weeks is first.
        for g in choices if groups else choices[:1]:
            if not taken & g:
                yield from place(selected[1:], taken | g, groups + [g])

    def cover(left, allowed, selected):
        if not left:
            yield from place(selected, 0, [])
            return
        choices = min((c & allowed for i, c in enumerate(containing) if left & (1 << i)),
                      key=int.bit_count)
        while choices:
            b = choices & -choices
            j = b.bit_length() - 1
            yield from cover(left ^ keys[j], allowed & ~conflict[j], selected + [j])
            choices ^= b

    yield from cover((1 << 36) - 1, (1 << len(keys)) - 1, [])


def canonical(base):
    # Each fixed player is in a separate foursome. Omitting its name and
    # keeping the three finite members allows arbitrary fixed-player relabellings.
    groups = [[p for p in range(21) if g & (1 << p)] for g in base]
    def image(multiplier, offset, layers):
        return tuple(sorted(tuple(sorted(7 * layers[p // 7] + (multiplier * p + offset) % 7
                                         for p in g)) for g in groups))
    return min(image(u, h, rows) for u, h, rows in product(range(1, 7), range(7), permutations(range(3))))


def main():
    bases = list(base_weeks())
    reps = sorted(set(map(canonical, bases)))
    print(f'{len(bases)} base weeks modulo common shifts; {len(reps)} representatives.', flush=True)
    here = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / 'lanes'
        subprocess.run(['c++', '-std=c++20', '-O3', str(here / 'check.cpp'), '-o', str(exe)], check=True)
        # Twelve-player feasible targets in canonical representative order.
        # The C++ checker must find lane assignments for these before testing 13.
        controls = [[4, 5, 9, 11, 14, 15, 17, 18, 19, 22, 23, 24],
                    [1, 2, 3, 5, 6, 7, 9, 13, 14, 15, 16, 17]]
        assert len(reps) == len(controls)
        for rep, control in zip(reps, controls):
            fixed = iter((21, 22, 23))
            base = [g + (next(fixed),) if len(g) == 3 else g for g in rep]
            weeks = [[[1 + shift(p, h) for p in g] for g in base] for h in range(7)]
            trios = [[p + 1 for p in g] for g in TRIOS]
            pairs = [pair for week in [*weeks, trios] for g in week for pair in combinations(sorted(g), 2)]
            assert len(set(pairs)) == len(pairs) == 276
            assert all(sorted(p for g in week for p in g) == list(range(1, 25)) for week in weeks)
            numbers = [mask(g) for week in weeks for g in week] + [mask(g) for g in trios] + [mask(control)]
            subprocess.run([str(exe)], input=' '.join(map(str, numbers)), text=True, check=True)


if __name__ == '__main__':
    main()
