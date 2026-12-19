"""Check trial membership, every score, every player's mix and attainable weeks."""

import json
import sys
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from pathlib import Path

from finish43 import best, bits, finish, residual, weeks
from trial_quads import full_groups, scores


def check(groups, ntri, tail):
    seats = [tuple(bits(g)) for g in groups] + tail
    assert len(seats) == 63 and len(tail) == 20
    omit = {
        43: [tail[0][:2]],
        44: list(combinations(tail[1][:3], 2))[: 3 if ntri == 7 else 2],
    }
    for j in range(2 + ntri, 11):
        omit[43 + j] = [tail[j][:2]]
    coverage = Counter()
    roles = [[] for _ in range(25)]
    rows = []
    for j, g in enumerate(seats):
        assert len(g) == (4 if j < 45 else 3 if j < 54 else 2)
        edges = [
            tuple(sorted(e)) for e in combinations(g, 2) if e not in omit.get(j, [])
        ]
        coverage.update(edges)
        for x in g:
            roles[x].append(sum(x in e for e in edges))
        row = {"players": sorted(x + 1 for x in g)}
        if j in omit:
            row["unscored"] = sorted(sorted([x + 1, y + 1]) for x, y in omit[j])
        rows.append(row)
    assert coverage == Counter(combinations(range(25), 2))
    assert all(sorted(v) == [1, 2] + [3] * 7 for v in roles)
    W = weeks(groups + [sum(1 << x for x in g) for g in tail])
    count = 0
    while best(W, count + 1) is not None:
        count += 1
    return count, rows, W


def scan(trial, lines):
    start = set(full_groups(scores(trial)))
    seen = set()
    stats = Counter()
    example = None
    for row in lines:
        n, *g = map(int, row.split())
        g.sort()
        assert 1 <= n <= 10 and len(start.intersection(g)) == 43 - n
        assert tuple(g) not in seen
        seen.add(tuple(g))
        groups, left, h = residual(g)
        found = False
        for ntri, tail in finish(left, h):
            value, rows, W = check(groups, ntri, tail)
            found = True
            stats[n, "lists"] += 1
            stats[n, "weeks"] = max(stats[n, "weeks"], value)
            if value:
                data = {
                    "status": "Exact scored groups only. No complete nine-week draw.",
                    "trial": trial,
                    "replaced_full_foursomes": n,
                    "groups": rows,
                    "compatible_weeks": [[x + 1 for x in bits(w)] for w in W],
                }
                key = (-value, n, json.dumps(data))
                if example is None or key < example:
                    example = key
        stats[n, "completed"] += found
        stats[n, "tested"] += 1
    print(trial, "replacements, packings, completed, lists, weeks")
    for n in range(1, 11):
        if stats[n, "tested"]:
            print(n, *(stats[n, k] for k in ("tested", "completed", "lists", "weeks")))
    return stats, example


def parents(lines):
    """Complete the short list of packings across the 270 parent deletions."""
    packings = Counter()
    outcomes = Counter()
    for row in lines:
        dropped, *g = map(int, row.split())
        packings[dropped] += 1
        groups, left, h = residual(g)
        for ntri, tail in finish(left, h):
            n, _, _ = check(groups, ntri, tail)
            outcomes[dropped, n] += 1
    print("packings by drops", packings, "lists by drops and weeks", outcomes)
    assert packings == {2: 23, 3: 551} and outcomes == {(3, 0): 1098}


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument(
        "trial",
        choices=["original", "rotated", "292", "293", "293b", "294", "294b", "parents"],
    )
    p.add_argument("--save", type=Path)
    args = p.parse_args()
    if args.trial == "parents":
        parents(sys.stdin)
        raise SystemExit
    stats, example = scan(args.trial, sys.stdin)
    expected = {
        "original": (625, 7, 658, 2),
        "rotated": (5772, 115, 11650, 2),
        "292": (1181, 20, 2204, 2),
        "293": (352, 8, 414, 1),
        "293b": (526, 23, 1156, 1),
        "294": (2232, 44, 2650, 1),
        "294b": (2232, 44, 2650, 1),
    }
    totals = tuple(
        sum(stats[n, k] for n in range(1, 11)) for k in ("tested", "completed", "lists")
    )
    assert (*totals, max(stats[n, "weeks"] for n in range(1, 11))) == expected[
        args.trial
    ]
    first = 9 if args.trial in ("292", "293b", "294", "294b") else 10
    assert example and example[:2] == (-expected[args.trial][-1], first)
    if args.trial == "rotated":
        assert [stats[n, "lists"] for n in range(7, 11)] == [864, 180, 1432, 9174]
        assert [stats[n, "weeks"] for n in range(7, 11)] == [0, 0, 1, 2]
    data = json.loads(example[-1])
    if args.save:
        rows = data.pop("groups")
        matches = data.pop("compatible_weeks")
        out = json.dumps(data, indent=2)[:-2] + ',\n  "groups": [\n'
        out += ",\n".join("    " + json.dumps(g) for g in rows)
        out += '\n  ],\n  "compatible_weeks": ' + json.dumps(matches) + "\n}\n"
        args.save.write_text(out)
    elif args.trial not in ("293", "293b", "294", "294b"):
        assert data == json.loads(
            Path(__file__).with_name("repair_" + args.trial + ".json").read_text()
        )
