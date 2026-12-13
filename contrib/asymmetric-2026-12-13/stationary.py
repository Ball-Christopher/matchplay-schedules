"""Generate invariant groups for the 25-player problem with arbitrary weeks."""

import argparse
import sys
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from typing import NamedTuple

from fixed_counts import all_inventories


def mask(players):
    return sum(1 << x for x in players)


@cache
def possible(f, weeks, remaining):
    """Partition the fixed seats among weeks, ignoring player identities."""
    if not weeks:
        return not any(remaining)
    # Pair and trio may also be mover-only. All remaining fixed players
    # require one separate, non-invariant full foursome each.
    for p, t, w, q, two in product(range(2), range(2), range(2), range(2), range(4)):
        if t + w > 1:
            continue
        one = f - 2 * p - 3 * t - w - 4 * q - 2 * two
        if one < 0 or one + q + two > 5:
            continue
        rest = tuple(i - j for i, j in zip(remaining, (p, t, w, q, two, one)))
        if min(rest) >= 0 and possible(f, weeks - 1, rest):
            return True
    return False


class Part(NamedTuple):
    name: str
    ones: int
    twos: int
    highs: int
    edges: int

    def players(self):
        return self.ones | self.twos | self.highs


@cache
def parts(f, paw, name):
    # Specify the fixed players by their *actual* degrees, including
    # scores against movers. Order within a degree class is irrelevant.
    sizes = {
        "special": (3 - 2 * paw, 2 * paw, 1),
        "centre": (1, 0, 1),
        "diamond": (0, 2, 2),
        "top": (0, 0, 2),
        "bottom": (0, 2, 0),
        "four": (0, 0, 4),
        "two": (0, 0, 2),
        "triangle": (0, 3, 0),
        "path": (2, 1, 0),
        "pair": (2, 0, 0),
        "triangle1": (0, 1, 0),
        "path1": (0, 1, 0),
    }
    a, b, c = sizes[name]
    result = []
    for g in permutations(range(f), a + b + c):
        roles = (g[:a], g[a : a + b], g[a + b :])
        if any(tuple(sorted(role)) != role for role in roles):
            continue
        e = 0
        for x, y in combinations(g, 2):
            if name in ("diamond", "bottom") and x in roles[1] and y in roles[1]:
                continue
            if name == "special" and x in roles[0] and y not in roles[2]:
                continue
            if name == "path" and y in roles[0]:
                continue
            e |= 1 << (max(x, y) * f + min(x, y))
        result.append(Part(name, *map(mask, roles), e))
    return result


@cache
def rename(f):
    return [
        tuple(mask(p[x] for x in range(f) if m >> x & 1) for m in range(1 << f))
        for p in permutations(range(f))
    ]


def fixed_groups(f, paw, counts):
    p, _u, s, v, t, w, q, two, _zero, _one, _pure, d, h = counts
    names = ["special" if not h else "centre"]
    if d != 3:
        names.append(("diamond", "top", "bottom")[d])
    names += ["four"] * q + ["triangle"] * t + ["path"] * s + ["pair"] * p
    names += ["path1"] * v + ["triangle1"] * w
    # At each step retain a representative under permutations fixing the
    # preceding choices individually. At the end merge equivalent lists,
    # allowing groups of the same type to be reordered as well.
    found = set()

    def rec(i, ones, twos, e, group, perms, start):
        if i == len(names):
            full = [g for g in parts(f, paw, "two") if not g.edges & e]
            assert len(full) == two and ones == twos == (1 << f) - 1
            gs = group + full
            if any(
                sum(g.highs >> x & 1 for g in gs) not in (1, 3, 5, 7) for x in range(f)
            ):
                return
            k = min(
                tuple(sorted((g.name, r[g.ones], r[g.twos], r[g.highs]) for g in gs))
                for r in stabilizer
            )
            if k not in found:
                found.add(k)
                yield gs
            return
        name = names[i]
        used = set()
        for j, g in enumerate(parts(f, paw, name)):
            if j < start or ones & g.ones or twos & g.twos or e & g.edges:
                continue
            role = g[1:4]
            if role in used:
                continue
            sub = []
            for r in perms:
                image = r[g.ones], r[g.twos], r[g.highs]
                used.add(image)
                if role == image:
                    sub.append(r)
            # Equivalent successive groups are chosen in increasing order.
            nxt = j + 1 if i + 1 < len(names) and names[i + 1] == name else 0
            yield from rec(
                i + 1, ones | g.ones, twos | g.twos, e | g.edges, group + [g], sub, nxt
            )

    if not parts(f, paw, names[0]):
        return
    g = parts(f, paw, names[0])[0]
    stabilizer = [r for r in rename(f) if (r[g.ones], r[g.twos], r[g.highs]) == g[1:4]]
    yield from rec(1, g.ones, g.twos, g.edges, [g], stabilizer, 0)


def seeds(f, paw, counts, gs):
    """Name the axes by their unique internal scores, then fill omitted scores."""
    p, u, s, v, t, w, _q, _two, zero, one, pure, d, _h = counts
    n = (25 - f) // 2
    # Invariant groups: (size, fixed players, axes, fixed opponents of each
    # mover, mover degree). An additional slot with no internal score is
    # needed for the missing side of a mover-only diamond.
    groups = []
    slots = []
    j = 0
    for g in gs:
        x = g.players()
        if g.name == "centre" and paw:
            groups.append((4, x, 1 << j, g.highs, 2))
        elif g.name in ("centre", "top", "path1"):
            slots.append(
                (
                    3 if g.name == "path1" else 4,
                    x,
                    g.highs if g.name == "centre" else x,
                    2 if g.name == "top" else 1,
                )
            )
            continue
        elif g.name in ("triangle1", "bottom", "two"):
            groups.append(
                (x.bit_count() + 2, x, 1 << j, x, 2 if g.name == "triangle1" else 3)
            )
        else:
            groups.append((x.bit_count(), x, 0, 0, 0))
            continue
        j += 1
    for _ in range(u):
        groups.append((2, 0, 1 << j, 0, 1))
        j += 1
    for _ in range(zero):
        groups.append((4, 0, 3 << j, 0, 3))
        j += 2
    assert j + (d == 3) == n
    if d == 3:
        slots.append((4, 0, 0, 2))
    for choices in product(range(n), repeat=len(slots)):
        rows = groups.copy()
        for (size, x, y, degree), a in zip(slots, choices):
            if not x:
                if a == j:
                    break
                rows.append((4, 0, 1 << j, 0, 3))
            rows.append((size, x, 1 << a, y, degree))
        else:
            low = [0, 0, 0]
            need = [7 - f] * n
            seen = [0] * f
            for _, _, axes, y, degree in rows:
                if degree in (1, 2):
                    if low[degree] & axes:
                        break
                    low[degree] |= axes
                if any(axes & seen[i] for i in range(f) if y >> i & 1):
                    break
                for i in range(f):
                    if y >> i & 1:
                        seen[i] |= axes
                for a in range(n):
                    if axes >> a & 1:
                        need[a] += y.bit_count() - (degree == 3)
            else:
                if min(need) < 0 or max(need) > pure:
                    continue
                assert sum(need) == 4 * pure
                assert all((n - m.bit_count()) % 3 == 0 for m in seen)
                if d == 3:
                    rows[-2:] = [(4, 0, (1 << j) | (1 << choices[-1]), 0, 0)]
                pairs = (9 - p - u) // 2
                paths = (2 + paw - s - v) // 2
                triangles = (7 - paw - t - w) // 2
                yield (
                    f,
                    paw,
                    one,
                    pure,
                    pairs,
                    paths,
                    triangles,
                    *low[1:],
                    *seen,
                    len(rows),
                    *(i for size, x, axes, _, _ in rows for i in (size, x, axes)),
                )


def run(f):
    for paw in (0, 1):
        totals = Counter()
        for counts in all_inventories(f, paw):
            p, _u, s, v, t, w, q, two, _zero, one, _pure, d, h = counts
            if not possible(
                f,
                9,
                (
                    p,
                    s + t,
                    v + w,
                    q + (d == 0) + (h == 0),
                    two + (d in (1, 2)) + h,
                    one,
                ),
            ):
                continue
            totals["inventories"] += 1
            for i, gs in enumerate(fixed_groups(f, paw, counts)):
                if not i:
                    totals["assigned"] += 1
                totals["fixed"] += 1
                for row in seeds(f, paw, counts, gs):
                    totals["seeds"] += 1
                    print(*row)
        print(f, paw, totals, file=sys.stderr)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixed", type=int, choices=(3, 5, 7))
    run(parser.parse_args().fixed)
