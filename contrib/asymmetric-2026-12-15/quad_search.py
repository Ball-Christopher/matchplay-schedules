"""Generate, verify and reassemble populations of the 43 full foursomes.

Run with assertions enabled. See README.md for arguments and reference counts.
"""

import subprocess
from argparse import ArgumentParser
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations, product
from math import comb
from pathlib import Path

from pynauty import Graph, certificate

from evolution import check, core, decode, encode, fillings, physical
from trial_quads import full_groups, scores

TRIALS = ("294", "293", "292c", "rotated")


def elements(m):
    return tuple(i + 1 for i in range(25) if m >> i & 1)


def unpack(row, d):
    """Recount the output masks and the lower bound independently."""
    generation, b, r, u, delta, *masks = map(int, row.split())
    assert 0 <= generation < 300 and 7 <= delta <= 43
    assert len(masks) == 52
    raw = iter(masks)
    f = []
    groups = []
    free = []
    rep = Counter()
    for _ in range(9):
        v = next(raw)
        assert v.bit_count() in (5, 9, 13)
        free.append(set(elements(v)))
        parts = []
        for _ in range((25 - v.bit_count()) // 4):
            q = next(raw)
            assert q.bit_count() == 4 and not v & q
            v |= q
            groups.append(q)
            part = tuple(combinations(elements(q), 2))
            parts.append(part)
            rep.update(part)
        assert v == 2**25 - 1
        f.append(parts)
    assert (
        len(groups) == 43 and min(sum(x in w for w in free) for x in range(1, 26)) >= 2
    )
    assert (
        sum(len(set(w) - set(map(tuple, a))) for w, a in zip(f, d, strict=True))
        == delta
    )
    repeats = Counter(x for e, n in rep.items() for x in e for _ in range(n - 1))
    unreachable = Counter(
        x
        for e in combinations(range(1, 26), 2)
        if e not in rep and not any(set(e) <= w for w in free)
        for x in e
    )
    assert (
        repeats.total() == r
        and unreachable.total() == u
        and (repeats | unreachable).total() == b
    )
    return f, groups, b


def unordered(groups):
    adj = {i + 25: [x - 1 for x in elements(q)] for i, q in enumerate(groups)}
    return certificate(
        Graph(
            68, adjacency_dict=adj, vertex_coloring=[set(range(25)), set(range(25, 68))]
        )
    )


def aligned_distance(d, source):
    """An explicit sequence of player renamings. The true distance may be less."""

    def blocks(draw):
        return [
            {frozenset(x for e in b for x in e) for b in w if len(b) == 6} for w in draw
        ]

    a = blocks(d)
    target = blocks(source)

    def score(rows):
        return sum(
            max(len(b & q) for q in w) ** 2
            for row, w in zip(rows, target, strict=True)
            for b in row
        )

    while True:
        best = score(a)
        bestset = None
        for i, j in combinations(range(1, 26), 2):
            m = frozenset([i, j])
            p = [{b ^ m if len(b & m) == 1 else b for b in r} for r in a]
            v = score(p)
            if v > best:
                bestset = p
                best = v
        if bestset is None:
            break
        a = bestset
    return 43 - sum(len(r & row) for r, row in zip(a, target, strict=True))


def run(binary, args, values):
    return subprocess.run(
        [binary, *map(str, args)],
        input=" ".join(map(str, values)),
        check=True,
        capture_output=True,
        text=True,
    )


def experiment(directory, binary, pool):
    def job(pair):
        trial, mode = pair
        tag = f"{trial}.{mode}"
        output = directory / f"trial{tag}"
        log = directory / f"progress{tag}"
        if binary:
            result = run(binary, [451, 300, 24, 22, 7, mode], encode(scores(trial)))
            output.write_text(result.stdout)
            log.write_text(result.stderr)
        rows = [list(map(int, row.split())) for row in log.read_text().splitlines()]
        assert len(rows) == 300 and all(
            v[0] == i and v[2] == 96 for i, v in enumerate(rows)
        )
        return trial, mode, sum(v[1] for v in rows), output.read_text().splitlines()

    directory.mkdir(exist_ok=True, parents=True)
    all_sets = {}
    for start in (0, 3):
        weekly = set()
        best = {}
        hist = Counter()
        attempts = 0
        aligned = defaultdict(list)
        for trial, mode, n, rows in pool.map(
            job, product(TRIALS, range(start, start + 3))
        ):
            attempts += n
            source = scores(trial)
            for row in rows:
                f, g, b = unpack(row, source)
                if b > (15 if start else 12):
                    continue
                hist[b] += 1
                weekly_key = core(f)
                if b <= 10 and weekly_key not in weekly:
                    aligned[trial].append(aligned_distance(f, source))
                weekly.add(weekly_key)
                p = unordered(g)
                assert len(set(g)) == 43
                if p not in best or b < best[p][0]:
                    best[p] = (b, g)
        print(
            "modes",
            start,
            "to",
            start + 2,
            "proposals",
            attempts,
            "emitted under cutoff",
            dict(sorted(hist.items())),
        )
        print(
            "weekly",
            len(weekly),
            "packs",
            len(best),
            "by best B",
            Counter(b for b, g in best.values()),
            "aligned",
            dict(aligned),
            flush=True,
        )
        all_sets.update({p: g for p, (b, g) in best.items()})
    return list(all_sets.values())


def reassemble(binary, groups, k, shard=0, shards=1, target=295):
    result = run(binary, [k, target, shard, shards], groups)
    size, *counts = map(int, result.stderr.split())
    assert size == k and len(counts) == 8
    assert counts[0] == len(range(shard, comb(43, k), shards))
    v = list(map(int, result.stdout.split()))
    assert len(v) == 226 * counts[-1]
    keys = set()
    for j in range(0, len(v), 226):
        d = decode(v[j + 1 : j + 226])
        check(d, v[j])
        assert v[j] >= target and len(set(full_groups(d)) & set(groups)) == 43 - k
        if target >= 295:
            print("improvement", v[j : j + 226], flush=True)
        keys.add(physical(d, True))
    return counts, keys


def summarize(k, rows, target, known):
    counters, answers = zip(*rows, strict=True)
    totals = list(map(sum, zip(*counters, strict=True)))
    keys = set().union(*answers)
    print(k, target, *totals, "scored classes", len(keys), flush=True)
    if target == 295:
        assert totals[-1] == 0
    else:
        assert keys <= known
    return keys


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("repack", type=Path)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--through", type=int, choices=range(6), default=0)
    parser.add_argument("--logs", type=Path)
    parser.add_argument(
        "--ties",
        action="store_true",
        help="also compare 294 completions with the eight known designs",
    )
    parser.add_argument("--generate", type=Path, help="regenerate logs using quadpop")
    parser.add_argument("--pool-through", type=int, choices=range(4), default=0)
    args = parser.parse_args()
    if args.workers < 1 or ((args.generate or args.pool_through) and not args.logs):
        parser.error("use positive worker count and supply --logs for a population")
    binary = args.repack.resolve()
    initial = full_groups(scores("294"))
    counts, keys = reassemble(binary, initial, 0, target=294)
    known = set(fillings())
    assert counts[-1] == 8 and keys == known
    print(
        "changed target subsets packings screen ordinary_rows divisions passing_B partial_choices solutions"
    )
    with ThreadPoolExecutor(args.workers) as pool:
        for k in range(args.through + 1):
            for goal in [295, 294] if args.ties and k <= 4 else [295]:

                def part(i, k=k, goal=goal):
                    return reassemble(binary, initial, k, i, args.workers, goal)

                found = summarize(k, pool.map(part, range(args.workers)), goal, known)
                if goal == 294:
                    assert found == (known if k <= 1 else set())
        if args.logs:
            data = experiment(
                args.logs, args.generate.resolve() if args.generate else None, pool
            )
            print("pooled full sets", len(data))
            for k in range(args.pool_through + 1):
                for goal in [295, 294] if args.ties and k <= 2 else [295]:

                    def check_one(g, k=k, goal=goal):
                        return reassemble(binary, g, k, target=goal)

                    summarize(k, pool.map(check_one, data), goal, known)


if __name__ == "__main__":
    main()
