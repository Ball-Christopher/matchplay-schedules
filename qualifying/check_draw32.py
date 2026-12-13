"""Verify the cyclic foursomes, lane order and optional finishes for 32 bowlers."""
import json
from itertools import combinations
from pathlib import Path

from build_schemes import relabel
from model import SCORE_FIELDS, evaluate
from optimum import bounds

HERE = Path(__file__).resolve().parent
STARTERS = [
    (0, 1, 8, 11), (0, 2, 21, 25), (0, 3, 17, 30), (0, 9, 16, 18),
    (0, 12, 20, 23), (0, 13, 24, 26), (0, 14, 28, 29), (8, 9, 22, 25),
    (8, 10, 20, 28), (16, 17, 26, 31),
]


def cyclic_groups():
    """Develop the ten starters on four rows of eight, independently of the draw."""
    def shift(p, offset):
        row, column = divmod(p, 8)
        return 8 * row + (column + offset) % 8

    return {
        tuple(sorted(shift(p, t) for p in starter))
        for starter in STARTERS for t in range(8)
    }


def meetings(groups):
    return {pair for group in groups for pair in combinations(sorted(group), 2)}


def check_score(draw):
    lower, _ = bounds(8, 4, len(draw))
    score = evaluate(draw)["score"]
    assert score == tuple(lower[f] for f in SCORE_FIELDS)
    return score


def main():
    schemes = json.loads((HERE / "schemes.json").read_text())["schemes"]
    library = {s["B"]: s for s in schemes if (s["M"], s["K"]) == (8, 4)}
    # The low-walking order of 13 Dec 2026, in the labels of the cyclic groups
    walk = json.loads((HERE / "results/walk/M8_K4_B12.json").read_text())["draw"]
    draw = [[[p - 1 for p in g] for g in block] for block in walk]

    groups = cyclic_groups()
    assert len(groups) == 80
    assert groups == {tuple(sorted(g)) for block in draw[:10] for g in block}
    # The only missing opponent is four columns away in the same row.
    missing = {(8 * row + x, 8 * row + x + 4) for row in range(4) for x in range(4)}
    assert meetings(groups) == set(combinations(range(32), 2)) - missing
    assert missing <= meetings(draw[10])
    assert meetings(draw[10]).isdisjoint(meetings(draw[11]))

    # The first search's draw: same groups block by block (in another block order)
    first = json.loads((HERE / "results/opt/M8_K4_B12.json").read_text())["draw"]
    assert sorted(sorted(map(sorted, b)) for b in first[:10]) == sorted(sorted(map(sorted, b)) for b in draw[:10])
    assert [sorted(map(sorted, b)) for b in first[10:]] == [sorted(map(sorted, b)) for b in draw[10:]]
    for b in (10, 11, 12):
        assert library[b]["draw"] == relabel(draw[:b])
        score = check_score(draw[:b])
        print(f"{b} blocks, {score[3]} repeated meetings, all ten bounds met")

    for half in (draw[:5], draw[5:10]):
        check_score(half)
    for i, block in enumerate(draw):
        # No player returns to the same lane pair in either of the next two blocks.
        for later in draw[i + 1:i + 3]:
            assert all(set(g).isdisjoint(h) for g, h in zip(block, later))
        if i % 2 == 1:
            left = {p for g in block for p in g[::2]}
            assert left == {p for g in draw[i - 1] for p in g[1::2]}
    print("Both five-block sessions, return intervals and starting sides verified")


if __name__ == "__main__":
    main()
