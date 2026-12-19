"""Enumerate fills with 43 full groups held, verify evolutionary runs and test exchanges."""

import subprocess
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from math import comb
from pathlib import Path

from frame16 import physical, repairs
from gaps import edges, groups
from trial_quads import scores
from two_weeks import check
from two_weeks import shape as group_shape

R = frozenset(range(1, 26))


def finish(base, target):
    """The two special foursomes have different weeks in this particular seed."""
    full = [[tuple(g) for g in w if len(g) == 6] for w in base]
    held = Counter(e for w in full for g in w for e in g)
    assert held.total() == 258
    free = [R.difference(*(set(sum(g, ())) for g in w)) for w in full]
    high = {x for x in R if sum(x in w for w in free) > 2}
    assert all(sum(x in w for w in free) <= 3 for x in R)
    assert len(high) == 3 and sorted(map(len, free)) == [5] * 7 + [9] * 2
    limit = 300 - target - (258 - len(held))
    if limit < 0:
        return

    def options(v):
        if len(v) == 5:
            yield None, (), v
            return
        assert len(v) == 9
        for q in combinations(sorted(v), 4):
            if not set(q) & high:
                continue
            for shape, es in groups(q):
                if shape == "full":
                    continue
                counts = Counter(x for e in es for x in e)
                if any(counts[x] == 3 and x not in high for x in counts):
                    continue
                yield shape, es, v.difference(q)

    def choices(i):
        for shape, es, row in options(free[i]):
            for p in sorted(edges(row)):
                for t, f in groups(row.difference(p)):
                    scored = es | f | {p} if es else f | {p}
                    if len(scored & held.keys()) > limit:
                        continue
                    roles = Counter(x for e in scored for x in e)
                    yield (
                        shape,
                        t == "path",
                        tuple(
                            frozenset(x for x in roles if roles[x] == k)
                            for k in (1, 2, 3)
                        ),
                        scored,
                        [(p,), tuple(sorted(f))] + ([tuple(sorted(es))] if es else []),
                    )

    opts = [list(choices(i)) for i in range(9)]
    order = sorted(range(9), key=lambda i: len(opts[i]))

    def rec(j, once, twice, thrice, shapes, paths, used, budget):
        if j == 9:
            if once == twice == R and thrice == high and "diamond" not in shapes:
                n = target + budget
                d = [w + o for w, o in zip(full, chosen)]
                check(d, n)
                yield n, d
            return
        i = order[j]
        for shape, path, (a, b, c), e, row in opts[i]:
            if (
                (shape and shape not in shapes)
                or paths + path > 3
                or a & once
                or b & twice
                or c & thrice
            ):
                continue
            cost = len(used & e)
            if cost > budget:
                continue
            chosen[i] = row
            yield from rec(
                j + 1,
                once | a,
                twice | b,
                thrice | c,
                shapes - {shape},
                paths + path,
                used | e,
                budget - cost,
            )

    chosen = [None] * 9
    yield from rec(
        0, set(), set(), set(), {"diamond", "star", "paw"}, 0, set(held), limit
    )


def decode(mats):
    assert len(mats) == 225 and all(0 < x < 1 << 25 for x in mats)
    draw = []
    for w in range(9):
        parts = []
        seats = (1 << 25) - 1
        adj = mats[w * 25 : w * 25 + 25]
        assert len(adj) == 25
        while seats:
            g = seats & -seats
            for _ in range(4):
                for i in range(25):
                    if g >> i & 1:
                        g |= adj[i]
            assert g & seats == g
            seats ^= g
            parts.append(
                tuple(
                    (i + 1, j + 1)
                    for i in range(25)
                    for j in range(i + 1, 25)
                    if (g >> i & 1) and (adj[i] >> j & 1)
                )
            )
        draw.append(parts)
    shapes = Counter(group_shape(g) for w in draw for g in w)
    paw = shapes["1223"]
    assert paw in (0, 1)
    assert shapes == Counter(
        {
            "3333": 43,
            "2233": 1,
            "1223": paw,
            "1113": 1 - paw,
            "11": 9,
            "112": 2 + paw,
            "222": 7 - paw,
        }
    )
    assert encode(draw) == mats
    return draw


def encode(draw):
    rows = []
    for week in draw:
        masks = [0] * 25
        for g in week:
            for x, y in g:
                masks[x - 1] |= 1 << (y - 1)
                masks[y - 1] |= 1 << (x - 1)
        rows.extend(masks)
    return rows


def fillings():
    ref = {}
    count = Counter()
    by_group = Counter()
    for n, d in finish(scores("294"), 294):
        count[n] += 1
        ref.setdefault(physical(d, True), d)
    for d in ref.values():
        by_group[physical(d)] += 1
    print(
        "labelled completions",
        dict(count),
        "scored",
        len(ref),
        "scorings per physical draw",
        sorted(by_group.values()),
    )
    assert count == {294: 8} and len(ref) == 8 and sorted(by_group.values()) == [2] * 4
    saved = [physical(scores(trial), True) for trial in ("294", "294b", "294c", "294d")]
    assert len(set(saved)) == 4 and set(saved) <= ref.keys()
    return ref


def core(d):
    return physical([[g for g in w if len(g) == 6] for w in d])


def report(directory, ref, mode, runs, gens):
    hits = Counter()
    draws = {}
    seen_by_run = Counter()
    proposals = kept = returns = 0
    for trial in ("294", "294b"):
        for i in range(runs):
            tag = f"{trial}.{mode}.{i}"
            by_gen = set()
            log = (directory / f"m{tag}").read_text().splitlines()
            assert len(log) == gens
            for j, row in enumerate(log):
                generation, attempts, _, size, best, _, _ = map(int, row.split())
                assert generation == j
                proposals += attempts
                kept += size
                if best >= 294:
                    by_gen.add(j)
            returns += len(by_gen)
            found = set()
            seen = set()
            for row in (directory / f"evo{tag}").read_text().splitlines():
                n, j, *vals = map(int, row.split())
                d = decode(vals)
                check(d, n)
                if n < (292 if mode == 3 else 294):
                    continue
                k = physical(d, True)
                hits[n] += 1
                draws.setdefault((n, k), d)
                if n >= 294:
                    found.add(j)
                    seen.add(k)
                    if k not in ref:
                        print("outside reference", tag, n, j)
            assert found == by_gen
            seen_by_run[len(seen)] += 1
    print(
        mode,
        "proposals",
        proposals,
        "retained",
        kept,
        "generations at 294+",
        returns,
        "classes at 294+ per run",
        dict(seen_by_run),
    )
    for n in sorted(hits, reverse=True):
        unique = [d for (v, k), d in draws.items() if v == n]
        print(
            n,
            "hits",
            hits[n],
            "scored",
            len(unique),
            "physical",
            len({physical(d) for d in unique}),
            "full groups in weeks",
            len({core(d) for d in unique}),
        )

    return {core(d): d for d in draws.values()}


def changes(binary, original, k, target, workers, ref):
    """Recount a complete run across shards, including the number of supports."""
    base = " ".join(map(str, encode(original)))

    def part(i):
        return subprocess.run(
            [binary, str(k), str(target), str(i), str(workers)],
            input=base,
            capture_output=True,
            text=True,
            check=True,
        )

    total = Counter()
    keys = set()
    with ThreadPoolExecutor(workers) as pool:
        for result in pool.map(part, range(workers)):
            size, tests, nodes, partials, finals, solutions = map(
                int, result.stderr.split()
            )
            assert size == k
            total.update(
                subsets=tests,
                nodes=nodes,
                packings=partials,
                special=finals,
                solutions=solutions,
            )
            vals = list(map(int, result.stdout.split()))
            assert len(vals) == 226 * solutions
            for i in range(0, len(vals), 226):
                n = vals[i]
                d = decode(vals[i + 1 : i + 226])
                check(d, n)
                held = sum(
                    len(
                        {tuple(g) for g in w if len(g) == 6}
                        & {tuple(g) for g in v if len(g) == 6}
                    )
                    for w, v in zip(d, original, strict=True)
                )
                assert n >= target and held == 43 - k
                keys.add(physical(d, True))
    print(k, target, dict(total), flush=True)
    assert total["subsets"] == comb(43, k)
    if target == 294 and k < 2:
        assert total["solutions"] == 8 and keys == set(ref)
    else:
        assert not keys


def pattern_of(draw):
    rows = [{group_shape(g) for g in w} for w in draw]
    diamond = next(i for i, w in enumerate(rows) if "2233" in w)
    other = next(i for i, w in enumerate(rows) if {"1113", "1223"} & w)
    return (
        (6 if "1223" in rows[other] else 0)
        + ("112" in rows[diamond])
        + (4 if diamond == other else 2 * ("112" in rows[other]))
    )


def report_fresh(directory):
    counts = Counter()
    proposals = retained = 0
    for pattern in range(12):
        scores_by_run = []
        for i in range(3):
            tag = f"{pattern}.{i}"
            gens = [
                list(map(int, row.split()))
                for row in (directory / f"g{tag}").read_text().splitlines()
            ]
            assert len(gens) == 400
            proposals += sum(v[1] for v in gens)
            retained += sum(v[3] for v in gens)
            best = 0
            for row in (directory / f"f{tag}").read_text().splitlines():
                n, j, *mats = map(int, row.split())
                draw = decode(mats)
                check(draw, n)
                assert pattern_of(draw) == pattern and n <= gens[j][4]
                best = max(n, best)
            assert best == max(v[4] for v in gens)
            scores_by_run.append(best)
        print(pattern, scores_by_run)
        counts.update(scores_by_run)
    print("fresh", proposals, retained, dict(sorted(counts.items())))


def planted(binary):
    """Independently score the witness from a deliberately damaged draw."""
    for trial in ("294", "294b"):
        src = scores(trial)
        tested = 0
        for t, w in enumerate(src):
            for a, b in combinations(range(1, 26), 2):
                swap = {a: b, b: a}
                changed = src.copy()
                changed[t] = [
                    tuple(
                        sorted(
                            tuple(sorted((swap.get(x, x), swap.get(y, y))))
                            for x, y in g
                        )
                    )
                    for g in w
                ]
                mats = encode(changed)
                if mats[25 * t + a - 1].bit_count() != mats[25 * t + b - 1].bit_count():
                    continue
                counts = Counter(e for row in changed for g in row for e in g)
                if len(counts) >= 294 or max(counts.values()) > 2:
                    continue
                check(changed, len(counts))
                result = subprocess.run(
                    [binary, "2", "294", "0", "1"],
                    input=" ".join(map(str, mats)),
                    capture_output=True,
                    text=True,
                    check=True,
                )
                header, *lines = result.stdout.splitlines()
                status, mask, left = header.split()
                assert status == "success" and len(lines) == int(mask).bit_count() == 2
                rows = [list(map(int, line.split())) for line in lines]
                fixed = []
                for j, week in enumerate(changed):
                    names = {r[j] + 1: r[0] + 1 for r in rows}
                    assert set(names) == set(names.values()) and sum(
                        1 << (v - 1) for v in names
                    ) == int(mask)
                    fixed.append(
                        [
                            tuple(
                                tuple(sorted((names.get(x, x), names.get(y, y))))
                                for x, y in g
                            )
                            for g in week
                        ]
                    )
                check(fixed, 294 + int(left))
                tested += 1
                break
        assert tested == 9
        print(trial, "restored", tested, "damaged draws")


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--logs", type=Path)
    p.add_argument("--fresh", type=Path)
    p.add_argument("--modes", type=int, nargs="+", default=range(4))
    p.add_argument("--runs", type=int, default=6)
    p.add_argument("--gens", type=int, default=400)
    p.add_argument("--repair", type=Path)
    p.add_argument("--exchange", type=Path)
    p.add_argument("--foursomes", type=Path, help="run the change_foursomes exclusions")
    p.add_argument("--workers", type=int, default=6)
    p.add_argument("--max-changes", type=int, choices=range(7), default=6)
    args = p.parse_args()
    if args.workers < 1:
        p.error("workers must be positive")
    ref = fillings()
    cores = {}
    if args.fresh:
        report_fresh(args.fresh)
    if args.logs:
        for mode in args.modes:
            found = report(args.logs, ref, mode, args.runs, args.gens)
            if mode == 3:
                cores.update(found)
    if args.foursomes:
        seed = scores("294")
        for k in range(args.max_changes + 1):
            changes(
                args.foursomes.resolve(),
                seed,
                k,
                294 if k <= 5 else 295,
                args.workers,
                ref,
            )
        cores.pop(core(seed), None)
        for d in cores.values():
            for k in range(min(args.max_changes, 4) + 1):
                changes(args.foursomes.resolve(), d, k, 295, args.workers, ref)
    if args.repair:
        repairs([scores("294c"), scores("294d")], args.repair.resolve(), 4, 295)
    if args.exchange:
        planted(args.exchange.resolve())
