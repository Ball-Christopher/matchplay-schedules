"""Read rotation.cpp survivors, reconstruct the weeks and try to pack 13 full foursomes."""

import json
from collections import Counter
from itertools import combinations
from pathlib import Path

players = range(25)


def prefix(line):
    fixed, *masks, center = map(int, line.split())
    assert fixed in (1, 4) and len(masks) == 14
    used = set()
    need = [Counter([1, 2] + [3] * 7) for x in players]
    for base in [0, 7]:
        blocks = [
            tuple(x for x in players if m >> x & 1) for m in masks[base : base + 7]
        ]
        assert sorted(x for g in blocks for x in g) == list(players)
        assert sorted(map(len, blocks)) == [2, 3] + [4] * 5
        for step in range(3):

            def rot(x, step=step):
                return x if x >= 25 - fixed else 3 * (x // 3) + (x + step) % 3

            for g in blocks:
                path = base == 7 and len(g) == 3 and center >= 0
                if path:
                    assert center in g
                pairs = [
                    tuple(sorted((rot(x), rot(y))))
                    for x, y in combinations(g, 2)
                    if not path or center in (x, y)
                ]
                assert used.isdisjoint(pairs)
                used.update(pairs)
                for x in g:
                    d = sum(rot(x) in p for p in pairs)
                    need[rot(x)][d] -= 1
    assert all(min(n.values()) >= 0 for n in need)
    assert len(used) == (201 if center >= 0 else 204)
    assert sum(n[3] for n in need) == 55
    return set(combinations(players, 2)) - used, need, (fixed, center >= 0)


def candidates(left):
    # Build each clique in increasing order from its two smallest players.
    above = [set() for x in players]
    for x, y in left:
        above[x].add(y)
    return [
        (x, y, z, w)
        for x, y in left
        for z, w in combinations(sorted(above[x] & above[y]), 2)
        if w in above[z]
    ]


def pack(groups, high):
    incident = [set() for x in players]
    for i, g in enumerate(groups):
        for x in g:
            incident[x].add(i)
    clashes = [
        {j for x, y in combinations(g, 2) for j in incident[x] & incident[y]}
        for g in groups
    ]

    def visit(active, budget, chosen):
        if len(chosen) == 13:
            yield chosen
            return
        if len(active) < 13 - len(chosen):
            return
        shortage = 0
        best = None
        for x in players:
            if high[x]:
                here = incident[x] & active
                shortage += max(0, high[x] - len(here))
                if shortage > budget:
                    return
                key = (len(here) - high[x], len(here), x)
                if best is None or key < best:
                    best = key
                    choices = here
        x = best[-1]
        # Either no further full group uses x, or choose the first such
        # group in the loop order and remove all its conflicting groups.
        if high[x] <= budget:
            old = high[x]
            high[x] = 0
            yield from visit(active - choices, budget - old, chosen)
            high[x] = old
        for i in choices:
            active = active - {i}
            remaining = active - clashes[i]
            for y in groups[i]:
                high[y] -= 1
                if not high[y]:
                    remaining.difference_update(incident[y])
            yield from visit(remaining, budget, chosen + [groups[i]])
            for y in groups[i]:
                high[y] += 1
        return

    return visit(set(range(len(groups))), 3, [])


def color(groups):
    def dfs(left, rows):
        if not left:
            yield rows
            return
        opts = []
        for g in left:
            allowed = [
                j
                for j, r in enumerate(rows)
                if len(r) < 5 and all(set(g).isdisjoint(h) for h in r)
            ]
            if not allowed and len(rows) == 3:
                return
            opts.append((len(allowed), g, allowed))
        _, g, allowed = min(opts)
        if len(rows) < 3:
            allowed.append(len(rows))
        for j in allowed:
            new = list(rows)
            if j == len(rows):
                new.append([])
            new[j] = new[j] + [g]
            yield from dfs(left - {g}, new)

    yield from dfs(set(groups), [])


def partials(unmet, degrees, path, groups):
    """Test for a diamond, then count possible triangles even if they overlap."""
    left = unmet.copy()
    need = [d.copy() for d in degrees]
    for g in groups:
        left.difference_update(combinations(g, 2))
        for x in g:
            need[x][3] -= 1
    high = [x for x in players if need[x][3]]
    two = [x for x in players if need[x][2]]
    best = 0
    for a, b in combinations(high, 2):
        if (a, b) not in left:
            continue
        best = max(best, 1)
        common = [
            x
            for x in two
            if tuple(sorted((a, x))) in left and tuple(sorted((b, x))) in left
        ]
        for y, z in combinations(common, 2):
            best = max(best, 2)
            if not path:
                return 3
            # The diamond scores a-b and the four cross edges. The two
            # degree-two seats y,z are unavailable for the triangles.
            rest = [x for x in two if x not in (y, z)]
            triples = [
                set(g)
                for g in combinations(rest, 3)
                if set(combinations(g, 2)) <= left - {(a, b)}
            ]
            if len(triples) >= 3:
                best = max(best, 3)
    return best


def check_trial():
    weeks = json.loads(Path(__file__).with_name("v25_rotated.json").read_text())[
        "weeks"
    ]

    def rotate(x):
        return x if x == 25 else (x - 1) // 3 * 3 + x % 3 + 1

    physical = Counter()
    scored = Counter()
    roster = list(range(1, 26))
    levels = {x: [] for x in roster}
    assert len(weeks) == 9
    for w, u in enumerate([1, 2, 0, 4, 5, 3, 8, 6, 7]):
        g = weeks[w]["groups"]
        assert sorted(x for row in g for x in row) == roster
        assert sorted(map(len, g)) == [2, 3, 4, 4, 4, 4, 4]
        assert sorted(sorted(map(rotate, row)) for row in g) == sorted(
            weeks[u]["groups"]
        )
        edges = {e for row in g for e in combinations(sorted(row), 2)}
        physical.update(edges)
        for e in weeks[w]["unscored"]:
            edges.remove(tuple(e))
        scored.update(edges)
        for x in roster:
            levels[x].append(sum(x in e for e in edges))
    assert all(sorted(row) == [1, 2] + [3] * 7 for row in levels.values())
    assert Counter(physical.values()) == {1: 276, 2: 15}
    assert Counter(scored.values()) == {1: 282, 2: 9}
    for pairs in (
        set(combinations(roster, 2)) - scored.keys(),
        {e for e in scored if scored[e] == 2},
    ):
        assert len({x for e in pairs for x in e}) == 18
    print("Rotated trial verified, 291 distinct scores.")


def main():
    check_trial()
    counts = {}
    lines = Path(__file__).with_name("rotation_survivors.txt").read_text().splitlines()
    for line in lines:
        left, degrees, key = prefix(line)
        high = [d[3] for d in degrees]
        groups = candidates(left)
        stats = counts.setdefault(key, Counter())
        stats["prefixes"] += 1
        packs = splits = 0
        for qs in pack(groups, high):
            packs += 1
            splits += sum(1 for _ in color(qs))
            stage = partials(left, degrees, key[1], qs)
            stats["high pair"] += stage >= 1
            stats["diamond"] += stage >= 2
            stats["pass"] += stage >= 3
        stats["packs"] += packs
        stats["splits"] += splits
        stats["packable"] += packs > 0
        stats["splittable"] += splits > 0
    expected = {
        (1, False): (74, 35, 37, 0, 0, 10, 0),
        (4, True): (23, 0, 0, 0, 0, 0, 0),
        (1, True): (1683, 688, 793, 18, 63, 161, 18),
    }
    assert counts.keys() == expected.keys()
    for key, stats in sorted(counts.items()):
        print(key, dict(stats))
        assert stats["pass"] == 0
        assert (
            tuple(
                stats[k]
                for k in (
                    "prefixes",
                    "packable",
                    "packs",
                    "splittable",
                    "splits",
                    "high pair",
                    "diamond",
                )
            )
            == expected[key]
        )


if __name__ == "__main__":
    main()
