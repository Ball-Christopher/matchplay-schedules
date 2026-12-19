"""Rescore the groups, check lane bounds or keep five or six physical weeks."""

from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path
from subprocess import run

from check_comparisons import read
from evolution import check, decode, fillings, physical
from trial_quads import scores


def sources():
    seen = set()
    for name in ("294", "294b", "294c", "fourth", "296_individual", "297_individual"):
        if name == "fourth":
            rest = [d for d in fillings().values() if physical(d) not in seen]
            assert len(rest) == 2 and physical(rest[0]) == physical(rest[1])
            assert physical(scores("294d")) == physical(scores("294c"))
            draw = rest[0]
        elif "_" in name:
            draw = [
                [[tuple(sorted(e)) for e in g["scored"]] for g in w]
                for w in read(name)["weeks"]
            ]
        else:
            draw = scores(name)
        key = physical(draw)
        assert key not in seen
        seen.add(key)
        yield name, draw


def members(group):
    return sorted({v for e in group for v in e})


def rescore(draw):
    """Remove six meetings, choosing all remaining deletions for one player at a time."""
    groups = [members(g) for w in draw for g in w]
    pairs = Counter(e for g in groups for e in combinations(g, 2))
    assert pairs.total() == 306
    n = len(pairs)
    surplus = Counter(x for g in groups for x in g for _ in range(len(g) - 1))
    surplus.subtract({x: 24 for x in range(1, 26)})
    assert surplus.total() == 12 and not -surplus
    options = {
        x: [
            (j, y)
            for j, g in enumerate(groups)
            if x in g
            for y in g
            if y > x and surplus[y]
        ]
        for x in +surplus
    }
    degree = {(j, x): len(g) - 1 for j, g in enumerate(groups) for x in g}
    outcomes = Counter()

    def visit():
        if not +surplus:
            common = {x for (j, x), r in degree.items() if r == 1}
            outcomes[len(pairs), 25 - len(common)] += 1
            return
        x = min(+surplus)
        for edges in combinations(options[x], surplus[x]):
            for j, y in edges:
                surplus[x] -= 1
                surplus[y] -= 1
                degree[j, x] -= 1
                degree[j, y] -= 1
                pairs[x, y] -= 1
                if not pairs[x, y]:
                    del pairs[x, y]
            if not -surplus and all(degree[j, x] and degree[j, y] for j, y in edges):
                visit()
            for j, y in edges:
                surplus[x] += 1
                surplus[y] += 1
                degree[j, x] += 1
                degree[j, y] += 1
                pairs[x, y] += 1

    visit()
    best = max(s for s, k in outcomes)
    return (
        n,
        max((s for s, k in outcomes if not k), default=None),
        best,
        min(k for s, k in outcomes if s == best),
    )


def masks(draw):
    return [
        m
        for w in draw
        for m in sorted(
            [sum(1 << (x - 1) for x in members(g)) for g in w], key=int.bit_count
        )
    ]


def lanes(binary, draw):
    groups = masks(draw)
    text = " ".join(map(str, groups))

    def count(n, cap, miss):
        r = run(
            [binary, str(n), str(cap), str(miss)],
            input=text,
            text=True,
            capture_output=True,
            check=True,
        )
        return len(r.stdout.splitlines())

    covers = run(
        [binary, "--two-misses"], input=text, text=True, capture_output=True, check=True
    )
    for line in covers.stdout.splitlines():
        itineraries = list(map(int, line.split()))
        assert len(itineraries) == 7
        hits = Counter()
        omitted = 0
        for row in itineraries:
            visits = 0
            for t in range(9):
                (j,) = [j for j in range(7 * t, 7 * t + 7) if row >> j & 1]
                hits[j] += 1
                visits |= groups[j]
            omitted += 25 - visits.bit_count()
        assert hits == Counter(range(63)) and omitted == 2
    capped = [count(i, 2, 175) for i in range(4)]
    # With no third visit, every affected person misses at least one lane.
    assert not any(count(i, 2, 3) for i in range(4))
    four = [count(i, 2, 4) for i in (3, 4)]
    assert sum(four) > 0
    free = [count(i, 9, 175) for i in range(3)]
    if not any(free):
        # A capped assignment at three also witnesses the uncapped case.
        assert capped[3] or count(3, 9, 175)
        free.append(1)
    return (
        next(i for i, n in enumerate(free) if n),
        next((i for i, n in enumerate(capped) if n), 4),
        four,
        len(covers.stdout.splitlines()),
    )


def search(a, draws):
    jobs = {}
    for name, draw in draws.items():
        for index, parts in enumerate(combinations(draw, a.weeks)):
            jobs.setdefault(physical(parts), (name, index, parts))
    if a.check:
        # A representative opening of each 294 source has a known completion.
        jobs = {}
        for name, draw in draws.items():
            if "_" in name:
                continue
            if a.one or a.both is not None:

                def partials(week):
                    return sum(len(members(g)) == 4 and len(g) < 6 for g in week)

                draw = sorted(draw, key=partials, reverse=a.both is not None)
                # Include one partially scored group to exercise that branch.
                if partials(draw[-2]) == 1:
                    draw = draw[: a.weeks - 1] + [draw[-2]]
            jobs[name] = (name, 0, draw[: a.weeks])

    mode = ["--physical-one" if a.one else "--physical"]
    if a.both is not None:
        mode = ["--physical-both", str(a.both)]

    if a.count_both:
        mode = ["--count-both"]

    def solve(job):
        (name, index, parts), shard = job
        r = run(
            [
                a.reserve,
                str(a.weeks),
                str(a.target),
                str(shard),
                str(a.shards),
                *mode,
            ],
            input=" ".join(map(str, masks(parts))),
            text=True,
            capture_output=True,
            check=True,
        )
        c = list(map(int, r.stderr.split()))
        assert len(c) == 24 and c[0] == 1
        if a.count_both:
            assert not r.stdout and not any(c[16:21])
            return [1, *c[2:8]]
        values = list(map(int, r.stdout.split()))
        assert len(values) == 226 * c[20]
        found = set()
        for i in range(0, len(values), 226):
            d = decode(values[i + 1 : i + 226])
            check(d, values[i])
            assert values[i] >= a.target and physical(d[: a.weeks]) == physical(parts)
            found.add(physical(d, True))
        if a.check:
            assert physical(draws[name], True) in found
        elif found:
            raise AssertionError(
                f"New solution from {name} opening {index}\n{r.stdout}"
            )
        # The solver assigns each scoring to one shard after counting it.
        return [int(shard == 0), sum(c[2:9]) if shard == 0 else 0, *c[16:21]]

    tasks = [(job, shard) for job in jobs.values() for shard in range(a.shards)]
    with ThreadPoolExecutor(a.workers) as pool:
        print(
            *mode,
            a.weeks,
            a.target,
            *map(sum, zip(*pool.map(solve, tasks))),
        )


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--lanes", type=lambda p: Path(p).resolve())
    parser.add_argument("--reserve", type=lambda p: Path(p).resolve())
    parser.add_argument("--weeks", type=int, choices=(5, 6), default=6)
    parser.add_argument("--target", type=int, choices=range(295, 301), default=295)
    parser.add_argument(
        "--one",
        action="store_true",
        help="Keep at most one incomplete foursome among the retained weeks.",
    )
    parser.add_argument(
        "--both",
        type=int,
        metavar="MIN_REPEATS",
        help="Keep both incomplete foursomes and require at least this many opening repeats.",
    )
    parser.add_argument(
        "--count-both",
        action="store_true",
        help="Count openings with both incomplete groups by remaining repeat budget, without searching for finishes.",
    )
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument(
        "--shards",
        type=int,
        default=1,
        help="Split each physical opening among this many jobs.",
    )
    a = parser.parse_args()
    if a.shards < 1 or (a.check and a.shards != 1):
        parser.error("Use positive shard counts and a single shard with --check.")
    if a.count_both and (
        a.one or a.both is not None or a.check or a.shards != 1 or not a.reserve
    ):
        parser.error(
            "Use --count-both with --reserve and no other search mode or sharding."
        )
    if a.both is not None and (
        a.one or (a.check and a.both != 0) or not 0 <= a.both <= 300 - a.target
    ):
        parser.error(
            "Use --both without --one, with a feasible repeat count or zero for --check."
        )
    if (a.one or a.check or a.shards != 1 or a.both is not None) and not a.reserve:
        parser.error("Use --reserve to search physical weeks.")
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    draws = dict(sources())
    if a.reserve:
        if a.check:
            a.target = 294
        search(a, draws)
    else:
        for name, d in draws.items():
            print(name, "met, common, individual, exceptions", *rescore(d), flush=True)
            if a.lanes:
                print(
                    name,
                    "minimum off, capped minimum, capped at four misses, uncapped at two",
                    *lanes(a.lanes, d),
                    flush=True,
                )
