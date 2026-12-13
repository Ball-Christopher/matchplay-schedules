"""Check the published ten-block draw and its obstruction to an eleventh block."""
import json
from itertools import combinations
from pathlib import Path

from build_schemes import relabel
from constructions import ten_blocks_36
from model import SCORE_FIELDS, evaluate
from optimum import bounds


def main():
    draw = ten_blocks_36()
    schemes = json.loads(Path(__file__).with_name("schemes.json").read_text())["schemes"]
    published = next(s for s in schemes if s["id"] == "M9_K4_B10")
    # The published order (13 Dec 2026) moves blocks and pairs to cut walking.
    walk = json.loads(Path(__file__).with_name("results").joinpath("walk/M9_K4_B10.json").read_text())["draw"]
    walk = [[[p - 1 for p in g] for g in block] for block in walk]
    assert sorted(sorted(map(tuple, b)) for b in walk) == sorted(sorted(map(tuple, b)) for b in draw)
    assert relabel(walk) == published["draw"]
    lower, _ = bounds(9, 4, 10)
    assert evaluate(draw)["score"] == tuple(lower[f] for f in SCORE_FIELDS)

    met = {}
    original = set()
    for block, groups in enumerate(draw):
        for group in groups:
            foursome = tuple(sorted(group))
            original.add(foursome)
            for pair in combinations(foursome, 2):
                assert pair not in met
                met[pair] = block

    # A new group is usable only after removing every block in which
    # two of its members met. Original groups alone cannot supply 11 blocks.
    minimum = min(
        len({met[p] for p in combinations(g, 2) if p in met})
        for g in combinations(range(36), 4) if g not in original
    )
    assert minimum == 2
    print(f"All ten bounds attained. A new foursome requires replacing at least {minimum} blocks.")


if __name__ == "__main__":
    main()
