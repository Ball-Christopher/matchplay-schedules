"""Complete the 12+13 or 16+9 paired starts, identifying isomorphic draws."""

import subprocess
import sys
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
from pathlib import Path

from pynauty import Graph, autgrp, certificate

from frame16 import decode, find, measure, physical, repairs
from trial_quads import scores


def unpack(line, n):
    """Start files for 16 include pair and trio indices in each early week."""
    values = list(map(int, line.split()))
    if n == 16:
        assert len(values) == 72
        labels = [values[i : i + 2] for i in range(0, 72, 9)]
        groups = [values[i + 2 : i + 9] for i in range(0, 72, 9)]
        groups.append([15 << (4 * i) for i in range(4)])
    else:
        assert len(values) == 59
        groups = [values[i : i + 7] for i in range(0, 59, 7)]
        labels = [[]] * 8
    frame = [[tuple(x for x in range(n) if m >> x & 1) for m in row] for row in groups]
    return frame, labels


def graph(w, labels, n):
    colors = [set(range(n)), set(range(n, n + 8)), {n + 8}, set(), set(), set()]
    d = {}
    for i, row in enumerate(w):
        for j, g in enumerate(row):
            k = n + 9 + len(d)
            d[k] = [*g, n + i]
            s = 1 + labels[i].index(j) if i < 8 and j in labels[i] else 0
            colors[3 + s].add(k)
    return Graph(
        n + 9 + len(d), adjacency_dict=d, vertex_coloring=[v for v in colors if v]
    )


def order_four(G):
    """On 12 players and the first eight weeks, look for a free action of
    a group of order four. Forget automorphisms acting only on empty parts."""
    generators = {tuple(g[:20]) for g in autgrp(G)[0]}
    ident = tuple(range(20))

    def mul(x, y):
        return tuple(x[i] for i in y)

    def free(x):
        return all(i != j for i, j in enumerate(x))

    group = {ident}
    todo = [ident]
    involutions = []
    while todo:
        x = todo.pop()
        if free(x):
            y = mul(x, x)
            if y == ident:
                if any(mul(x, z) == mul(z, x) and free(mul(x, z)) for z in involutions):
                    return True
                involutions.append(x)
            elif free(y) and mul(y, y) == ident:
                return True
        for g in generators:
            y = mul(x, g)
            if y not in group:
                group.add(y)
                todo.append(y)
    return False


def reduce_frames(n, smaller, source=None):
    seen = set()
    if source is None:
        source = sys.stdin
    for line in source:
        w, p = unpack(line, n)
        G = graph(w, p, n)
        key = certificate(G)
        if key in seen:
            continue
        seen.add(key)
        if smaller and not order_four(G):
            continue
        assert all(sorted(sum(row, ())) == list(range(n)) for row in w)
        assert Counter(
            e for row in w for g in row for e in combinations(g, 2)
        ) == Counter(combinations(range(n), 2))
        if n == 16:
            for col in zip(*p):
                assert sorted(x for i, j in enumerate(col) for x in w[i][j]) == list(
                    range(16)
                )
        yield line


def run(job):
    n, binary, one, lines = job
    target = (295 if one else 294) if n == 12 else 293
    args = (
        [binary, str(int(one)), str(target)]
        if n == 12
        else [binary, "7", "293", "batch"]
    )
    result = subprocess.run(
        args, input="".join(lines), capture_output=True, text=True, check=True
    )
    count = list(map(int, result.stderr.split()))
    assert count[0] == len(lines)
    variants = {}
    passed = Counter()
    raw = 0
    m = 25 - n
    for line in result.stdout.splitlines():
        i, *data = map(int, line.split())
        if n == 12:
            r = int(one)
            excess, *masks = data
            assert excess <= 306 - target - r
        else:
            r, distinct, *masks = data
            assert distinct >= target + r - 274
        assert len(masks) == m
        seq = []
        for x in masks:
            bits = [(x >> (7 * j)) & 127 for j in range(8)]
            assert all(v.bit_count() == 1 for v in bits)
            seq.append(tuple(v.bit_length() - 1 for v in bits))
        w, _ = unpack(lines[i], n)
        frame = [[tuple(x + m for x in g) for g in row] for row in w]
        assert all(
            sorted(len(g) + sum(q[i] == j for q in seq) for j, g in enumerate(row))
            == [2, 3] + [4] * 5
            for i, row in enumerate(w[:8])
        )
        assert (
            sum(n - len({x for i, j in enumerate(q) for x in w[i][j]}) for q in seq)
            == r
        )
        passed[r] += 1
        base = 300 - m * (m - 1) // 2 - r
        for k, v, t in find(frame[:8], seq, target - base):
            draw = decode(frame, seq, v, t, k, r)
            assert measure(draw)[0] >= target
            variants.setdefault(physical(draw, True), draw)
            raw += 1
    return Counter(dict(enumerate(count))), passed, raw, variants


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("size", type=int, choices=[12, 16])
    p.add_argument("binary", type=lambda s: Path(s).resolve())
    p.add_argument("--workers", type=int, default=6)
    p.add_argument(
        "--one",
        action="store_true",
        help="on 12, check one cross-set repeat in the order-four family",
    )
    p.add_argument(
        "--one-all",
        action="store_true",
        help="on 12, check one cross-set repeat on all paired starts without fixed players",
    )
    p.add_argument("--repair", type=lambda s: Path(s).resolve())
    a = p.parse_args()
    assert not (a.one or a.one_all) or a.size == 12
    assert not (a.one and a.one_all)
    data = list(reduce_frames(a.size, a.one))
    print("frames", len(data), flush=True)
    assert len(data) == (305 if a.one else 61210 if a.size == 12 else 55120)
    counts = Counter()
    passed = Counter()
    raw = 0
    draws = {}
    with ProcessPoolExecutor(a.workers) as pool:
        jobs = [
            (a.size, a.binary, a.one or a.one_all, data[i :: a.workers])
            for i in range(a.workers)
        ]
        for c, h, k, v in pool.map(run, jobs):
            counts.update(c)
            passed.update(h)
            raw += k
            draws.update(v)
    print(
        "counts",
        [counts[i] for i in range(len(counts))],
        "passed",
        passed,
        "finishes",
        raw,
    )
    print(
        "physical",
        len({physical(d) for d in draws.values()}),
        "scored",
        len(draws),
        Counter(measure(d) for d in draws.values()),
    )
    if a.one_all:
        assert counts[1] == 60407103 and counts[2] == 1378 and not draws
        return
    if a.one:
        assert counts[1] == 425656 and counts[2] == 260 and not draws
        return
    trial = "294" if a.size == 12 else "293"
    for suffix in ("", "b"):
        assert physical(scores(trial + suffix), True) in draws
    if a.size == 12:
        assert counts[1] == 60407103 and counts[2] == 18379 and len(draws) == 6
    else:
        assert sum(passed.values()) == 21885 and len(draws) == 16
    assert max(measure(d)[0] for d in draws.values()) == int(trial)
    if a.repair:
        repairs(list(draws.values()), a.repair, a.workers, int(trial) + 1)


if __name__ == "__main__":
    main()
