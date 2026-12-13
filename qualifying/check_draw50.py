"""Verify the seven- and eight-block draws and limits on a ninth block."""
import json
from itertools import combinations, permutations
from pathlib import Path

from build_schemes import relabel
from constructions import eight_blocks_50
from model import SCORE_FIELDS, evaluate
from optimum import bounds


def check_draws():
    draw = eight_blocks_50()
    schemes = json.loads(Path(__file__).with_name("schemes.json").read_text())["schemes"]
    # The published order (13 Dec 2026) moves blocks and pairs to cut walking,
    # and chooses new playing orders; the groups are those of the construction.
    walk = json.loads(Path(__file__).with_name("results").joinpath("walk/M10_K5_B8.json").read_text())["draw"]
    walk = [[[x - 1 for x in g] for g in block] for block in walk]
    assert sorted(sorted(map(sorted, b)) for b in walk) == sorted(sorted(map(sorted, b)) for b in draw)
    for b in (7, 8):
        published = next(s for s in schemes if s["id"] == f"M10_K5_B{b}")
        assert relabel(walk[:b]) == published["draw"]
        lower, _ = bounds(10, 5, b)
        assert evaluate(draw[:b])["score"] == tuple(lower[f] for f in SCORE_FIELDS)
        assert evaluate(walk[:b])["score"] == tuple(lower[f] for f in SCORE_FIELDS)

    # Every lane sees eight distinct members of each row in the first eight
    # blocks, whatever the lane permutations. At most two more can use it.
    assert all({x % 5 for x in g} == set(range(5)) for block in draw for g in block)
    met = {tuple(sorted(p)) for block in draw for g in block for p in combinations(g, 2)}
    # Bowler index 1 of the construction (the cyclic offsets make all bowlers of
    # a row alike). Try every four still-unmet partners.
    partners = [x for x in range(50) if x != 1 and tuple(sorted((1, x))) not in met]
    assert len(partners) == 17
    for four in combinations(partners, 4):
        if met.isdisjoint(combinations(four, 2)):
            rows = [x % 5 for x in (1, *four)]
            assert rows.count(1) > 2


def compatible(a, b):
    return len({(x - y) % 10 for x, y in zip(a, b)}) == 9


def check_nine_cyclic():
    # Shift the first row to omit 9 and permute blocks to put it in order.
    # Each other row can independently be shifted to start at 0.
    first = tuple(range(9))
    rows = [(0, *p) for p in permutations(range(1, 10), 8) if compatible(first, (0, *p))]
    assert len(rows) == 928
    # A solution needs four pairwise compatible remaining rows. Store only
    # earlier neighbours so each possible clique is considered once.
    earlier = []
    for i, row in enumerate(rows):
        neighbours = {j for j in range(i) if compatible(row, rows[j])}
        for j in neighbours:
            common = neighbours & earlier[j]
            assert all(common.isdisjoint(earlier[k]) for k in common)
        earlier.append(neighbours)


if __name__ == "__main__":
    check_draws()
    print("Both draws attain all ten bounds. The eight groupings cannot extend to nine.")
    check_nine_cyclic()
    print("No nine-block draw uses five rows of cyclic offsets modulo ten.")
