"""Project three invariant weeks for 25 players. Pipe into involution.cpp.

Default: all invariant groups are in these weeks.
--extra: some invariant groups are outside, with the other six weeks unrestricted.
"""

import argparse
import sys
from collections import Counter
from functools import cache
from itertools import combinations, product

AXES = range(11)
ALL = (1 << 11) - 1


def layouts(paw, extra):
    # The two fixed players outside each trio are AB, BC, AC respectively.
    # The diamond can be on movers in one of these weeks (0,1,2), be
    # the BC group (3), or be on movers outside the three weeks (4).
    for k in (0, 1):
        for paths in combinations(range(3), paw + 2 * k):
            for e in range(k, 4, 2):  # 2e extra invariant pairs
                for diamond in range(5):
                    full = 2 + (diamond == 3) + k - e
                    for counts in product(range(full + 1), repeat=4):
                        if sum(counts) != full:
                            continue
                        if bool(e or counts[3] or diamond == 4) != extra:
                            continue
                        if all(
                            counts[i] + (i == diamond) + (i != 2) in (1, 3, 5)
                            for i in range(3)
                        ):
                            yield paw, paths, e, diamond, counts


def stationary(paw, paths, e, diamond, counts):
    # One slot for each whole swapped pair (axis). Record week (3 for
    # unrestricted), whether it scores internally, degree, fixed opponents.
    slots = [(i, True, 1, ()) for i in (0, 1)]
    slots.extend([(3, True, 1, ())] * (2 * e))
    slots.append((0, bool(paw), 1 + paw, (0,)))  # AB, with A the centre
    slots.append((1, diamond != 3, 2 if diamond == 3 else 3, (1, 2)))
    for i, p in enumerate((2, 0, 1)):
        slots.append((i, i not in paths, 1 if i in paths else 2, (p,)))

    # Remaining slots come in twos, with all four cross matches scored.
    cut = len(slots)
    if diamond != 3:
        w = min(diamond, 3)
        slots.extend([(w, True, 3, ()), (w, False, 2, ())])
    for w, count in enumerate(counts):
        slots.extend([(w, True, 3, ())] * (2 * count))

    # Label axes by the unique group scoring their internal edge.
    assert sum(t for w, t, d, p in slots) == 11
    labels = iter(1 << i for i in AXES)
    base = [next(labels) if t else 0 for w, t, d, p in slots]
    for free in product([1 << i for i in AXES], repeat=base.count(0)):
        values = iter(free)
        ids = [x or next(values) for x in base]
        seated = [0, 0, 0]
        low = [0, 0]
        seen = [0, 0, 0]
        for (w, _, degree, opp), x in zip(slots, ids):
            if w < 3:
                if seated[w] & x:
                    break
                seated[w] |= x
            if degree < 3:
                if low[degree - 1] & x:
                    break
                low[degree - 1] |= x
            if any(seen[p] & x for p in opp):
                break
            for p in opp:
                seen[p] |= x
        else:
            inside, outside = [], []
            for i in range(cut, len(ids), 2):
                group = ids[i] | ids[i + 1]
                (outside if slots[i][0] == 3 else inside).append(group)
            both = outside + inside
            if any(x.bit_count() != 2 for x in both) or len(both) != len(set(both)):
                continue
            assert all(x.bit_count() == 2 for x in seen)
            assert len(outside) in (0, 2)
            sizes = (2 * e, len(outside), len(inside))
            fixed = (*low, *seen, *ids[2 : 2 + 2 * e], *outside, *sorted(inside))
            yield sizes, fixed, tuple(ALL ^ w for w in seated)


def key(sizes, fixed, unused):
    # Group equivalent residual problems in the larger --extra run.
    # Refine axis colours by incidence, breaking ties by original label.
    # Only equal *explicitly permuted* inputs are merged, never just equal colours.
    one, two, *groups = fixed + unused
    parts = (3, *sizes, 3)  # fixed opponents, extra pairs/fours, inside fours, unused
    types = [i for i, n in enumerate(parts) for _ in range(n)]
    rows = [[j for j, m in enumerate(groups) if m >> i & 1] for i in AXES]
    ranks = [(one >> i & 1) + 2 * (two >> i & 1) for i in AXES]
    for _ in range(6):
        colours = [
            (t, sorted(ranks[i] for i in AXES if m >> i & 1))
            for t, m in zip(types, groups)
        ]
        keys = [
            (ranks[i], sorted(colours[j] for j in row)) for i, row in enumerate(rows)
        ]
        ordered = sorted(keys)
        new = [ordered.index(k) for k in keys]
        if new == ranks:
            break
        ranks = new
    order = sorted(AXES, key=ranks.__getitem__)

    def rename(mask):
        return sum(1 << j for j, i in enumerate(order) if mask >> i & 1)

    result = [*sizes, rename(one), rename(two)]
    start = 0
    for n in parts:
        result.extend(sorted(map(rename, groups[start : start + n])))
        start += n
    return tuple(result)


@cache
def splits(m, forbidden):
    # Each remaining set of four axes gives two exchanged full foursomes.
    assert m.bit_count() in (0, 4, 8)
    if not m:
        return [()]
    first = m & -m
    options = []
    for rest in combinations([1 << i for i in AXES if (m ^ first) >> i & 1], 3):
        group = first | sum(rest)
        if not any(p & group == p or p & (m ^ group) == p for p in forbidden):
            options.append((group, m ^ group) if m != group else (group,))
    return options


def extend(parts, chosen=()):
    if not parts:
        yield tuple(sorted(chosen))
        return
    for part in parts[0]:
        if any((a & b).bit_count() > 2 for a in part for b in chosen):
            continue
        groups = chosen + part
        if len(parts) == 1 and any(
            (x & y & z).bit_count() > 1 for x, y, z in combinations(groups, 3)
        ):
            continue
        yield from extend(parts[1:], groups)


def seeds(extra):
    seen = set()
    for paw in (0, 1):
        for params in layouts(paw, extra):
            for sizes, fixed, unused in stationary(*params):
                if extra:
                    k = key(sizes, fixed, unused)
                    if k in seen:
                        continue
                    seen.add(k)
                forbidden = fixed[5 + sizes[0] :]
                parts = sorted([splits(m, forbidden) for m in unused], key=len)
                for groups in extend(parts):
                    yield (paw, *sizes, len(groups), *fixed, *groups)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extra", action="store_true")
    extra = parser.parse_args().extra
    counts = Counter()
    rows = seeds(extra)
    for row in rows if extra else sorted(set(rows)):
        counts[row[1:3] if extra else ("paw" if row[0] else "star")] += 1
        print(*row)
    print("Inputs", dict(counts), file=sys.stderr)
