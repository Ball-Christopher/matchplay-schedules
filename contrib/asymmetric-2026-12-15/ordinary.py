"""Construct ordinary weeks, run reserve.cpp and check the witnesses.

Run with assertions enabled. See README.md for the short and full checks.
"""

import subprocess
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path

from trial_quads import full_groups, scores

ALL = 2**25 - 1
ROWS = {"3345": 37, "3444": 104, "33455": 4231, "34445": 14663, "44444": 4663}
TRIALS = {"294": 116, "293": 183, "292c": 61, "rotated": 1231}
START = (
    (6, 11, 16, 18),
    (1, 9, 15, 21),
    (2, 8, 12, 24),
    (3, 7, 14, 20),
    (4, 5, 19, 23),
)


def people(mask):
    return [i for i in range(25) if mask >> i & 1]


def weeks(groups, free=ALL, k=5):
    if k == 0:
        yield (), free
        return
    for i, g in enumerate(groups):
        if free & g == g:
            for r, f in weeks(groups[i + 1 :], free ^ g, k - 1):
                yield (g, *r), f


def openings(rows, k, used=frozenset(), once=0, twice=0):
    if k == 0:
        yield ()
        return
    for i, (groups, low) in enumerate(rows):
        if not used.isdisjoint(groups) or low & twice:
            continue
        for rest in openings(
            rows[i + 1 :], k - 1, used.union(groups), once | low, twice | (once & low)
        ):
            yield (*groups, *rest)


def trial(name, k):
    return list(openings(list(weeks(full_groups(scores(name)))), k))


def develop(first, moving=25):
    result = []
    for t in range(5):
        for m in first:
            result.append(
                sum(
                    1 << (5 * (x // 5) + (x + t) % 5 if x < moving else x)
                    for x in people(m)
                )
            )
    return tuple(result)


def survivor():
    return develop([sum(1 << (x - 1) for x in g) for g in START])


def cycles(binary, name):
    r = subprocess.run([binary, name], text=True, capture_output=True, check=True)
    frames = [tuple(map(int, s.split())) for s in r.stdout.splitlines()]
    assert len(frames) == len(set(frames)) == ROWS[name]
    for frame in frames:
        assert frame == develop(frame[:5], 5 * len(name))
        groups = [people(m) for m in frame]
        assert all(len(g) == 4 for g in groups)
        assert len({i for g in groups[:5] for i in g}) == 20
        assert len({p for g in groups for p in combinations(g, 2)}) == 150
        slots = Counter(x // 5 for g in groups[:5] for x in g if x < 5 * len(name))
        assert sorted(slots.values()) == list(map(int, name))
    return frames


def capacity(groups):
    """Maximum number of separate five-group weeks, ignoring low roles."""
    rows = [set(r) for r, _ in weeks(groups)]

    def pick(i, used):
        return max(
            (
                1 + pick(j + 1, used | rows[j])
                for j in range(i, len(rows))
                if used.isdisjoint(rows[j])
            ),
            default=0,
        )

    return pick(0, set())


def divisible(groups, count):
    """A season ends with either two four-group weeks or one three-group week."""

    def split(left, sizes):
        if len(sizes) == 1:
            return len(left) == sizes[0] and sum(1 for _ in weeks(left, k=sizes[0])) > 0
        for row, _ in weeks(left, k=sizes[0]):
            if split(tuple(g for g in left if g not in row), sizes[1:]):
                return True
        return False

    return split(groups, [5] * (count - 2) + [4, 4]) or split(
        groups, [5] * (count - 1) + [3]
    )


def audit(data, frames, k):
    """Check the 300-pair packing records prior to arranging the last weeks."""
    starts, assignments, arrangements = set(), set(), set()
    cut = 25 * k
    n = 43 - 5 * k
    for line in data.splitlines():
        index, *row = map(int, line.split())
        f = frames[index - 1]
        assert len(row) == cut + n
        starts.add(f)
        assignments.add(tuple(row[:cut]))
        pack = tuple(sorted(row[cut:]))
        arrangements.add(pack)
        seen = set()
        roles = [Counter() for _ in range(25)]
        paths = 0
        for t in range(k):
            week = row[25 * t : 25 * t + 25]
            free = ALL
            for g in f[5 * t : 5 * t + 5]:
                for x in people(g):
                    assert week[x] == g ^ (1 << x)
                free ^= g
            for x, m in enumerate(week):
                d = m.bit_count()
                roles[x][d] += 1
                assert 0 < m <= ALL and not m & (1 << x)
                if free >> x & 1:
                    assert d <= 2 and not m & ~free
                for y in people(m):
                    assert week[y] >> x & 1
                    if x < y:
                        assert (x, y) not in seen
                        seen.add((x, y))
            pair = [
                x
                for x in people(free)
                if week[x].bit_count() == 1
                and week[people(week[x])[0]].bit_count() == 1
            ]
            assert len(pair) == 2
            trio = sorted(week[x].bit_count() for x in people(free) if x not in pair)
            assert trio in ([1, 1, 2], [2, 2, 2])
            paths += trio == [1, 1, 2]
        assert paths <= 3
        for g in pack:
            assert g.bit_count() == 4 and not g & ~ALL
            for x in people(g):
                roles[x][3] += 1
            for e in combinations(people(g), 2):
                assert e not in seen
                seen.add(e)
        assert all(r[3] <= 7 and max(r[1], r[2]) <= 1 for r in roles)
        assert len(seen) == k * 34 - paths + n * 6
    assert all(not divisible(groups, 9 - k) for groups in arrangements)
    hist = Counter(capacity(groups) for groups in arrangements)
    if k == 4:
        # With 23 groups in five weeks at least three weeks must hold five.
        # Check every such triple, even without any further role constraints.
        loads = Counter()
        for pack in arrangements:
            rows = [set(r) for r, _ in weeks(pack)]
            for a, b, c in combinations(rows, 3):
                if len(a | b | c) == 15:
                    left = set(pack) - (a | b | c)
                    most = max(Counter(x for m in left for x in people(m)).values())
                    assert most > 2
                    loads[most] += 1
        print("Largest remaining player loads", dict(sorted(loads.items())))
        assert loads == {3: 1, 4: 3} and hist == {1: 5, 2: 15, 3: 2}
    if k == 5:
        for p in arrangements:
            assert len(list(weeks(p, k=4))) == 18
            assert not list(weeks(p))
    if hist:
        print("Most five-group weeks per remaining set", dict(sorted(hist.items())))
    if starts:
        assert starts == {survivor()[: 5 * k]}
        print(
            "Distinct prefixes and remaining sets", len(assignments), len(arrangements)
        )
    return len(assignments), len(arrangements)


def test(binary, frames, k, target, workers, trace=False):
    # Split at frame boundaries for large collections. For small ones,
    # shard the assignments within each allowance across workers.
    batches = min(8 * workers, len(frames)) if len(frames) >= workers else 1
    shards = workers if batches == 1 else 1

    def job(i):
        group = frames[i // shards :: batches]
        data = "".join(" ".join(map(str, f)) + "\n" for f in group)
        assert all(len(f) == 5 * k for f in group)
        cmd = [binary, str(k), str(target), str(i % shards), str(shards)]
        r = subprocess.run(
            cmd + ["--packings"] * trace,
            input=data,
            text=True,
            capture_output=True,
            check=True,
        )
        v = list(map(int, r.stderr.split()))
        assert len(v) == 24 and v[0] == len(group)
        if trace:
            assert len(r.stdout.splitlines()) == v[16] and not v[20]
            # Restore the global index in the combined trace.
            rows = []
            for line in r.stdout.splitlines():
                p, s = line.split(" ", 1)
                rows.append(f"{(int(p) - 1) * batches + i // shards + 1} {s}\n")
            return v, "".join(rows)
        return v, r.stdout

    with ThreadPoolExecutor(workers) as pool:
        jobs = list(pool.map(job, range(shards * batches)))
    totals = [sum(c) for c in zip(*(v for v, s in jobs), strict=True)]
    if shards > 1:
        for v, _ in jobs:
            assert v[:9] == jobs[0][0][:9] and v[21:23] == jobs[0][0][21:23]
        totals[:9] = jobs[0][0][:9]
        totals[21:23] = jobs[0][0][21:23]
    totals[23] = min(v[23] for v, s in jobs)
    if totals[23] < 1000:
        print("Minimum opponent bound", totals[23])
    data = "".join(s for v, s in jobs)
    print(
        k,
        target,
        "frames",
        totals[0],
        "prefixes",
        sum(totals[2:9]),
        "packings through finishes",
        *totals[16:21],
        flush=True,
    )
    if trace:
        return audit(data, frames, k)
    if target == 294:
        from evolution import check, decode, fillings, physical

        out = list(map(int, data.split()))
        assert len(out) == 226 * totals[20]
        answers = set()
        for i in range(0, len(out), 226):
            draw = decode(out[i + 1 : i + 226])
            check(draw, out[i])
            assert out[i] == 294
            answers.add(physical(draw, True))
        assert answers == set(fillings())
        print("Recovered all eight scored draws")
    elif data:
        raise AssertionError(f"Unexpected solution at {target}\n{data}")
    return totals


def main(a):
    if a.case == "check":
        sample = trial("294", 6)
        assert len(sample) == 8
        assert test(a.reserve, sample, 6, 295, a.workers)[16:21] == [
            15940,
            4441,
            307,
            3889,
            0,
        ]
        test(a.reserve, sample, 6, 294, a.workers)
        test(a.reserve, trial("294", 5)[:1], 5, 294, a.workers)
        assert test(a.reserve, [survivor()], 5, 300, a.workers, True) == (30, 5)
    elif a.case == "release":
        assert test(a.reserve, [survivor()[:20]], 4, 300, a.workers, True) == (61, 22)
    elif a.case == "trial":
        for name in a.names or TRIALS:
            frames = trial(name, 5)
            assert len(frames) == TRIALS[name]
            print(name, flush=True)
            test(a.reserve, frames, 5, 295, a.workers)
    else:
        if not a.cycle:
            raise SystemExit("Pass the cycle5 binary with --cycle")
        for name in a.names or ROWS:
            f = cycles(a.cycle, name)
            print(name, flush=True)
            if a.case == "perfect":
                assert test(a.reserve, f, 5, 300, a.workers, True) == (
                    (30, 5) if name == "34445" else (0, 0)
                )
            else:
                test(a.reserve, f, 5, 298, a.workers)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("reserve", type=lambda f: Path(f).resolve())
    parser.add_argument("case", choices=["check", "trial", "perfect", "release", "two"])
    parser.add_argument("names", nargs="*")
    parser.add_argument("--cycle", type=lambda f: Path(f).resolve())
    parser.add_argument("--workers", type=int, default=8)
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    main(parser.parse_args())
