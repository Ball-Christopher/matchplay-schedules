"""Three sources of scored openings for three_weeks.py, without repeat scores."""

from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

import pynauty

from finish import players
from genparents import parents26
from trial_quads import scores
from two_weeks import shape


def parents():
    for i, parent in enumerate(parents26()):
        for x in (0, 3, 6, 9, 24, 25):
            yield (
                f"p{i}_{x}",
                [
                    [
                        list(combinations([a + 1 - (a > x) for a in g if a != x], 2))
                        for g in w
                    ]
                    for w in parent[2:]
                ],
            )


def rotations():
    path = Path(__file__).with_name("rotation_survivors.txt")
    for i, line in enumerate(path.read_text().splitlines()):
        f, *masks, centre = map(int, line.split())
        draw = []
        for t in range(2):
            for k in range(3):

                def rot(x, k=k, f=f):
                    return x + 1 if x >= 25 - f else 3 * (x // 3) + (x + k) % 3 + 1

                w = []
                for m in masks[7 * t : 7 * t + 7]:
                    g = tuple(x for x in range(25) if m >> x & 1)
                    path_group = t == 1 and len(g) == 3 and centre >= 0
                    w.append(
                        [
                            tuple(sorted((rot(a), rot(b))))
                            for a, b in combinations(g, 2)
                            if not path_group or centre in (a, b)
                        ]
                    )
                draw.append(w)
        yield f"r{i}", draw


def sixth(opening):
    """Five full groups, then all legal ways to finish the remaining five seats."""
    used = {e for w in opening for g in w for e in g}
    taken = Counter(
        (x, d) for w in opening for g in w for x, d in Counter(sum(g, ())).items()
    )
    ones = {x for x in players if not taken[x, 1]}
    twos = {x for x in players if not taken[x, 2]}
    quads = [g for g in combinations(players, 4) if used.isdisjoint(combinations(g, 2))]

    def rec(start, chosen, left):
        if len(chosen) == 5:
            for pair in combinations(sorted(left & ones), 2):
                if pair in used:
                    continue
                trio = sorted(left - set(pair))
                groups = [list(combinations(g, 2)) for g in chosen + [pair]]
                if set(trio) <= twos and used.isdisjoint(combinations(trio, 2)):
                    yield opening + [groups + [list(combinations(trio, 2))]]
                for x in sorted(set(trio) & twos):
                    edges = [e for e in combinations(trio, 2) if x in e]
                    if set(trio) - {x} <= ones and used.isdisjoint(edges):
                        yield opening + [groups + [edges]]
            return
        for j in range(start, len(quads)):
            g = quads[j]
            if left.issuperset(g):
                yield from rec(j + 1, chosen + [g], left - set(g))

    yield from rec(0, [], set(players))


def change():
    for i in range(6):
        opening = scores("original")[:6]
        opening.pop(i)
        for j, draw in enumerate(sixth(opening)):
            yield f"a{i}_{j}", draw


def key(draw):
    # When all three new weeks are free, the earlier week labels and
    # groupings can be forgotten. Keep the scored graph, the used shapes
    # and the remaining degree quotas as vertex colours.
    assert len(draw) == 6
    adj = defaultdict(list)
    need = [[1, 1, 7] for _ in players]
    groups = Counter()
    used = set()
    for w in draw:
        assert sorted(x for g in w for x in set(sum(g, ()))) == list(players)
        assert sorted(len(set(sum(g, ()))) for g in w) == [2, 3] + 5 * [4]
        for g in w:
            groups[shape(g)] += 1
            for x, d in Counter(sum(g, ())).items():
                need[x - 1][d - 1] -= 1
            for a, b in g:
                assert a < b and (a, b) not in used
                used.add((a, b))
                adj[a - 1].append(b - 1)
    by = defaultdict(set)
    for x, h in enumerate(need):
        assert min(h) >= 0
        by[tuple(h)].add(x)
    colors = [by[k] for k in sorted(by)]
    graph = pynauty.Graph(25, adjacency_dict=dict(adj), vertex_coloring=colors)
    return (
        tuple(sorted(groups.items())),
        tuple((k, len(by[k])) for k in sorted(by)),
        pynauty.certificate(graph),
    )


def cases(trial):
    generator = {"parents": parents, "rotations": rotations, "change": change}[trial]
    seen = set()
    stats = Counter()
    for name, w in generator():
        code = key(w)
        if code not in seen:
            stats[sum(len(g) for t in w for g in t)] += 1
            seen.add(code)
            yield name, w
    assert (
        stats
        == {
            "parents": {204: 139},
            "rotations": {204: 33, 201: 1663},
            "change": {204: 65, 203: 1086},
        }[trial]
    ), stats


if __name__ == "__main__":
    for trial in ("parents", "rotations", "change"):
        print(trial, sum(1 for _ in cases(trial)))
