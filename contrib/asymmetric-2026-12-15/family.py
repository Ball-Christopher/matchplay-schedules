"""Generate all 27 best three-week changes from the original trial."""

from argparse import ArgumentParser
from itertools import combinations, product
from pathlib import Path

from bridge import audit, size
from three_weeks import solve, trials
from trial_quads import scores
from two_weeks import check, norm


def family():
    base = scores("292")
    block = {9, 10, 15, 16, 17, 21, 22, 23}
    star = {6, 7, 8, 9, 10, 11}

    def outside(w, changed):
        return [g for g in w if set(sum(g, ())).isdisjoint(changed)]

    for x, y, pair in product((15, 16, 17), (21, 22, 23), ((6, 7), (6, 9), (7, 10))):
        a = {9, 10, x, y}
        first = outside(base[6], block) + [
            list(combinations(sorted(g), 2)) for g in (a, block - a)
        ]
        second = outside(base[7], star) + [
            [pair],
            [(i, 11) for i in sorted(star - set(pair) - {11})],
        ]
        draw = base[:6] + [first, second, base[8]]
        check(draw, 292)
        yield norm(draw), size(draw[:8])


def run(binary):
    results = dict(family())
    assert len(results) == 27
    audit(results)
    assert results[norm(scores("292b"))] == 263
    counts = {check(draw, 292) for draw in results}
    assert len(counts) == 27
    print(
        "Different draws and score tables",
        len(counts),
        "after week eight",
        sorted(set(results.values())),
    )
    if binary:
        fixed = next(w for name, w in trials("original") if name == "689")
        found = solve((binary, "689", fixed, "1113", 292), all_answers=True)
        assert found == results.keys()
        print("The exhaustive search agrees with the 27 draws.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("binary", nargs="?", type=lambda f: Path(f).resolve())
    run(parser.parse_args().binary)
