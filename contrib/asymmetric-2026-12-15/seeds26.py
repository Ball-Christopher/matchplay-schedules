"""Enumerate two fixed weeks of a threefold eight-week opening on 26.

Match each successive pair of moving triples by the same coordinate.
Reserve the last two matchings for the rotating weeks.
"""

from itertools import combinations, permutations, product


def bit(x):
    return 1 << x


def rot(x, i):
    return x // 3 * 3 + (x + i) % 3 if x < 24 else x


def mask(g):
    return sum(map(bit, g))


def starter(s1, s2):
    # Pair s1 with s2. Each fixed player takes a whole triple. A transversal
    # of the remaining four triples supplies three further foursomes.

    for a, b in permutations(sorted(set(range(8)) - {s1, s2}), 2):
        left = sorted(set(range(8)) - {a, b, s1, s2})
        for z in product(range(3), repeat=3):
            yield a, b, tuple(3 * x + y for x, y in zip(left, (0, *z)))


def wk(q):
    a, b, g = q
    return [(24, *range(3 * a, 3 * a + 3)), (25, *range(3 * b, 3 * b + 3))] + [
        tuple(rot(x, i) for x in g) for i in range(3)
    ]


def key(g):
    return min(tuple(sorted(rot(x, t) for x in g)) for t in range(3))


def generate():
    # Generate equivalent seeds. The flag exchanges the first two weeks.
    def maps():
        idx = list(range(26))
        yield idx[:24] + [25, 24], False
        yield [rot(x, x) for x in idx], False  # negate all coordinates mod 3
        for y in range(4):
            yield [rot(x, 1) if x // 6 == y else x for x in idx], False
            yield (
                [
                    x + 3 if x // 3 == 2 * y else x - 3 if x // 3 == 2 * y + 1 else x
                    for x in idx
                ],
                False,
            )
        yield idx[6:12] + idx[:6] + idx[12:], True
        yield idx[:12] + idx[18:24] + idx[12:18] + idx[24:], False

    def move(t, p):
        a, b, g = t
        return (
            (p[3 * a] // 3, p[3 * b] // 3)
            if p[24] == 24
            else (p[3 * b] // 3, p[3 * a] // 3)
        ) + (key([p[x] for x in g]),)

    row1 = list(starter(0, 1))
    row2 = list(starter(2, 3))
    group = [({s: move(s, p) for s in row1 + row2}, flip) for p, flip in maps()]
    seen = set()
    ban = {key((x, x + 3)) for x in range(0, 24, 6)}

    def ok(t):
        return not ban & {key(e) for e in combinations(t[2], 2)}

    for a, b in product(filter(ok, row1), filter(ok, row2)):
        if (a, b) in seen or len({*a[:2], *b[:2]}) < 4:
            continue
        if {key(e) for e in combinations(a[2], 2)} & {
            key(e) for e in combinations(b[2], 2)
        }:
            continue
        stack = [(a, b)]
        seen.add((a, b))
        while stack:
            x, y = stack.pop()
            for p, f in group:
                z = (p[y], p[x]) if f else (p[x], p[y])
                if z not in seen:
                    stack.append(z)
                    seen.add(z)
        yield wk(a) + wk(b)


if __name__ == "__main__":
    seeds = list(generate())
    assert len(seeds) == 29
    for g in seeds:
        print(*map(mask, g))
