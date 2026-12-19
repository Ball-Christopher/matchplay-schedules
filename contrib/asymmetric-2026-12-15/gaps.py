"""Rebuild nine seats in every week for each saved 42-group opening."""

from collections import Counter
from itertools import combinations, product
from pathlib import Path

roster = frozenset(range(25))
pairs = frozenset(combinations(roster, 2))


def edges(g):
    return frozenset(combinations(sorted(g), 2))


def rotate(g, s):
    return frozenset((x // 3 * 3 + (x + s) % 3 if x < 24 else x) for x in g)


def starts(line):
    v = [frozenset(x for x in roster if m >> x & 1) for m in map(int, line.split())]
    assert len(v) == 18
    rows = [v[:7], v[7:14], v[14:]]
    rows = [[g for g in r if len(g) == 4] for r in rows]
    assert list(map(len, rows)) == [5, 5, 4]
    allgroups = [rotate(g, s) for r in rows for s in range(3) for g in r]
    assert len(set().union(*(edges(g) for g in allgroups))) == 42 * 6
    assert max(Counter(x for g in allgroups for x in g).values()) <= 7
    for i, j in product(range(5), repeat=2):
        yield [
            [rotate(g, s) for k, g in enumerate(r) if k != drop]
            for r, drop in zip(rows, [i, j, None])
            for s in range(3)
        ]


def groups(g):
    """Generate each permitted shape and scoring on a given set."""
    e = edges(g)
    if len(g) == 2:
        yield "pair", e
    if len(g) == 3:
        yield "triangle", e
        for p in e:
            yield "path", e - {p}
    if len(g) == 4:
        yield "full", e
        for p in e:
            yield "diamond", e - {p}
        for c in g:
            star = frozenset(p for p in e if c in p)
            yield "star", star
            for p in e - star:
                yield "paw", star | {p}


def options(free, left, forced, low):
    quads = []
    for row in combinations(sorted(free), 4):
        if low.intersection(row) == set(row):
            continue
        for shape, s in groups(row):
            if not s <= left:
                continue
            if any(sum(x in e for e in s) == 3 for x in low.intersection(row)):
                continue
            quads.append((shape, s, free.difference(row)))
    for shape, s, rest in quads:
        for p in edges(rest) & left:
            for name, t in groups(rest.difference(p)):
                if not t <= left:
                    continue
                scored = s | t | {p}
                if not forced <= scored:
                    continue
                d = Counter(x for e in scored for x in e)
                yield (
                    shape,
                    name,
                    scored,
                    {x for x in d if d[x] == 1},
                    {x for x in d if d[x] == 2},
                )


def check(weeks):
    free = [roster.difference(*w) for w in weeks]
    assert all(len(g) == 9 for g in free)
    left = pairs.difference(*(edges(g) for w in weeks for g in w))
    times = Counter(p for g in free for p in edges(g))
    if left - times.keys():
        return "no shared week"
    low = {x for x in roster if sum(x in g for g in free) == 2}
    forced = {p for p in left if times[p] == 1}
    rows = []
    for g in free:
        opts = list(options(g, left, forced & edges(g), low))
        if not opts:
            return "empty week"
        rows.append(opts)
    rows.sort(key=len)

    def fit(i, used, one, two, remaining):
        if i == 9:
            return used == left and one == two == roster
        for shape, name, scored, a, b in rows[i]:
            if not remaining[shape] or not remaining[name]:
                continue
            if scored & used or one & a or two & b:
                continue
            remaining[shape] -= 1
            remaining[name] -= 1
            if fit(i + 1, used | scored, one | a, two | b, remaining):
                return True
            remaining[shape] += 1
            remaining[name] += 1
        return False

    for star in [0, 1]:
        need = {
            "full": 7,
            "diamond": 1,
            "star": star,
            "paw": 1 - star,
            "path": 3 - star,
            "triangle": 6 + star,
        }
        assert not fit(0, set(), set(), set(), need)
    return "incompatible"


if __name__ == "__main__":
    lines = Path(__file__).with_name("openings42.txt").read_text().splitlines()
    assert len(lines) == 258
    summary = Counter(check(w) for line in lines for w in starts(line))
    print(summary)
    assert summary == {"no shared week": 5622, "empty week": 679, "incompatible": 149}
