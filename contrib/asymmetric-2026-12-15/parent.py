"""Test deletions from the rotated weeks with either partial or complete freedom in the other weeks."""

import json
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations, permutations

from ortools.sat.python import cp_model

from finish import price, source

w = json.loads((source / "v26_trial.json").read_text())["weeks"]


def run(x, kind, release=None, unrestricted=False):
    players = set(range(1, 27)) - {x}
    fixed = [
        [
            sorted(set(g["group"]) - {x})
            for g in a
            if t >= 2 or len(g["scored"]) == 6 and x not in g["group"]
        ]
        for t, a in enumerate(w[:8])
    ]
    if unrestricted:
        fixed[:2] = [[], []]
    if release is not None:
        t, j = release
        fixed[t].pop(j)
    used = Counter(e for a in fixed for g in a for e in combinations(g, 2))
    need = {i: Counter([1, 2] + [3] * 7) for i in players}
    for a in fixed:
        for g in a:
            for i in g:
                need[i][len(g) - 1] -= 1
    free = [players - {i for g in a for i in g} for a in fixed[:2]] + [players]
    assert max(used.values()) == 1
    if any(min(v.values()) < 0 for v in need.values()):
        return
    options = []
    quota = {
        "11": 3,
        "112": 3,
        kind: 1,
        "2233": 1,
        "3333": 43 - sum(len(g) == 4 for a in fixed for g in a),
    }
    if kind == "1113":
        quota.update({"112": 2, "222": 1})
    # The three free weeks are interchangeable in the LP relaxation.
    # A fractional solution assigns one third of each group to each week.
    for t, avail in enumerate(free[:1] if unrestricted else free):
        for shape in quota:
            if len(shape) == 4 and len(avail) == 5:
                continue
            for ds in sorted(set(permutations(map(int, shape)))):
                for seats in combinations(sorted(avail), len(ds)):
                    roles = tuple(zip(seats, ds))
                    if any(not need[i][d] for i, d in roles):
                        continue
                    scored = [
                        (a, b)
                        for (a, d), (b, f) in combinations(roles, 2)
                        if 3 in (d, f)
                        or shape in ("11", "222")
                        or shape == "112"
                        and d != f
                        or shape == "1223"
                        and d == f == 2
                    ]
                    keys = (
                        shape,
                        (t, len(shape), "size"),
                        *((t, i, "seat") for i in seats),
                        *roles,
                    )
                    if unrestricted:
                        keys = (shape, *roles)
                    options.append(
                        (
                            keys,
                            tuple(("edge", *e) for e in scored if e not in used),
                            len(scored),
                        )
                    )
    for t, avail in enumerate([] if unrestricted else free):
        for k in (2, 3, 4):
            quota[t, k, "size"] = 1 if k < 4 else (len(avail) - 5) // 4
        for i in avail:
            quota[t, i, "seat"] = 1
    for i in players:
        for d, n in need[i].items():
            if n:
                quota[i, d] = n
    missing = [
        ("edge", *e)
        for e in sorted(set(combinations(sorted(players), 2)) - used.keys())
    ]
    # Optimise a lower bound on repeats, then check it using integers.
    keys = list(quota) + missing
    p = dict(zip(keys, price(options, quota, missing)))
    unit = 1000000
    assert all(0 <= p[e] <= unit for e in missing)

    def slack(r, e, n):
        return (n - len(e)) * unit - sum(p[k] for k in r) + sum(p[k] for k in e)

    correction = min(0, min(slack(*o) for o in options))
    bound = (
        sum(n * p[k] for k, n in quota.items())
        - sum(p[e] for e in missing)
        + sum(quota[k] for k in quota if isinstance(k, str)) * correction
    )
    if unrestricted:
        print(
            x,
            kind,
            "coverage ceiling before solving",
            300 - (bound + unit - 1) // unit,
            flush=True,
        )
        limit = 3 if kind == "1113" else 4
        pool = []
        for t in range(3):
            for k in (2, 3, 4):
                quota[t, k, "size"] = 1 if k < 4 else 5
            for i in players:
                quota[t, i, "seat"] = 1
        # Restore explicit weeks after pricing the unordered relaxation.
        # Put the diamond first, then the other partial quad in the same
        # week or the second week by permuting the three free weeks.
        for r, e, n in options:
            if slack(r, e, n) - correction > limit * unit - bound:
                continue
            shape, *roles = r
            for t in range(1 if shape == "2233" else 2 if shape == kind else 3):
                pool.append(
                    (
                        (
                            *r,
                            (t, len(shape), "size"),
                            *((t, i, "seat") for i, d in roles),
                        ),
                        e,
                        n,
                    )
                )
        keys = list(quota) + missing
    else:
        limit = 8
        pool = [o for o in options if slack(*o) - correction <= 8 * unit - bound]
    print(x, kind, release, len(options), bound, len(pool), flush=True)
    model = cp_model.CpModel()
    rows = {k: [] for k in keys}
    cost = []

    for r, e, n in pool:
        v = model.new_bool_var("")

        for k in r + e:
            rows[k].append(v)
        cost.append((n - len(e)) * v)
    for k, n in quota.items():
        model.add(sum(rows[k]) == n)
    for e in missing:
        extra = model.new_int_var(0, 2, "")
        model.add(sum(rows[e]) <= 1 + extra)
        cost.append(extra)
    model.add(sum(cost) <= limit)
    solver = cp_model.CpSolver()
    solver.parameters.num_workers = 3

    solver.parameters.cp_model_probing_level = 0
    status = solver.solve(model)
    print(solver.status_name(status), flush=True)
    assert status == cp_model.INFEASIBLE
    return 1


def check_rotation():
    def rotate(x):
        return x if x > 24 else 3 * ((x - 1) // 3) + x % 3 + 1

    def blocks(t):
        return {
            tuple(sorted(g["group"])) for g in w[t] if t >= 2 or len(g["scored"]) == 6
        }

    for t, u in enumerate((0, 1, 3, 4, 2, 6, 7, 5)):
        assert {tuple(sorted(map(rotate, g))) for g in blocks(t)} == blocks(u)
    assert {x for t in range(2, 8) for g in blocks(t) if len(g) == 2 for x in g} == set(
        range(13, 25)
    )
    for t in range(2, 8):
        assert sorted(map(len, blocks(t))) == [2] + [4] * 6
        assert all(
            len(g["scored"]) == len(g["group"]) * (len(g["group"]) - 1) // 2
            for g in w[t]
        )


if __name__ == "__main__":
    check_rotation()
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--six",
        action="store_true",
        help="keep only the rotated weeks and test for 297 (star) or 296 (paw)",
    )
    if parser.parse_args().six:
        for x in [4, 10, 1, 7, 25, 26]:
            for kind in ["1113", "1223"]:
                run(x, kind, unrestricted=True)
        raise SystemExit
    total = 0
    for x in [4, 10, 1, 7, 25, 26]:
        releases = [None] + [
            (t, j)
            for t in range(2)
            for j in range(
                sum(len(g["scored"]) == 6 and x not in g["group"] for g in w[t])
            )
        ]
        for release in releases:
            for kind in ["1113", "1223"]:
                total += run(x, kind, release) or 0
    print(total, "models infeasible")
    assert total == 88
