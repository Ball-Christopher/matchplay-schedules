"""Print full foursomes or weekly scores for the trials as player masks."""

import json
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path

here = Path(__file__).resolve().parent


def scores(trial):
    if trial in (
        "original",
        "star",
        "292",
        "292b",
        "292c",
        "292d",
        "293",
        "293b",
        "294",
        "294b",
        "294c",
        "294d",
    ):
        path = (
            here.parent / "asymmetric-2026-12-13/v25_trial.json"
            if trial == "original"
            else here / f"v25_{trial}.json"
        )
        data = json.loads(path.read_text())
        return [
            [[(min(x, y), max(x, y)) for x, y in g["scored"]] for g in w]
            for w in data["weeks"]
        ]
    assert trial == "rotated"
    data = json.loads((here / "v25_rotated.json").read_text())
    return [
        [
            [e for e in combinations(sorted(g), 2) if list(e) not in w["unscored"]]
            for g in w["groups"]
        ]
        for w in data["weeks"]
    ]


def full_groups(weeks):
    groups = [
        sorted({x for e in g for x in e}) for w in weeks for g in w if len(g) == 6
    ]
    assert len(groups) == 43 and len(set(map(tuple, groups))) == 43
    counts = Counter(e for g in groups for e in combinations(g, 2))
    groups.sort(key=lambda g: -sum(counts[e] for e in combinations(g, 2)))
    return [sum(1 << (x - 1) for x in g) for g in groups]


def role_options(weeks, fixed):
    """Print either four-week fixed scoring or five-week free scoring inputs."""
    print(4 if fixed else 5)
    shapes = {2: ("11",), 3: ("222", "112"), 4: ("3333", "2233", "1113", "1223")}
    for w in weeks:
        groups = sorted((Counter(x for e in g for x in e) for g in w), key=len)
        for degrees in groups:
            g = sorted(degrees)
            options = [
                ds
                for k in shapes[len(g)]
                for ds in sorted(set(permutations(map(int, k))))
                if not fixed or ds == tuple(degrees[x] for x in g)
            ]
            print(
                len(options),
                *(
                    sum(1 << (x - 1) for x, d in zip(g, ds) if d == level)
                    for ds in options
                    for level in (1, 2, 3)
                ),
            )


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "trial",
        choices=[
            "original",
            "rotated",
            "star",
            "292",
            "292b",
            "292c",
            "292d",
            "293",
            "293b",
            "294",
            "294b",
            "294c",
            "294d",
        ],
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--scores", action="store_true")
    mode.add_argument("--roles", action="store_true")
    mode.add_argument("--fixed", action="store_true")
    args = parser.parse_args()
    weeks = scores(args.trial)
    if args.roles or args.fixed:
        role_options(weeks, args.fixed)
    elif args.scores:
        for w in weeks:
            print(
                *(
                    sum(
                        1 << (a + b - x - 1)
                        for g in w
                        for a, b in g
                        if x == a or x == b
                    )
                    for x in range(1, 26)
                )
            )
    else:
        print(*full_groups(weeks))
