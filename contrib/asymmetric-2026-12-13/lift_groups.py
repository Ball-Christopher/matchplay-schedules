"""Forget which end of an axis was used and reconstruct every orientation.

Input a verified collection from check_groups.py. Leave invariant groups
alone and use only projected incidences and scores in exchanged groups.
"""

import json
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

from check_groups import weeks


def solve(equations, n):
    # Bit 0 is the constant. Each equation states that its XOR is zero.
    pivots = {}
    for row in equations:
        while row > 1:
            k = row.bit_length() - 1
            if k not in pivots:
                pivots[k] = row
                break
            row ^= pivots[k]
        if row == 1:
            return

    def assign(i, values):
        if i > n:
            yield values
        elif i in pivots:
            value = (values & pivots[i]).bit_count() % 2
            yield from assign(i + 1, values | (value << i))
        else:
            yield from assign(i + 1, values)
            yield from assign(i + 1, values | (1 << i))

    yield from assign(1, 1)


def lifts(doc):
    axes = doc["swapped"]
    axis = {x: i for i, pair in enumerate(axes) for x in pair}
    swap = {x: y for pair in axes for x in pair for y in pair if x != y}
    swap.update({x: x for x in doc["fixed"]})
    original = [frozenset(g["players"]) for g in doc["groups"]]
    assert len(set(original)) == len(original)
    result = original.copy()
    fixed_scores = []
    # The bipartite graph joins each exchanged orbit to its axes.
    # Flipping an axis renames players. Flipping an orbit interchanges its
    # two copies. Set forest incidences to zero using these flips.
    component = list(range(len(axes) + len(original)))
    variables = 0
    matches = defaultdict(list)
    data = []
    for i, group in enumerate(original):
        j = original.index(frozenset(swap[x] for x in group))
        if j < i:
            continue
        edges = set(combinations(sorted(group), 2))
        for x, y in doc["groups"][i].get("unscored", []):
            edges.remove((x, y))
        if i == j:
            fixed_scores.extend(edges)
            continue
        choose = {}
        for a in sorted(axis[x] for x in group if x in axis):
            u, v = component[a], component[len(axes) + i]
            if u == v:
                variables += 1
                choose[a] = 1 << variables
            else:
                component = [u if c == v else c for c in component]
                choose[a] = 0
        for x, y in edges:
            if x in axis and y in axis:
                a, b = sorted((axis[x], axis[y]))
                matches[a, b].append(choose[a] ^ choose[b])
        data.append((i, j, choose, edges))

    # The two orbits scoring any axis pair must give opposite matchings.
    equations = [u ^ v ^ 1 for u, v in matches.values()]
    for bits in solve(equations, variables):
        scores = fixed_scores.copy()
        for i, j, choose, edges in data:
            for k, flip in ((i, 0), (j, 1)):
                labels = {
                    x: (
                        axes[axis[x]][flip ^ bool(bits & choose[axis[x]])]
                        if x in axis
                        else x
                    )
                    for x in original[i]
                }
                result[k] = frozenset(labels.values())
                scores.extend(tuple(sorted((labels[x], labels[y]))) for x, y in edges)
        assert sorted(scores) == list(combinations(range(1, 26), 2))
        yield result.copy()


def check(filename):
    doc = json.loads(Path(__file__).with_name(filename).read_text())
    counts = Counter()
    for groups in lifts(doc):
        options = list(weeks(groups, set(range(1, 26))))
        maximum = max(
            k
            for k in range(len(options) + 1)
            if any(
                len(set().union(*rows)) == 7 * k for rows in combinations(options, k)
            )
        )
        counts[maximum] += 1
    print(
        filename,
        "maximum compatible weeks -> orientations",
        dict(sorted(counts.items())),
    )
    return counts


if __name__ == "__main__":
    three = check("v25_groups.json")
    five = check("v25_groups_f5.json")
    assert three == {4: 1} and five == {1: 3, 3: 1}
