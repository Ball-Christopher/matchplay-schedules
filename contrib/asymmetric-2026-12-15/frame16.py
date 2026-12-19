"""Construct 16+9 draws by developing two four-week starts and filling nine routes.

frame16.cpp generates the two starts. routes9.cpp supplies the routes.
All labels here are zero-based until decode() builds the scored draw.
"""

import subprocess
import sys
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
from pathlib import Path

from pynauty import Graph, certificate

from rows8 import mul
from three_weeks import solve
from trial_quads import scores
from two_weeks import check

R = range(9, 25)


def extract(line):
    kind, *a = map(int, line.split())

    def g(m, h):
        return tuple(
            sorted(
                x ^ h if not kind else x // 4 * 4 + (x + h) % 4
                for x in range(16)
                if m >> x & 1
            )
        )

    return [[g(m, h) for m in a[j : j + 7]] for j in [0, 7] for h in range(4)] + [
        [g(m, 0) for m in a[14:]]
    ]


def cert(w):
    cols = [set(range(16)), set(range(16, 24)), {24}, set(range(25, 85))]
    D = {}
    k = 25
    for i, week in enumerate(w):
        for g in week:
            D[k] = [*g, 16 + i]
            k += 1
    assert k == 85
    return certificate(Graph(k, adjacency_dict=D, vertex_coloring=cols))


def pcert(w, p):
    cols = [set(range(16)), set(range(16, 24)), {24}, set(), set(), set()]
    D = {}
    k = 25
    for i, week in enumerate(w):
        for j, g in enumerate(week):
            D[k] = [*(x - 9 for x in g), 16 + i]
            cols[3 + (1 + p[i].index(j) if i < 8 and j in p[i] else 0)].add(k)
            k += 1
    assert k == 85
    return certificate(Graph(k, adjacency_dict=D, vertex_coloring=cols))


def cases(w):
    def rec(wk, a, b, p):
        if wk == 8:
            if a == b == set(R):
                yield p
            return
        for i, g in enumerate(w[wk]):
            if len(g) != 2 or a.intersection(g):
                continue
            for j, h in enumerate(w[wk]):
                if j == i or len(h) > 3 or b.intersection(h):
                    continue
                yield from rec(wk + 1, a.union(g), b.union(h), p + [(i, j)])

    return list(rec(0, set(), set(), []))


def find(base, seq, need):
    """Fill the scores on the nine or thirteen remaining players. Only a meeting between two of
    these players may go unscored. Track which low nights have
    been spent, and the outstanding diamond, star/paw and paths."""

    H = set(range(len(seq)))
    nq = (len(seq) - 5) // 4
    W = []
    assert nq in (1, 2)
    for i in range(8):
        for j, r in enumerate(base[i]):
            a = tuple(x for x in H if seq[x][i] == j)
            if a:
                W.append((a, len(r)))
    W.sort(key=lambda g: (len(g[0]) + g[1], -len(g[0])))
    future = [set() for g in range(len(W) + 1)]
    for i in reversed(range(len(W))):
        future[i] = future[i + 1] | set(combinations(W[i][0], 2))

    def dfs(i, one, two, d, s, t, scores, selected):

        if len(scores | future[i]) + 6 * nq + 4 < need:
            return
        if (
            i
            and len(W[i - 1][0]) + W[i - 1][1] == 4
            and len(H - one - two) > d * 2 + s * 3
        ):
            return
        if i == len(W):
            if one | two != H:
                return
            # Last week. Players in a need degree one, those in b
            # need degree two, and c must play a full three.
            b = one - two
            a = two - one
            c = one & two
            if t > 1 or d + s > nq:
                return
            if (
                len(a) != 2 + 2 * t + (3 if star else 1) * s
                or len(b) != 3 - 2 * t + 2 * d + (0 if star else 2) * s
            ):
                return
            # Numbers needing degree one, two and three in each final group.
            high1 = 3 if star else 1
            shapes = (
                [(high1, 3 - high1, 1)] * s
                + [(0, 2, 2)] * d
                + [(0, 0, 4)] * (nq - d - s)
                + [(2, 0, 0), (2 * t, 3 - 2 * t, 0)]
            )

            def place(j, a, b, c, sc, needed, tail):
                if len(sc) + needed < need:
                    return
                if j == len(shapes):
                    yield len(sc), selected, tail
                    return
                x, y, z = shapes[j]
                for aa in combinations(sorted(a), x):
                    for bb in combinations(sorted(b), y):
                        for cc in combinations(sorted(c), z):
                            if j and shapes[j] == shapes[j - 1] and cc < tail[-1][0]:
                                continue
                            q = tuple(sorted(aa + bb + cc))
                            es = set(combinations(q, 2))
                            if z == 1:
                                es -= set(combinations(sorted(aa + bb), 2))
                                es.update(combinations(bb, 2))
                            elif z == 2:
                                es -= set(combinations(bb, 2))
                            elif z == 0 and y == 1:
                                es -= set(combinations(aa, 2))
                            yield from place(
                                j + 1,
                                a - set(aa),
                                b - set(bb),
                                c - set(cc),
                                sc | es,
                                needed - len(es),
                                tail + [(q, es)],
                            )

            yield from place(
                0, a, b, c, scores, 6 * nq + 4 - d - (2 + star) * s - t, []
            )
            return
        g, n = W[i]
        h = len(g) + n
        e = set(combinations(g, 2))
        if h == 4:
            yield from dfs(i + 1, one, two, d, s, t, scores | e, selected + [(g, e)])
            if d:
                for x, y in e:
                    if not two.intersection([x, y]):
                        yield from dfs(
                            i + 1,
                            one,
                            two | {x, y},
                            d - 1,
                            s,
                            t,
                            scores | (e - {(x, y)}),
                            selected + [(g, e - {(x, y)})],
                        )
            if s:
                for leaves in combinations(g, 3):
                    for a in [leaves] if star else combinations(leaves, 1):
                        b = set(leaves) - set(a)
                        if one.intersection(a) or two.intersection(b):
                            continue
                        kept = e - set(combinations(leaves, 2))
                        kept.update(combinations(sorted(b), 2))
                        yield from dfs(
                            i + 1,
                            one.union(a),
                            two | b,
                            d,
                            s - 1,
                            t,
                            scores | kept,
                            selected + [(g, kept)],
                        )
        elif h == 3:
            if not two.intersection(g):
                yield from dfs(
                    i + 1, one, two | set(g), d, s, t, scores | e, selected + [(g, e)]
                )
            if t:
                for ends in combinations(g, 2):
                    middle = set(g) - set(ends)
                    if one.intersection(ends) or two.intersection(middle):
                        continue
                    kept = e - {ends}
                    yield from dfs(
                        i + 1,
                        one.union(ends),
                        two | middle,
                        d,
                        s,
                        t - 1,
                        scores | kept,
                        selected + [(g, kept)],
                    )
        else:
            assert h == 2
            if not one.intersection(g):
                yield from dfs(
                    i + 1, one | set(g), two, d, s, t, scores | e, selected + [(g, e)]
                )

    for star in [0, 1]:
        yield from dfs(0, set(), set(), 1, 1, 3 - star, set(), [])


def decode(frame, seq, selected, tail, n, rep=0):
    a_scores = {
        (i, j): tuple(x for x, r in enumerate(seq) if r[i] == j)
        for i, w in enumerate(frame[:8])
        for j in range(len(w))
    }
    order = sorted(
        (k for k, g in a_scores.items() if g),
        key=lambda k: (len(a_scores[k]) + len(frame[k[0]][k[1]]), -len(a_scores[k])),
    )
    assert len(order) == len(selected)
    withheld = set()
    for k, (g, edges) in zip(order, selected):
        assert g == a_scores[k]
        for x, y in set(combinations(g, 2)) - edges:
            withheld.add((*k, x, y))
    draw = []
    for i, w in enumerate(frame):
        row = []
        for j, g in enumerate(w):
            allplayers = a_scores.get((i, j), ()) + g
            row.append(
                tuple(
                    (x + 1, y + 1)
                    for x, y in combinations(allplayers, 2)
                    if (i, j, x, y) not in withheld
                )
            )
        draw.append(row)
    for g, edges in tail:
        draw[-1].append(tuple(sorted((x + 1, y + 1) for x, y in edges)))
    assert all(x < y for w in draw for g in w for x, y in g)
    check(draw, n + 300 - len(seq) * (len(seq) - 1) // 2 - rep)
    return draw


def measure(draw):
    counts = Counter(e for w in draw for g in w for e in g)
    absent = set(combinations(range(1, 26), 2)) - counts.keys()
    missed = Counter(x for e in absent for x in e)
    return (
        len(counts),
        25 - len(missed),
        max(counts.values()),
        max(missed.values(), default=0),
        tuple(sorted(missed.values())),
    )


def physical(draw, score=False):
    """The incidence graph of players, weeks, groups, and optionally
    scored edges in incomplete groups. Pad shorter prefixes by isolates."""

    c = [set(range(25)), set(range(25, 34)), set(range(34, 97)), set()]
    adj = {}
    k = 34
    n = 97
    for i, w in enumerate(draw):
        for g in w:
            adj[k] = [i + 25, *{x - 1 for e in g for x in e}]
            if score and len(g) != len(adj[k][1:]) * (len(adj[k]) - 2) // 2:
                for x, y in g:
                    adj[n] = [x - 1, y - 1, k]
                    c[-1].add(n)
                    n += 1
            k += 1
    return certificate(
        Graph(n, adjacency_dict=adj, vertex_coloring=[x for x in c if x])
    )


def special(quaternion):
    if quaternion:
        # Two rows of eight yielding both independent 292 trials.
        groups = [(0,), (1, 2, 4), (3, 8, 10), (5, 11, 12), (6, 13), (7, 9), (14, 15)]
        frame = [
            [tuple(sorted(x // 8 * 8 + mul(1, h, x % 8) for x in g)) for g in groups]
            for h in range(8)
        ]
        return frame + [[tuple(i + 4 * j for j in range(4)) for i in range(4)]]
    # Four rows of four in the winning 293 construction. Row starts
    # are the two partitions before filling vacant seats.
    left = [(0, 5, 8), (1, 12), (2, 14), (3, 10), (4, 7, 13), (6, 11), (9, 15)]
    right = [(0,), (1, 4), (2, 3, 8, 12), (5, 11), (6, 10, 13), (7, 15), (9, 14)]
    frame = [
        [tuple(sorted(x // 4 * 4 + (x + h) % 4 for x in g)) for g in row]
        for row in [left, right]
        for h in range(4)
    ]
    return frame + [[(0, 2, 4, 6), (1, 3, 5, 7), (8, 9, 10, 11), (12, 13, 14, 15)]]


def inputs(mode):
    if mode != "all":
        yield special(mode == "quaternion")
        return
    for line in sys.stdin:
        yield extract(line)


def templates(mode):
    # Quotient first by the partition alone, then with distinguished
    # pair and trio groups. The last week is always distinguished.
    seen = set()
    roles = set()
    for frame in inputs(mode):
        key = cert(frame)
        if key in seen:
            continue
        seen.add(key)
        assert all(sorted(sum(w, ())) == list(range(16)) for w in frame)
        assert len({e for w in frame for g in w for e in combinations(g, 2)}) == 120
        w = [[tuple(x + 9 for x in g) for g in row] for row in frame]
        for j, p in enumerate(cases(w)):
            if not any(len(w[k][b]) == 1 for k, (a, b) in enumerate(p)):
                continue
            code = pcert(w, p)
            if code in roles:
                continue
            roles.add(code)
            yield len(seen) - 1, j, w, p
    print("frames", len(seen), "pair/trio assignments", len(roles), flush=True)
    if mode == "all":
        assert (len(seen), len(roles)) == (362, 1069)


def search(job):
    binary, target, cap, (i, j, w, p) = job
    row = "".join(
        " ".join(map(str, [a, b, *[sum(1 << (x - 9) for x in g) for g in w[k]]])) + "\n"
        for k, (a, b) in enumerate(p)
    )
    result = subprocess.run(
        [binary, str(cap), str(target)],
        input=row,
        text=True,
        capture_output=True,
        check=True,
    )
    histogram = list(map(int, result.stderr.splitlines()[-1].split()))
    assert len(histogram) == cap + 1
    draws = []
    for line in result.stdout.splitlines():
        rep, _d, *m = map(int, line.split())
        assert len(m) == 9 and all(x.bit_count() == 8 for x in m)
        seq = [
            tuple(((x >> (7 * k)) & 127).bit_length() - 1 for k in range(8)) for x in m
        ]
        for n, v, t in find(w[:8], seq, target - 264 + rep):
            draw = decode(w, seq, v, t, n, rep)
            assert measure(draw)[0] >= target
            draws.append(draw)
    return (i, j), histogram, len(result.stdout.splitlines()), draws


def repairs(data, binary, workers, target):
    jobs = []
    seen = set()
    for i, draw in enumerate(data):
        for keep in combinations(range(9), 6):
            fixed = [draw[j] for j in keep]
            key = physical(fixed, True)
            if key in seen:
                continue
            seen.add(key)
            for kind in ("1113", "1223"):
                jobs.append((binary, (i, keep), fixed, kind, target))
    print("repair tests", len(jobs), flush=True)
    count = Counter()
    with ProcessPoolExecutor(workers) as pool:
        for status in pool.map(solve, jobs):
            if isinstance(status, tuple):
                print("improvement", status, flush=True)
                status = "found"
            count[status] += 1
    print("repairs", target, count)


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=("cyclic", "quaternion", "all"))
    p.add_argument("routes", type=lambda s: Path(s).resolve())
    p.add_argument("--workers", type=int, default=5)
    p.add_argument("--repair", type=lambda s: Path(s).resolve())
    a = p.parse_args()
    q = a.mode == "quaternion"
    target = 292 if q else 293
    cap = 5 if q else 7
    jobs = [(a.routes, target, cap, t) for t in templates(a.mode)]
    seen = {}
    counts = Counter()
    survivors = 0
    with ProcessPoolExecutor(a.workers) as pool:
        for k, h, n, draws in pool.map(search, jobs):
            counts.update(dict(enumerate(h)))
            survivors += n
            if draws:
                print("hit", k, len(draws), flush=True)
            for draw in draws:
                seen.setdefault(physical(draw, True), draw)
    print("route covers by repeats", counts, "passed", survivors)
    data = list(seen.values())
    print(
        "physical",
        len({physical(d) for d in data}),
        "scored",
        len(data),
        Counter(measure(d) for d in data),
    )
    for trial in ("292c", "292d") if q else ("293", "293b"):
        assert physical(scores(trial), True) in seen, trial
        print("recovered", trial)
    if q:
        families = [[d for d in data if measure(d)[1] == n] for n in [18, 13]]
        assert [len(f) for f in families] == [40, 24] and len(data) == 64
    else:
        assert len(data) == 16 and max(measure(d)[0] for d in data) == 293
        families = [data]
    if a.repair:
        for f in families:
            repairs(f, a.repair, a.workers, target + 1)


if __name__ == "__main__":
    main()
