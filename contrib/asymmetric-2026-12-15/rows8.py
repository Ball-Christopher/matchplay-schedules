"""Search the three rows of eight. Labels are zero-based until output."""

import subprocess
import sys
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from itertools import combinations, permutations
from pathlib import Path

from pynauty import Graph, certificate

from finish import score_group
from finish43 import bits
from two_weeks import check


def mul(type, x, y):
    a, b = x % 4, y % 4
    if type == 0:
        return (x + y) % 8
    if type == 1:
        return (x ^ y) ^ (4 if a * b and (a - b) % 3 != 2 else 0)
    if type == 2:
        return (a + b) % 4 | ((x ^ y) & 4)
    if type == 3:
        return (a + (-b if x & 4 else b)) % 4 | ((x ^ y) & 4)
    return x ^ y


def build(row):
    type, a, _c, *base = row

    def block(m, h):
        return tuple(x // 8 * 8 + mul(type, h, x % 8) for x in range(24) if m >> x & 1)

    weeks = [[block(m, h) for m in base] for h in range(8)]
    edges = {tuple(sorted(e)) for w in weeks for g in w for e in combinations(g, 2)}
    free = [tuple(sorted(block(a, h))) + (24,) for h in range(8)]
    assert all(sorted(sum(w, ()) + f) == list(range(25)) for w, f in zip(weeks, free))
    assert len(edges) == 192
    return weeks, free, edges


def starts(lines, blocks=False):
    """The free seats and already scored pairs suffice for fixed weeks.
    For arbitrary rearrangements retain the entire block incidence graph."""
    seen = set()
    cnt = Counter()
    raw = Counter()
    for line in lines:
        row = list(map(int, line.split()))
        raw[row[0]] += 1
        w, f, e = build(row)
        if blocks:
            a = {j + 25: g for j, g in enumerate(g for week in w for g in week)}
            n = 57
        else:
            a = {x: [] for x in range(33)}
            for x, y in e:
                a[x].append(y)
            for i, g in enumerate(f):
                a[25 + i] = g
            n = 33
        key = certificate(
            Graph(
                n, adjacency_dict=a, vertex_coloring=[set(range(25)), set(range(25, n))]
            )
        )
        if key not in seen:
            seen.add(key)
            cnt[row[0]] += 1
            yield row
    print("Raw", raw, "classes", cnt, len(seen), file=sys.stderr)
    assert raw == {0: 4862, 1: 14520, 2: 280}
    assert len(seen) == (589 if blocks else 1359)


def mask(g):
    return sum(1 << int(x) for x in g)


def scores(g, a, b, c):
    roles = tuple((x + 1, 1 if a >> x & 1 else 2 if b >> x & 1 else 3) for x in bits(g))
    shape = "".join(sorted(str(h) for x, h in roles))
    assert shape in {"11", "222", "112", "3333", "2233", "1113", "1223"}
    assert all((c >> x & 1) == (h == 3) for x, h in ((y - 1, d) for y, d in roles))
    return score_group(shape, roles)


def decode(row, text, target):
    w, _f, _e = build(row)
    draw = [
        [tuple(combinations(sorted(x + 1 for x in g), 2)) for g in u] for u in w
    ] + [[]]
    assert len(text.splitlines()) == 9
    for week, line in zip(draw, text.splitlines()):
        a, b, c, *groups = map(int, line.split())
        assert not (a & b or b & c or a & c)
        for m in groups:
            week.append(scores(m, a, b, c))
    n = len({e for w in draw for g in w for e in g})
    check(draw, n)
    assert n >= target
    return n, draw


def generate():
    for a in combinations(range(9), 4):
        for b in combinations(sorted(set(range(9)) - set(a)), 3):
            c = tuple(sorted(set(range(9)) - set(a) - set(b)))
            yield a, b, c


def roles(g, shape):
    for ds in sorted(set(permutations(map(int, shape)))):
        r = tuple(zip(g, ds))
        yield r, score_group(shape, r)


@lru_cache(None)
def choices(star):
    # Columns are shape codes, degrees at the nine free seats, and
    # up to ten scores indexed on a 9 x 9 board. 81 is padding.
    import numpy as np

    data = []
    groups = []
    for a, b, c in generate():
        for path in (0, 1):
            for rt, et in roles(b, "112" if path else "222"):
                for k, shape in enumerate(("3333", "2233", "1113" if star else "1223")):
                    for rq, eq in roles(a, shape):
                        d = [1] * 9
                        for v, h in rt + rq:
                            d[v] = h
                        e = [9 * x + y for x, y in (c,) + et + eq]
                        data.append([k, path, *d, *e, *([81] * (10 - len(e)))])
                        groups.append([mask(g) for g in (c, b, a)])
    assert len(data) == 1260 * 4 * (11 if star else 19)
    return np.array(data, dtype=np.int16), np.array(groups, dtype=np.int16)


UNIT = 100_000


@lru_cache(None)
def orbits(t):
    import numpy as np

    shifts = np.array(
        [
            [x // 8 * 8 + mul(t, h, x % 8) if x < 24 else 24 for x in range(25)]
            for h in range(8)
        ]
    )
    value = {}
    codes = {}
    for x, y in combinations(range(25), 2):
        g = min(tuple(sorted((a, b))) for a, b in zip(shifts[:, x], shifts[:, y]))
        codes[x, y] = codes[y, x] = value.setdefault(g, len(value))
    return shifts, codes, len(value)


@lru_cache(None)
def last(t, star):
    import numpy as np

    shifts, codes, n = orbits(t)

    def generate():
        for role in ["11", "222", "112", "3333", "2233", "1113" if star else "1223"]:
            for g in combinations(range(25), len(role)):
                if min(tuple(sorted(s[list(g)])) for s in shifts) < g:
                    continue
                for r, scored in roles(g, role):
                    edges = [codes[e] for e in scored]
                    key = [0] * 18
                    key[len(g) - 1] = 1
                    key[4] = int(role == "112")
                    key[5] = int(role == "2233")
                    key[6] = int(role in ["1223", "1113"])
                    for x, h in r:
                        if x < 24:
                            key[7 + x // 8] += 1
                        if h < 3:
                            key[10 + x // 8 * 2 + h - 1] += 1
                    yield key + [len(edges)] + edges + [n] * (6 - len(edges))

    return np.array(list(generate()), dtype=np.int16)


def early(row, star):
    import numpy as np

    t = row[0]
    _shifts, codes, n = orbits(t)
    _w, f, e = build(row)
    orig = f[0]
    used = {codes[p] for p in e}
    cc = np.array([codes.get((x, y), n) for x in orig for y in orig] + [n])
    size = np.array(
        [
            sum(
                1 for p in combinations(range(25), 2) if codes[p] == i and i not in used
            )
            for i in range(n)
        ]
    )
    q, _ = choices(star)
    counts = np.zeros((len(q), 18), dtype=np.int16)
    counts[:, 0] = 1
    counts[:, 4] = q[:, 1]
    counts[:, 5] = q[:, 0] == 1
    counts[:, 6] = q[:, 0] == 2
    for i, x in enumerate(orig):
        for h in range(2):
            counts[:, 10 + x // 8 * 2 + h] += q[:, 2 + i] == h + 1
    return np.column_stack(
        (counts, (q[:, 11:] != 81).sum(axis=1), cc[q[:, 11:]])
    ).astype(np.int16), size


def matrix(cols, size):
    import numpy as np
    from scipy import sparse

    idx = cols[:, 19:]
    j = np.arange(len(cols))
    valid = idx < len(size)
    mat = sparse.hstack(
        (
            sparse.csr_matrix(cols[:, :18]),
            sparse.csr_matrix(
                (
                    np.ones(valid.sum(), dtype=np.int64),
                    (np.broadcast_to(j[:, None], idx.shape)[valid], idx[valid]),
                ),
                shape=(len(j), len(size)),
            ),
        ),
        format="csr",
    )
    return mat, cols[:, 18].astype(np.int64)


def price(row, star, max_repeats):
    """Find a lower bound on repeats and a budget per three-group filling.
    Round all prices and check every inequality with integer arithmetic."""
    import numpy as np
    from scipy import sparse
    from scipy.optimize import linprog

    a, size = early(row, star)
    b = last(row[0], star)
    assert size.sum() == 108
    # Early fillings, final group counts, paths, diamond, star or paw,
    # final row sizes (extra player implicit), one and two by row and extra.
    quota = [8, 1, 1, 5, 3 - star, 1, 1, 8, 8, 8, 8, 8, 8, 8, 8, 8, 1, 1]
    obj = np.array(quota + list(size), dtype=np.int64)
    ma, ca = matrix(a, size)
    mb, cb = matrix(b, size)
    bounds = [(-10, 10)] * 18 + [(0, int(k > 0)) for k in size]
    # Start with a subset. Add inequalities with negative slack until
    # the integer correction is small or the bound already excludes.
    ids = [
        c - m.dot(np.append(np.zeros(18), size > 0)) <= 1
        for m, c in ((ma, ca), (mb, cb))
    ]
    for i in ids:
        i[::120] = True
    for step in range(40):
        res = linprog(
            -obj,
            sparse.vstack((ma[ids[0]], mb[ids[1]])),
            np.concatenate([ca[ids[0]], cb[ids[1]]]),
            bounds=bounds,
            method="highs-ds",
        )
        assert res.success, res.message
        p = np.rint(res.x * UNIT).astype(np.int64)
        assert np.all((0 <= p[18:]) & (p[18:] <= UNIT * (size > 0)))
        slack = [c * UNIT - m.dot(p) for m, c in [(ma, ca), (mb, cb)]]
        assert all(z.dtype == np.int64 for z in slack)
        v = int(obj @ p) - int(size.sum()) * UNIT
        shifts = [min(0, int(z.min())) for z in slack]
        lower = v + 8 * shifts[0] + 7 * shifts[1]
        if lower > max_repeats * UNIT or lower > v - 100:
            break
        for z, i in zip(slack, ids):
            idx = np.argpartition(z, 100)[:100]
            i[idx[z[idx] < 0]] = True
    return lower, slack[0] - shifts[0]


def search(job):
    from io import StringIO

    import numpy as np

    i, row, star, target, binary = job
    bound, slack = price(row, star, 300 - target)
    budget = (300 - target) * UNIT - bound
    if budget < 0:
        return "priced"
    seats = build(row)[1][0]
    q, gs = choices(star)
    keep = np.flatnonzero(slack <= budget)
    out = StringIO()
    print(row[0], row[1], budget, *row[3:], file=out)
    expand = [mask(seats[j] for j in bits(m)) for m in range(512)]
    masks = q[keep, 2:11]
    weights = 1 << np.array(seats)
    one = (masks == 1) @ weights
    two = (masks == 2) @ weights
    for j, a, b in zip(keep, one, two):
        print(
            int(2 * q[j, 0] + q[j, 1]),
            a,
            b,
            *(expand[x] for x in gs[j]),
            slack[j],
            file=out,
        )
    result = subprocess.run(
        [binary, str(star), str(300 - target)],
        text=True,
        input=out.getvalue(),
        capture_output=True,
        check=True,
    )
    print(
        "case",
        i,
        "star" if star else "paw",
        bound / UNIT,
        "fillings",
        len(keep),
        result.stderr.strip(),
        flush=True,
    )
    if result.stdout.strip() == "excluded":
        return "excluded"
    n, draw = decode(row, result.stdout, target)
    print("found", i, star, n, result.stdout, draw, flush=True)
    return "found"


def regroup(job):
    """Use release.cpp for packings and the existing independent list checker."""
    from check_releases import check as recount
    from check_releases import finish, residual

    binary, line = job
    out = subprocess.run(
        [binary, "1"], input=line, text=True, capture_output=True, check=True
    )
    stats = Counter()
    held = set(map(int, line.split()))
    assert len(held) == 32
    for counts in out.stderr.splitlines()[:-1]:
        drops, *cases = map(int, counts.split())
        assert len(cases) == 4
        for k, n in zip(("starts", "packings", "diamond", "triangles"), cases):
            stats[drops, k] += n
    for row in out.stdout.splitlines():
        drops, *g = map(int, row.split())
        assert len(held.intersection(g)) == 32 - drops
        groups, left, high = residual(g)
        for ntri, tail in finish(left, high):
            n, _, _ = recount(groups, ntri, tail)
            stats[drops, n] += 1
    return stats


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=("reduce", "blocks", "search", "regroup"))
    p.add_argument("--binary", type=lambda x: Path(x).resolve())
    p.add_argument("--target", type=int, default=292, choices=range(280, 301))
    p.add_argument("--workers", type=int, default=6)
    p.add_argument("--cases", nargs="+", type=int)
    a = p.parse_args()
    if a.mode == "regroup":
        assert a.binary
        stats = Counter()
        with ProcessPoolExecutor(a.workers) as pool:
            for result in pool.map(regroup, ((a.binary, line) for line in sys.stdin)):
                stats.update(result)
        print(
            "Dropped groups, filter counts and lists by maximum compatible weeks", stats
        )
        assert stats[0, "starts"] == 589 and stats[1, "starts"] == 589 * 32
        assert not any(
            n for (r, k), n in stats.items() if isinstance(k, int) and k >= 2
        )
    elif a.mode == "search":
        assert a.binary
        rows = [list(map(int, line.split())) for line in sys.stdin]
        jobs = [
            (i, row, s, a.target, a.binary)
            for i, row in enumerate(rows)
            if a.cases is None or i in a.cases
            for s in (1, 0)
        ]
        with ProcessPoolExecutor(a.workers) as pool:
            print(a.target, Counter(pool.map(search, jobs, chunksize=4)))
    else:
        for row in starts(sys.stdin, a.mode == "blocks"):
            if a.mode == "reduce":
                print(*row)
            else:
                print(*(mask(g) for w in build(row)[0] for g in w))


if __name__ == "__main__":
    main()
