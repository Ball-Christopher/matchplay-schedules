"""Compare random and ranked trades or check a stream of 12-player layouts.

Build routes13, trades and sample_triples into the directory given on the
command line. Input lines follow the 59-mask format of paired.py.
"""

import subprocess
import sys
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from io import StringIO
from itertools import islice
from pathlib import Path
from random import Random

from pynauty import certificate

from frame16 import measure, physical
from paired import graph, reduce_frames, run, unpack
from trial_quads import scores


def key(line):
    return sha256(certificate(graph(*unpack(line, 12), 12))).digest()


def command(args, lines=()):
    return subprocess.run(
        args, input="".join(lines), capture_output=True, text=True, check=True
    )


def scan(job):
    binary, lines = job
    res = command([binary, "0", "294", "stats"], lines)
    counts = res.stderr.splitlines()
    n, covers, sets = map(int, counts.pop().split())
    assert n == len(lines) == len(counts) and sets == len(res.stdout.splitlines())
    stats = []
    for i, row in enumerate(counts):
        k, p, c, s = map(int, row.split())
        assert i == k
        stats.append((p, c, s))
    assert sum(c for _, c, _ in stats) == covers and sum(s for _, _, s in stats) == sets
    return stats


def inspect(args, rows, details=False):
    """Bound memory on the multi-million case runs. Recheck all distinct
    survivors with the independent Python checks on routes and scores."""
    source = iter(rows)
    totals = Counter()
    hits = {}
    bins = Counter()
    report = []
    with ThreadPoolExecutor(args.workers) as pool:
        while True:
            lines = list(islice(source, 4096 * args.workers))
            if not lines:
                break
            chunks = [
                (args.tools / "routes13", lines[i : i + 4096])
                for i in range(0, len(lines), 4096)
            ]
            for (_, chunk), stats in zip(chunks, pool.map(scan, chunks)):
                if details:
                    report.extend(stats)
                for line, (p, c, s) in zip(chunk, stats):
                    totals["tested"] += 1
                    totals["small groups"] += c
                    totals["seatings"] += s
                    bins[min(p // 20, 5), bool(s)] += 1
                    if s:
                        hits.setdefault(key(line), line)
                        totals["survivors"] += 1
    print(dict(totals), "distinct survivors", len(hits), flush=True)
    print(
        "route bins from 0 to 100+ in steps of 20, tested and survived",
        [(bins[i, 0] + bins[i, 1], bins[i, 1]) for i in range(6)],
    )
    if hits:
        _, passed, n, draws = run(
            (12, args.tools / "routes13", False, list(hits.values()))
        )
        print(
            "unique layouts gave",
            passed[0],
            "seatings and",
            n,
            "finishes, distinct draws",
            Counter(measure(d)[0] for d in draws.values()),
        )
        if draws:
            print(
                "recovers saved draws",
                all(physical(scores(t), True) in draws for t in ("294", "294b")),
            )
            for d in draws.values():
                if measure(d)[0] > 294:
                    print("improvement", d)
    return list(hits.values()), report


def winning_sizes(line):
    masks = list(map(int, line.split()))
    return sorted(
        sorted(m.bit_count() for m in masks[i : i + 7]) for i in range(0, 56, 7)
    ) == ([[0] + [2] * 6] * 4 + [[1] * 3 + [2] * 3 + [3]] * 4)


def pilot(args):
    base = list(reduce_frames(12, False))
    assert len(base) == 61210
    print("reference", flush=True)
    parents, _ = inspect(args, base)
    assert len(parents) == 261
    seen = {key(s) for s in base}
    choose = Random(args.parents)
    rank = Random(args.ties)
    tests = []
    labels = []
    for name, group in [
        ("all", base),
        ("passed", parents),
        ("sizes", list(filter(winning_sizes, base))),
    ]:
        for i, line in enumerate(choose.sample(group, 200)):
            result = command([args.tools / "trades", "3"], [line])
            options = []
            for child in result.stdout.splitlines(keepends=True):
                k = key(child)
                if k not in seen:
                    seen.add(k)
                    options.append(child)
            if not options:
                continue
            sizes = command([args.tools / "routes13", "0", "294", "count"], options)
            weights = list(map(int, sizes.stdout.split()))
            assert len(weights) == len(options)
            candidates = list(zip(weights, options))
            rank.shuffle(candidates)
            rand = set(candidates[:16])
            best = set(sorted(candidates, key=lambda v: -v[0])[:16])
            for pair in candidates:
                if args.audit or pair in rand or pair in best:
                    tests.append(pair[1])
                    labels.append((name, i, pair[0], pair in rand, pair in best))
        print(name, "seen", len(seen), flush=True)
    print("all alternatives" if args.audit else "combined sample")
    _, stats = inspect(args, tests, True)
    count = Counter()
    successful = set()
    alternatives = Counter()
    survived = Counter()
    for (name, i, p, a, b), (q, c, s) in zip(labels, stats, strict=True):
        assert p == q
        alternatives[name, i] += 1
        survived[name, i] += int(s > 0)
        for method, include in [("random", a), ("ranked", b)]:
            if include:
                count[name, method, "tried"] += 1
                count[name, method, "choices"] += c
                count[name, method, "passed"] += int(s > 0)
                if s:
                    successful.add((method, name, i))
    if args.audit:
        expected = sum(min(n, 16) * survived[k] / n for k, n in alternatives.items())
        print("expected random survivors", expected)
        print(
            "parent selections with any survivor", sum(v > 0 for v in survived.values())
        )
    print(count)
    print("parent selections with survivors", Counter(m for m, _, _ in successful))


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=["pilot", "stream", "unique", "varied", "follow"])
    p.add_argument("tools", type=lambda s: Path(s).resolve())
    p.add_argument("--workers", type=int, default=8)
    p.add_argument(
        "--seed", type=int, default=1725, help="random starts in varied mode"
    )
    p.add_argument(
        "--parents", type=int, default=251217, help="pilot parent sample seed"
    )
    p.add_argument(
        "--ties",
        type=int,
        default=170025,
        help="pilot random selection and tie-break seed",
    )
    p.add_argument(
        "--audit",
        action="store_true",
        help="check every alternative from the sampled pilot parents",
    )

    p.add_argument("--samples", type=int, default=5000)
    p.add_argument("--save", type=Path, help="write distinct surviving layouts")
    args = p.parse_args()
    if args.workers < 1 or args.samples < 1:
        p.error("workers and samples must be positive")
    if args.mode == "pilot":
        pilot(args)
        return
    if args.mode == "varied":
        hits = []
        for k in range(5, 9):
            print("triple weeks", k, flush=True)
            data = command(
                [
                    args.tools / "sample_triples",
                    str(k),
                    str(args.seed),
                    str(args.samples),
                    "32",
                ]
            )
            h, _ = inspect(args, data.stdout.splitlines(keepends=True))
            hits.extend(h)
    else:
        source = sys.stdin
        if args.mode == "follow":
            data = command([args.tools / "trades", "4"], sys.stdin)
            print("raw changes", data.stdout.count("\n"))
            source = StringIO(data.stdout)
        rows = source if args.mode == "stream" else reduce_frames(12, False, source)
        hits, _ = inspect(args, rows)
    if args.save:
        args.save.write_text("".join(hits))


if __name__ == "__main__":
    main()
