"""Price and enumerate finishes of the seven-week trial prefix."""

import json
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path

source = Path(__file__).resolve().parent.parent / "asymmetric-2026-12-13"
weeks = json.loads((source / "v25_trial.json").read_text())["weeks"]
players = range(1, 26)
used = Counter(tuple(sorted(e)) for w in weeks[:7] for g in w for e in g["scored"])
assert len(used) == sum(used.values()) == 237
need = {x: Counter({1: 1, 2: 1, 3: 7}) for x in players}
for w in weeks[:7]:
    assert sorted(x for g in w for x in g["group"]) == list(players)
    for g in w:
        for x in g["group"]:
            need[x][sum(x in e for e in g["scored"])] -= 1


def score_group(shape, roles):
    return tuple(
        (x, y)
        for (x, a), (y, b) in combinations(roles, 2)
        if 3 in (a, b)
        or shape in ("11", "222")
        or (shape == "112" and a != b)
        or (shape == "1223" and a == b == 2)
    )


def groups(shapes, need=need, used=used):
    for shape in shapes:
        for seats in combinations(players, len(shape)):
            for ds in sorted(set(permutations(map(int, shape)))):
                roles = tuple(zip(seats, ds))
                if any(not need[x][d] for x, d in roles):
                    continue
                scored = score_group(shape, roles)
                assert Counter(x for e in scored for x in e) == dict(roles)
                yield (
                    (shape, *roles),
                    tuple(("edge", *e) for e in scored if e not in used),
                    len(scored),
                )


def price(options, quota, missing, multiplicity=None):
    import scipy.sparse as sp
    from scipy.optimize import linprog

    # Maximise total quota prices minus discounts for unseen edges.
    keys = list(quota) + missing
    index = {k: i for i, k in enumerate(keys)}
    r, c, v = [], [], []
    for i, (roles, edges, _) in enumerate(options):
        for k in roles + edges:
            r.append(i)
            c.append(index[k])
            v.append(1 if k in quota else -1)
    result = linprog(
        [-n for n in quota.values()]
        + [multiplicity[k] if multiplicity is not None else 1 for k in missing],
        sp.csr_matrix((v, (r, c)), shape=(len(options), len(keys))),
        [n - len(e) for _, e, n in options],
        bounds=[(None, None)] * len(quota) + [(0, 1)] * len(missing),
    )
    assert result.success
    return [round(float(x) * 1000000) for x in result.x]


def solve(kind, regenerate=False):
    shapes = {"11": 2, "112": 2, kind: 1, "2233": 1, "3333": 8}
    if kind == "1113":
        shapes.update({"112": 1, "222": 1})
    quota = {**shapes, **{(x, d): n for x in players for d, n in need[x].items() if n}}
    missing = [
        ("edge", *e) for e in sorted(set(combinations(players, 2)) - used.keys())
    ]
    options = list(groups(shapes))
    path = Path(__file__).with_name(kind + ".json")
    if regenerate:
        values = price(options, quota, missing)
        path.write_text(json.dumps(values) + "\n")
    values = json.loads(path.read_text())
    assert len(values) == len(quota) + len(missing) and all(
        type(v) is int for v in values
    )
    p = dict(zip(list(quota) + missing, values))
    unit = 1000000
    assert all(0 <= p[e] <= unit for e in missing)

    def slack(roles, edges, n):
        return (
            (n - len(edges)) * unit
            - sum(p[k] for k in roles)
            + sum(p[e] for e in edges)
        )

    # A downward shift makes every slack nonnegative even after rounding.
    correction = min(0, min(slack(*o) for o in options))
    bound = (
        sum(n * p[k] for k, n in quota.items())
        - sum(p[e] for e in missing)
        + 14 * correction
    )
    budget = 8 * unit - bound
    pool = [
        (r, e, slack(r, e, n) - correction)
        for r, e, n in options
        if slack(r, e, n) - correction <= budget
    ]
    print(kind, len(options), "bound", bound, "pool", len(pool), flush=True)
    by_key = {k: [o for o in pool if k in o[0]] for k in quota}
    order = sorted(quota, key=lambda k: len(by_key[k]))
    nodes = Counter()

    def compatible(chosen):
        # Shared players, pair slots or trio slots force opposite weeks.
        # Each connected component can independently exchange its colours.
        masks = [
            sum(1 << x for x, d in r[1:])
            | (1 << (26 + len(r[0])) if len(r[0]) < 4 else 0)
            for r in chosen
        ]
        colors = {}
        for i in range(len(masks)):
            if i in colors:
                continue
            colors[i] = 0
            todo = [i]
            while todo:
                j = todo.pop()
                for k, m in enumerate(masks):
                    if k != j and m & masks[j]:
                        if k not in colors:
                            colors[k] = 1 - colors[j]
                            todo.append(k)
                        elif colors[k] == colors[j]:
                            return False
        return True

    def visit(left, seen, chosen):
        nodes[len(chosen)] += 1
        if check_weeks and not compatible(chosen):
            return False
        if len(chosen) == 14:
            if len(seen) < 55:
                return False
            assert not any(quota.values())
            print("Coverage", 237 + len(seen))
            for shape, *roles in chosen:
                print(shape, *(x for d, x in sorted((d, x) for x, d in roles)))
            return True
        choices = None
        for k in order:
            if not quota[k]:
                continue
            possible = []
            for r, e, s in by_key[k]:
                if s > left or not all(quota[a] for a in r):
                    continue
                # An unseen edge earns its discount only on the first use.
                cost = s + sum(unit - p[a] for a in e if a in seen)
                if cost <= left:
                    possible.append((r, e, cost))
                    if choices is not None and len(possible) >= len(choices):
                        break
            if not possible:
                return False
            if choices is None or len(possible) < len(choices):
                choices = possible
        for r, e, cost in choices:
            for a in r:
                quota[a] -= 1
            if visit(left - cost, seen.union(e), chosen + [r]):
                return True
            for a in r:
                quota[a] += 1
        return False

    for check_weeks in (True, False):
        nodes.clear()
        found = visit(budget, set(), [])
        print(
            "with weeks" if check_weeks else "without weeks",
            sum(nodes.values()),
            "nodes, 292 or better:",
            found,
        )
        assert found == (kind == "1113" and not check_weeks)


def check_trial():
    scores = Counter()
    mixes = {x: [] for x in players}
    assert len(weeks) == 9
    for w in weeks:
        assert sorted(x for g in w for x in g["group"]) == list(players)
        assert sorted(len(g["group"]) for g in w) == [2, 3, 4, 4, 4, 4, 4]
        for g in w:
            edges = [tuple(sorted(e)) for e in g["scored"]]
            assert len(edges) == len(set(edges))
            assert set(edges) <= set(combinations(sorted(g["group"]), 2))
            scores.update(edges)
            for x in g["group"]:
                mixes[x].append(sum(x in e for e in edges))
    assert all(sorted(v) == [1, 2] + [3] * 7 for v in mixes.values())
    assert len(scores) == 291
    assert [sorted(len(g["scored"]) for g in w) for w in weeks[:7]] == [
        [1, 3, 6, 6, 6, 6, 6]
    ] * 6 + [[1, 2, 6, 6, 6, 6, 6]]


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--regenerate", action="store_true", help="recompute prices with SciPy"
    )
    args = parser.parse_args()
    check_trial()
    for kind in ("1223", "1113"):
        solve(kind, args.regenerate)
