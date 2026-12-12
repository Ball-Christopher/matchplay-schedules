"""Check all prime-order symmetries still possible for the two 24-player targets."""

import subprocess
from itertools import combinations, permutations, product
from tempfile import TemporaryDirectory

from boards import SIX, build, fixed_board


def swap_masks():
    """Symmetric boards, up to simultaneous row and column permutation."""
    for fixed in (0, 2, 4, 6):
        seen = set()
        for edges in combinations(combinations(SIX, 2), (24 - fixed) // 2):
            if any(sum(i in e for e in edges) + (i < fixed) != 4 for i in SIX):
                continue
            if edges in seen:
                continue
            for p in permutations(SIX):
                if set(p[:fixed]) == set(range(fixed)):
                    seen.add(
                        tuple(sorted(tuple(sorted((p[i], p[j]))) for i, j in edges))
                    )
            loops = sum(1 << (7 * i) for i in range(fixed))
            yield loops + sum((1 << (6 * i + j)) + (1 << (6 * j + i)) for i, j in edges)


def start(cells, sigma):
    """Player permutation followed by the row week and column week."""
    assert len(cells) == 24
    assert all(sigma[sigma[i]] == i and sigma[i] != i for i in range(24))
    week_masks = [
        sum(1 << t for t, cell in enumerate(cells) if cell[side] == i)
        for side in (0, 1)
        for i in SIX
    ]
    assert all(g.bit_count() == 4 for g in week_masks)
    return " ".join(map(str, [*sigma, *week_masks]))


def actions(aut, order, free=False):
    """Representatives of prime-order permutations up to board conjugacy."""
    seen = set()
    identity = tuple(range(24))
    for g in aut:
        if g in seen or g == identity or (free and any(i == g[i] for i in identity)):
            continue
        power = g
        for _ in range(order - 1):
            power = tuple(g[i] for i in power)
        if power != identity:
            continue
        # Conjugating by a board automorphism just renames the players.
        for h in aut:
            sigma = [0] * 24
            for i in range(24):
                sigma[h[i]] = h[g[i]]
            seen.add(tuple(sigma))
        yield g


def both_fixed(cycles):
    cells, aut = fixed_board(cycles)
    for g in actions(aut, 2, free=True):
        yield start(cells, g)


def run(exe, data="", *args):
    return subprocess.run(
        [exe, *args], text=True, input=data, stdout=subprocess.PIPE, check=True
    ).stdout


def main():
    with TemporaryDirectory() as tmp:
        exes = {
            name: build(tmp, name) for name in ("triples", "swaps", "fixed", "check")
        }
        boards = list(swap_masks())
        assert len(boards) == 8
        # Without a fixed player the swapped pair is unique up to relabelling.
        cells = [
            (i, j) for i, j in product(SIX, repeat=2) if boards[0] >> (6 * i + j) & 1
        ]
        starts = [start(cells, [cells.index((j, i)) for i, j in cells])]
        for cycles in ((2, 2, 2), (3, 3), (4, 2), (6,)):
            starts.extend(both_fixed(cycles))
        assert len(starts) == 25
        fixed = run(exes["fixed"], "\n".join(starts))
        print("Four fixed weeks:", fixed, flush=True)
        assert fixed.startswith(
            "177470 starts, 177470 six-week packings, 40 seven-week packings, 40 "
        )
        for name, size, data, expected in [
            ("swaps", 4, "\n".join(map(str, boards)), (58401, 936, 3)),
            ("triples", 3, "", (232, 1464, 39)),
        ]:
            rows = run(exes[name], data)
            count, six, seven = expected
            assert len(rows.splitlines()) == count
            result = run(exes["check"], rows, str(size))
            print(name, result, flush=True)
            assert result.startswith(
                f"{count} starts, {six} six-week packings, {seven} seven-week packings, {seven} "
            )


if __name__ == "__main__":
    main()
