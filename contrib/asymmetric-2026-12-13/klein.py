"""Exclude two distinct involutions on a resolvable collection at 25.

Read the five-fixed projections from stationary.py. See unordered.md for
the reduction to three common fixed players and one extra transposition.
"""

import sys
from collections import Counter
from functools import cache
from itertools import combinations

AXES = range(10)
ALL = (1 << 10) - 1
members = [[i for i in AXES if m >> i & 1] for m in range(ALL + 1)]
pairs = {1 << i | 1 << j: 1 << k for k, (i, j) in enumerate(combinations(AXES, 2))}
edges = [
    sum(pairs[1 << i | 1 << j] for i, j in combinations(row, 2)) for row in members
]
triples = [
    sum(1 << ((1 << i) | (1 << j) | (1 << k)) for i, j, k in combinations(row, 3))
    if len(row) <= 4
    else 0
    for row in members
]


def image(m, perm):
    return sum(1 << perm[i] for i in members[m])


def actions(seen, low, rows):
    # One transposition on the five fixed players. Four transpositions
    # and two fixed points on the ten axes. Match axis profiles first.
    profile = [
        (
            low[0] >> i & 1,
            low[1] >> i & 1,
            sum(1 << j for j, s in enumerate(seen) if s >> i & 1),
            sorted((size, x) for size, x, z in rows if z == 1 << i),
        )
        for i in AXES
    ]
    target = sorted(rows)
    for i, j in combinations(range(5), 2):
        if seen[i].bit_count() != seen[j].bit_count():
            continue
        p = list(range(5))
        p[i], p[j] = j, i
        if sorted((size, image(x, p)) for size, x, z in rows if not z) != sorted(
            (size, x) for size, x, z in rows if not z
        ):
            continue
        goals = [
            (a, b, image(y, p), sorted((size, image(x, p)) for size, x in groups))
            for a, b, y, groups in profile
        ]
        if sorted(goals) != sorted(profile):
            continue
        perm = [-1] * 10

        def rec(fixed, p=p, perm=perm, goals=goals):
            if fixed > 2:
                return
            if -1 not in perm:
                if (
                    fixed == 2
                    and sorted(
                        (size, image(x, p), image(z, perm)) for size, x, z in rows
                    )
                    == target
                ):
                    yield tuple(p), tuple(perm)
                return
            u = perm.index(-1)
            for v in range(u, 10):
                if perm[v] < 0 and profile[v] == goals[u]:
                    perm[u] = v
                    perm[v] = u
                    yield from rec(fixed + (u == v))
                    perm[u] = perm[v] = -1

        yield from rec(0)


@cache
def split(m):
    if not m:
        return [()]
    assert m.bit_count() % 3 == 0
    head, *tail = members[m]
    groups = []
    for x, y in combinations(tail, 2):
        q = (1 << head) | (1 << x) | (1 << y)
        groups.extend((q, *rest) for rest in split(m ^ q))
    return groups


def add_cliques(blocks, blocked):
    # Masks of covered edges, saturated edges and used triples.
    used = both = clash = 0
    for q in blocks:
        if edges[q] & (both | blocked) or triples[q] & clash:
            return None
        both |= edges[q] & used
        used |= edges[q]
        clash |= triples[q]
    return used, both, clash


def search(players, axes, seen, low, rows, need, count):
    # No exchanged path remains at this stage. Allow arbitrary trios
    # and pairs in the projection, even ignoring the second symmetry.
    blocked = sum(edges[z] for _, _, z in rows)
    perm = [image(m, axes) for m in range(ALL + 1)]
    mixed = []
    for i, j in enumerate(players):
        if j < i:
            continue
        options = []
        for blocks in split(ALL ^ seen[i]):
            other = tuple(perm[q] for q in blocks)
            if i == j and set(other) != set(blocks):
                continue
            data = add_cliques(blocks if i == j else blocks + other, blocked)
            if data:
                options.append(data)
        mixed.append(options)
    mixed.sort(key=len)

    def finish(once, both, clash):
        count["high"] += 1
        for triangles in split(ALL ^ low[1]):
            if any(edges[q] & both or triples[q] & clash for q in triangles):
                continue
            scored = sum(edges[q] for q in triangles)
            if (scored | once).bit_count() != 45:
                continue
            free = ALL ^ low[0]
            for m, e in pairs.items():
                if (both | (scored & once)) & e:
                    continue
                if m & free != m:
                    break
                free ^= m
            else:
                if not free:
                    raise AssertionError("surviving collection")

    def choose_mixed(k, once, both, clash):
        if k == len(mixed):
            finish(once, both, clash)
            return
        for used, twice, t in mixed[k]:
            if used & both or twice & once or t & clash:
                continue
            choose_mixed(k + 1, once | used, both | twice | (once & used), clash | t)

    # All orbits of projected mover-only full foursomes under the
    # second symmetry. An orbit consumes one or two seats at each axis.
    options = [[] for _ in AXES]
    for m in range(ALL + 1):
        if m.bit_count() != 4 or perm[m] < m:
            continue
        if perm[m] == m and any(axes[j] == j for j in members[m]):
            continue
        blocks = [m] if perm[m] == m else [m, perm[m]]
        data = add_cliques(blocks, blocked)
        if not data:
            continue
        union = m | perm[m]
        overlap = m & perm[m] if len(blocks) > 1 else 0
        for j in members[union]:
            options[j].append((union, overlap, *data))

    def choose_pure(once, both, clash, available, j=-1, start=0):
        if not available:
            count["pure"] += 1
            choose_mixed(0, once, both, clash)
            return
        if j < 0:
            j = max(members[available], key=lambda i: (axes[i] == i, need[i]))
        for idx in range(start, len(options[j])):
            union, overlap, used, twice, t = options[j][idx]
            if union & ~available or used & both or twice & once or t & clash:
                continue
            if any(need[i] < 2 for i in members[overlap]):
                continue
            rest = available
            for i in members[union]:
                need[i] -= 1 + (overlap >> i & 1)
                if not need[i]:
                    rest ^= 1 << i
            choose_pure(
                once | used,
                both | twice | (once & used),
                clash | t,
                rest,
                j if need[j] else -1,
                idx + 1 if need[j] else 0,
            )
            for i in members[union]:
                need[i] += 1 + (overlap >> i & 1)

    choose_pure(blocked, blocked, 0, sum(1 << i for i, x in enumerate(need) if x))


def run(source):
    count = Counter()
    for line in source:
        h = list(map(int, line.split()))
        assert h[0] == 5
        if h[2] > 28:
            continue
        low = h[7:9]
        seen = h[9:14]
        rows = list(zip(*[iter(h[15:])] * 3, strict=True))
        assert len(rows) == h[14]
        need = [
            2
            + sum(z >> j & 1 for z in seen + low)
            - sum(z >> j & 1 for _, _, z in rows)
            for j in AXES
        ]
        for players, axes in actions(seen, low, rows):
            count["actions"] += 1
            if any(x % 2 for j, x in enumerate(need) if axes[j] == j):
                continue
            count["even"] += 1
            assert h[5] == 0
            search(players, axes, seen, low, rows, need, count)
    print(count)
    assert count["high"]


if __name__ == "__main__":
    run(sys.stdin)
