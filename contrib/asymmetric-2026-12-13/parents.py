"""Produce reduced deletion cases for pack.cpp. Needs pynauty."""

import json
import sys
from itertools import combinations
from pathlib import Path

import pynauty


def generators(n, groups, removed):
    # Verified permutations suffice. Completeness of the automorphism
    # generator is unnecessary because any subgroup gives a valid reduction.
    points = set(range(n))
    adjacency = {i + n: list(g) for i, g in enumerate(groups)}
    colors = [points - removed, set(adjacency)]
    if removed:
        colors.append(removed)
    graph = pynauty.Graph(
        n + len(groups), adjacency_dict=adjacency, vertex_coloring=colors
    )
    perms = pynauty.autgrp(graph)[0]
    for p in perms:
        assert set(p[:n]) == points and {p[x] for x in removed} == removed
        assert {tuple(sorted(p[x] for x in g)) for g in groups} == set(groups)
    return perms


def representatives(n, k, perms):
    seen = set()
    for first in combinations(range(n), k):
        if first in seen:
            continue
        yield first
        todo = [first]
        seen.add(first)
        for state in todo:
            for p in perms:
                image = tuple(sorted(p[i] for i in state))
                if image not in seen:
                    seen.add(image)
                    todo.append(image)


def cases(v):
    n = 28 if v <= 26 else 40
    path = Path(__file__).resolve().parents[2] / "4way" / f"v{n}.json"
    groups = [
        tuple(sorted(x - 1 for x in week[i : i + 4]))
        for week in json.loads(path.read_text())["weeks"]
        for i in range(0, n, 4)
    ]
    assert sorted(e for g in groups for e in combinations(g, 2)) == list(
        combinations(range(n), 2)
    )
    perms = generators(n, groups, set())
    for deleted in representatives(n, n - v, [p[:n] for p in perms]):
        roster = sorted(set(range(n)) - set(deleted))
        intact = [g for g in groups if set(g).isdisjoint(deleted)]
        stabilizer = generators(n, groups, set(deleted))
        maps = [
            [intact.index(tuple(sorted(p[x] for x in g))) for g in intact]
            for p in stabilizer
        ]
        # For t >= 3, the first three entries of the lexicographically
        # least released t-set must themselves form a least triple.
        prefixes = list(representatives(len(intact), 3, maps))
        print(v, len(intact), len(prefixes))
        for g in intact:
            print(*(roster.index(x) for x in g))
        for prefix in prefixes:
            print(*prefix)
        print(
            v,
            "deleted",
            tuple(x + 1 for x in deleted),
            "prefixes",
            len(prefixes),
            file=sys.stderr,
        )


if __name__ == "__main__":
    for size in (25, 26, 37):
        cases(size)
