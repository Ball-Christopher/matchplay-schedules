"""Rebuild all pairs, trios and four whole weeks after selecting 25 scored foursomes."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path
from subprocess import run

from evolution import check, decode, fillings, physical
from ordinary import openings, weeks
from trial_quads import full_groups, scores


def block(edges):
    """Three masks for the players scoring one, two and three opponents."""
    degrees = Counter(x for e in edges for x in e)
    return tuple(
        sum(1 << (x - 1) for x, n in degrees.items() if n == d) for d in (1, 2, 3)
    )


def label(group):
    return {(0, 2, 2): "D", (3, 0, 1): "S", (1, 2, 1): "P"}[
        tuple(m.bit_count() for m in group)
    ]


def generate(ref):
    """Keep group scoring, forget all week assignments and all low groups."""
    full = full_groups(scores("294"))
    extras = set()
    planted = defaultdict(set)
    for draw in ref.values():
        assert set(full_groups(draw)) == set(full)
        rows = []
        for week in draw:
            row = frozenset(
                block(g) for g in week if len({x for e in g for x in e}) == 4
            )
            assert len(row) == 5
            rows.append(row)
        extras.update(q for row in rows for q in row if q[2].bit_count() < 4)
        for keep in combinations(rows, 5):
            planted[frozenset(keep)].add(physical(draw, True))
    assert Counter(map(label, extras)) == {"D": 1, "S": 2, "P": 2}
    (diamond,) = [g for g in extras if label(g) == "D"]
    cases = defaultdict(list)
    covered = set()
    for d in [(), (diamond,)]:
        for second in [()] + [(g,) for g in sorted(extras - {diamond})]:
            special = d + second
            tag = "".join(map(label, special)) or "F"
            groups = {m: (0, 0, m) for m in full}
            groups.update({sum(q): q for q in special})
            assert len(groups) == 43 + len(special)
            options = list(weeks(list(groups)))
            for masks in openings(options, 5):
                if not all(sum(q) in masks for q in special):
                    continue
                frame = tuple(groups[m] for m in masks)
                key = frozenset(frozenset(frame[i : i + 5]) for i in range(0, 25, 5))
                if key in planted:
                    covered.add(key)
                cases[tag].append((frame, planted.get(key, set())))
    assert covered == planted.keys()
    assert {tag: len(rows) for tag, rows in cases.items()} == {
        "F": 116,
        "D": 110,
        "S": 1091,
        "P": 893,
        "DS": 481,
        "DP": 494,
    }
    return cases


def solve(binary, rows, target):
    text = "".join(
        " ".join(str(m) for q in row for m in q) + "\n" for row, keys in rows
    )
    r = run(
        [binary, "5", str(target), "0", "1", "--scored"],
        input=text,
        text=True,
        capture_output=True,
        check=True,
    )
    counts = list(map(int, r.stderr.split()))
    assert len(counts) == 24 and counts[0] == len(rows)
    if target == 295:
        if r.stdout or counts[20]:
            raise AssertionError(f"Improvement found\n{r.stdout}")
    else:
        assert len(rows) == 1 and rows[0][1]
        result = set()
        values = list(map(int, r.stdout.split()))
        assert len(values) == 226 * counts[20]
        for i in range(0, len(values), 226):
            draw = decode(values[i + 1 : i + 226])
            check(draw, values[i])
            assert values[i] >= target
            result.add(physical(draw, True))
        assert rows[0][1] <= result
    return counts


def main(a):
    cases = generate(fillings())
    jobs = []
    for tag, rows in cases.items():
        if a.check:
            # Prefer a planted case that has already spent several repeats.
            def cost(item):
                visits = Counter(
                    e
                    for q in item[0]
                    if q[2].bit_count() == 4
                    for e in combinations([i for i in range(25) if q[2] >> i & 1], 2)
                )
                return visits.total() - len(visits)

            rows = [max((item for item in rows if item[1]), key=cost)]
        parts = min(len(rows), 150)
        jobs.extend((tag, rows[i::parts]) for i in range(parts))
    totals = defaultdict(Counter)
    with ThreadPoolExecutor(a.workers) as pool:
        futures = [
            (tag, pool.submit(solve, a.binary, part, 294 if a.check else 295))
            for tag, part in jobs
        ]
        for tag, future in futures:
            v = future.result()
            for key in (tag, "all"):
                totals[key].update(dict(enumerate(v)))
    for tag, c in sorted(totals.items()):
        print(tag, c[0], sum(c[i] for i in range(2, 9)), *[c[i] for i in range(16, 21)])


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=lambda f: Path(f).resolve())
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--check", action="store_true")
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    main(parser.parse_args())
