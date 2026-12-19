"""Identify equivalent openings and form physical weeks after deleting a player."""

from collections import Counter
from itertools import combinations
from pathlib import Path

import pynauty

from seeds26 import rot


def parents(line):
    masks = [tuple(x for x in range(26) if m >> x & 1) for m in map(int, line.split())]
    assert len(masks) == 22
    fixed = [
        masks[:5] + [(i, i + 3) for i in range(3)],
        masks[5:10] + [(i, i + 3) for i in range(6, 9)],
    ]
    moves = []
    for i in range(2):
        for shift in range(3):
            moves.append(
                [
                    tuple(sorted(rot(x, shift) for x in g))
                    for g in masks[10 + 6 * i : 16 + 6 * i] + [(12 + 6 * i, 15 + 6 * i)]
                ]
            )
    assert all(sorted(sum(w, ())) == list(range(26)) for w in fixed + moves)
    e = Counter(e for w in fixed + moves for g in w for e in combinations(g, 2))
    assert len(e) == 288 and max(e.values()) == 1
    return fixed + moves


def key(weeks):
    # Colour players, weeks and groups separately to retain incidence.
    n = max(x for w in weeks for g in w for x in g) + 1
    blocks = n + len(weeks)
    adj = {}
    h = blocks
    for j, w in enumerate(weeks):
        for g in w:
            adj[h] = [*g, n + j]
            h += 1
    graph = pynauty.Graph(
        h,
        adjacency_dict=adj,
        vertex_coloring=[set(range(n)), set(range(n, blocks)), set(range(blocks, h))],
    )
    return pynauty.certificate(graph)


def openings(weeks):
    # Deleting from a rotating pair would leave a singleton. Use one
    # representative per orbit of the remaining players.
    for x in [0, 3, 6, 9, 24, 25]:
        wks = [[tuple(a - (a > x) for a in g if a != x) for g in w] for w in weeks]
        for w in wks[:2]:
            if min(map(len, w)) == 1:
                a = next(g for g in w if len(g) == 1)
                for b in w:
                    if len(b) == 2:
                        yield 0, wks[2:] + [[g for g in w if g not in [a, b]] + [a + b]]
            else:
                for a, b in combinations([g for g in w if len(g) == 2], 2):
                    yield 1, wks[2:] + [[g for g in w if g not in [a, b]] + [a + b]]


def parents26():
    lines = Path(__file__).with_name("parents26.txt").read_text().splitlines()
    assert len(lines) == 60
    seen = set()
    for line in lines:
        w = parents(line)
        code = key(w)
        if code not in seen:
            seen.add(code)
            yield w
    assert len(seen) == 27


def inputs():
    out = {}
    for w in parents26():
        for a, f in openings(w):
            out.setdefault(key(f), (a, f))
    assert Counter(a for a, f in out.values()) == {0: 188, 1: 376}
    for a, f in out.values():
        yield (
            a,
            tuple(
                sorted(
                    tuple(sorted(tuple(sorted(x + 1 for x in g)) for g in v)) for v in f
                )
            ),
        )


def cores():
    # Here even the pair and trio groups will be rebuilt. All ten deletion
    # orbits are possible. A deleted pair member leaves 31 intact foursomes.
    for w in parents26():
        for x in (0, 3, 6, 9, 24, 25, 12, 15, 18, 21):
            q = [
                sum(1 << (a - (a > x)) for a in g)
                for v in w[2:]
                for g in v
                if x not in g and len(g) == 4
            ]
            assert len(q) == (31 if 12 <= x < 24 else 30)
            yield q


if __name__ == "__main__":
    for q in cores():
        print(*q)
