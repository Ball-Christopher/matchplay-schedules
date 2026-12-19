"""Recount the saved 12+13 and 16+9 trials from player lists, without a solver."""

import json
import re
from collections import Counter, defaultdict
from itertools import combinations, pairwise
from pathlib import Path


def verify(trial):
    data = json.loads(Path(__file__).with_name(f"v25_{trial}.json").read_text())
    players = range(1, 26)
    weeks = data["weeks"]
    assert data["players"] == 25 and data["lane_pairs"] == 7
    assert len(weeks) == data["weeks_count"] == 9
    target = int(trial[:3])
    m = 13 if target == 294 else 9
    gap = {"294c": (14, 23), "294d": (16, 25)}.get(trial)
    omissions = []
    roles = defaultdict(list)
    positions = defaultdict(Counter)
    lanes = defaultdict(list)
    scores = Counter()
    shapes = Counter()
    prefix = []
    split = []
    for i, week in enumerate(weeks, 1):
        assert sorted(g["lane"] for g in week) == list(range(1, 8))
        assert sorted(x for g in week for x in g["group"]) == list(players)
        assert sorted(len(g["group"]) for g in week) == [2, 3] + 5 * [4]
        if all(max(g["group"]) <= m or min(g["group"]) > m for g in week):
            assert sorted(len(g["group"]) for g in week if max(g["group"]) <= m) == [
                2,
                3,
            ] + [4] * ((m - 5) // 4)
            split.append(i)
        for row in week:
            g = row["group"]
            edges = [tuple(sorted(e)) for e in row["scored"]]
            assert len(set(edges)) == len(edges)
            physical = set(combinations(sorted(g), 2))
            assert set(edges) <= physical
            omissions.extend(e for e in physical - set(edges) if e[1] > m)
            scores.update(edges)
            degrees = Counter(x for e in edges for x in e)
            shapes["".join(map(str, sorted(degrees.values())))] += 1
            for j, x in enumerate(g):
                roles[x].append(degrees[x])
                positions[x, len(g)][j] += 1
                lanes[x].append(row["lane"])
        prefix.append(len(scores))
    if target == 293 or trial == "294b":
        assert shapes == {"11": 9, "112": 3, "222": 6, "1223": 1, "2233": 1, "3333": 43}
    else:
        assert shapes == {"11": 9, "112": 2, "222": 7, "1113": 1, "2233": 1, "3333": 43}
    assert all(sorted(roles[x]) == [1, 2] + [3] * 7 for x in players)
    assert data["mix_1_2_3"] == [1, 1, 7]
    for (_, k), cols in positions.items():
        counts = [cols[i] for i in range(k)]
        assert max(counts) - min(counts) <= 1
    assert (
        len(scores) == data["distinct_opponent_pairs"] == target
        and scores.total() == 300
    )
    missing = set(combinations(players, 2)) - scores.keys()
    assert sorted(missing) == list(map(tuple, data["missing"]))
    for k, key in [(2, "repeated"), (3, "scored_three_times")]:
        assert sorted(e for e, n in scores.items() if n >= k) == list(
            map(tuple, data[key])
        )
    assert max(scores.values()) == (3 if trial == "292c" else 2)
    assert omissions == ([gap] if gap else [])
    for e in combinations(range(m + 1, 26), 2):
        assert scores[e] == (0 if e == gap else 1)
    deficits = Counter(sum(x in e for e in missing) for x in players)
    cross = sum(x <= m < y for x, y in missing)
    assert all(max(Counter(v).values()) <= 2 for v in lanes.values())
    off = sorted((x, k) for x, v in lanes.items() for k in range(1, 8) if k not in v)
    same = sorted(
        (x, i)
        for x, v in lanes.items()
        for i, (a, b) in enumerate(pairwise(v), 1)
        if a == b
    )
    assert len(off) == len({x for x, k in off}) == data["lane_bowlers_off"]
    if target == 294:
        assert cross == 0 and len(off) == 4
        if trial == "294":
            assert deficits == {0: 17, 1: 4, 2: 4} and same == [(3, 1)]
            assert split == [4] and prefix == [
                34,
                67,
                100,
                131,
                164,
                198,
                230,
                263,
                294,
            ]
        elif gap:
            assert deficits == {0: 16, 1: 6, 2: 3} and split == [3]
            if trial == "294c":
                assert same == [(11, 3), (18, 4), (23, 1)]
                assert prefix == [34, 68, 98, 132, 165, 198, 231, 263, 294]
            else:
                assert same == [(7, 3), (20, 4), (25, 1)]
                assert prefix == [34, 68, 98, 131, 165, 198, 231, 263, 294]
        else:
            assert trial == "294b" and deficits == {0: 16, 1: 6, 2: 3}
            assert same == [(10, 2), (19, 3)] and split == [9]
            assert prefix == [34, 68, 101, 135, 168, 201, 234, 266, 294]
    elif target == 293:
        assert cross == 4 and len(off) == 4
        if trial == "293":
            assert deficits == {0: 15, 1: 6, 2: 4} and not same
            assert split == [5] and prefix == [
                34,
                68,
                102,
                134,
                164,
                197,
                230,
                262,
                293,
            ]
        else:
            assert (
                trial == "293b" and deficits == {0: 14, 1: 8, 2: 3} and len(same) == 1
            )
            assert split == [9] and prefix == [
                34,
                67,
                100,
                134,
                167,
                198,
                231,
                264,
                293,
            ]
    elif trial == "292c":
        assert cross == 0 and deficits == {0: 18, 1: 1, 2: 3, 3: 3}
        assert split == [3] and prefix == [34, 68, 100, 131, 164, 195, 228, 261, 292]
        assert len(off) == 4 and not same
    else:
        assert trial == "292d" and cross == 5 and deficits == {0: 13, 1: 8, 2: 4}
        assert split == [6] and prefix == [34, 68, 101, 134, 168, 200, 234, 263, 292]
        assert len(off) == 3 and len(same) == 1
    print(
        trial,
        "pairs",
        prefix,
        "deficits",
        deficits,
        "missed lanes",
        off,
        "consecutive returns",
        same,
    )


def rebuild():
    """Read the printed table and reconstruct its first eight construction weeks."""
    text = Path(__file__).with_name("294.md").read_text()

    def players(c):
        return [] if c == "—" else list(map(int, c.split()))

    def exceptions(c):
        if c == "—":
            return set()
        return {tuple(map(int, v.split("–"))) for v in c.split(", ")}

    def shift(x, h):
        row, pos = divmod(x - 14, 4)
        return 14 + 4 * row + (pos + h) % 4

    rows = [
        [c.strip() for c in s.split("|")[1:-1]]
        for s in text.splitlines()
        if re.match(r"^\| [1-9] \|", s)
    ]
    assert len(rows) == 19
    lanes, starts, additions = rows[:9], rows[9:11], rows[11:]
    order = list(map(int, text.split("in order **")[1].split("**")[0].split(", ")))
    assert sorted(order) == list(range(1, 10))
    data = json.loads(Path(__file__).with_name("v25_294.json").read_text())
    for w, k, t in zip(data["weeks"], order, lanes, strict=True):
        groups = [g["group"] for g in sorted(w, key=lambda g: g["lane"])]
        assert groups == list(map(players, t[1:-1]))
        pairs = {e for g in groups for e in combinations(sorted(g), 2)}
        scored = {tuple(e) for g in w for e in g["scored"]}
        assert pairs - scored == exceptions(t[-1])
        if k < 9:
            i, h = divmod(k - 1, 4)
            left = starts[i][1:]
            right = additions[k - 1]
            assert int(right[0]) == k and int(starts[i][0]) == 4 * i + 1
            generated = [
                sorted([shift(v, h) for v in players(a)] + players(b))
                for a, b in zip(left, right[1:-1], strict=True)
            ]
            assert exceptions(right[-1]) == pairs - scored
        else:
            last = text.split("In construction week 9")[1].split(
                "Play the construction"
            )[0]
            generated = [
                players(x.replace(",", "")) for x in re.findall(r"\{([0-9, ]+)\}", last)
            ]
            tail = [
                players(x) for x in re.findall(r"^\| ([0-9 ]+) \|", last, re.MULTILINE)
            ]
            star = last.split("Only ")[1].split(" |")[0].replace(" and ", ", ")
            assert exceptions(star) == set(combinations(tail[0], 2)) & scored
            generated.extend(tail)
        assert sorted(generated) == sorted(map(sorted, groups))
    print("294.md matches the saved lane lists, groups and omissions")


if __name__ == "__main__":
    rebuild()
    verify("292c")
    verify("292d")
    verify("293")
    verify("293b")
    verify("294")
    verify("294b")
    verify("294c")
    verify("294d")
