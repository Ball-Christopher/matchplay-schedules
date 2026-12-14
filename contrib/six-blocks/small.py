"""Enumerate balanced histories for three pairs, and test for zero gap."""

from itertools import permutations

rows = sorted(set(permutations("001122")))


def gap(a, b):
    return abs(
        sum(
            (i > j) - (i < j)
            for i, x in enumerate(a)
            for j, y in enumerate(b)
            if x == y
        )
    )


def same(a, b):
    return sum(x == y for x, y in zip(a, b))


# 54 repeats and 108 meetings at multiplicity <=2 imply no single meetings.
edges = {
    a: {b: gap(a, b) for b in rows if same(a, b) in (0, 2) and gap(a, b) <= 2}
    for a in rows
}
best = 1000


def go(chosen, pool, total):
    global best
    if total >= best or len(chosen) + len(pool) < 12:
        return
    if len(chosen) == 12:
        best = total
        print(total, ["".join(a) for a in chosen])
        return
    for i, a in enumerate(pool):
        if not chosen and list(dict.fromkeys(a)) != list("012"):
            continue
        if any(sum(b[j] == x for b in chosen) >= 4 for j, x in enumerate(a)):
            continue
        go(
            chosen + [a],
            [b for b in pool[i + 1 :] if b in edges[a]],
            total + sum(edges[a][b] for b in chosen),
        )


go([], rows, 0)
print("minimum total with peak at most 2:", best)
