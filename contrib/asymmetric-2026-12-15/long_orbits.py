"""Bound all draws containing three full foursomes that rotate for nine weeks."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import chain, combinations

from ortools.sat.python import cp_model

from finish import price
from from_scratch import build
from gaps import edges, groups, pairs, roster

UNIT = 1_000_000


def rot(x, h):
    length = 9 if x < 18 else 3 if x < 24 else 1
    return x // length * length + (x + h) % length


def shift(e, h):
    return tuple(sorted(rot(x, h) for x in e))


label = {e: min(shift(e, h) for h in range(9)) for e in pairs}


def affordable(options, quota, missing, budget):
    """Each option is (charges, new scores, total scores, group data).
    Missing-edge orbits have multiplicities at the first pricing stage.
    The same price is used for every member of an orbit.
    """
    cols = [o[:3] for o in options]
    keys = list(quota) + list(missing)
    p = dict(zip(keys, price(cols, quota, list(missing), missing)))
    assert len(p) == len(keys) and all(0 <= p[e] <= UNIT for e in missing)
    slack = [
        (n - len(e)) * UNIT - sum(p[k] for k in r) + sum(p[k] for k in e)
        for r, e, n in cols
    ]
    c = min(0, min(slack))
    bound = (
        sum(p[k] * v for k, v in quota.items())
        - sum(p[k] * v for k, v in missing.items())
        + 36 * c
    )
    return bound, [o for o, v in zip(options, slack) if v - c <= budget * UNIT - bound]


def exact(options, quota, missing, budget, seconds):
    model = cp_model.CpModel()
    rows = defaultdict(list)
    costs = []
    keep = []
    for r, e, n, data in options:
        x = model.new_bool_var("")
        for a in r + e:
            rows[a].append(x)
        costs.append((n - len(e)) * x)
        keep.append((x, data))
    for a, n in quota.items():
        model.add(sum(rows[a]) == n)
    for e in missing:
        x = model.new_int_var(0, budget, "")
        model.add(sum(rows[e]) <= 1 + x)
        costs.append(x)
    model.add(sum(costs) <= budget)
    solver = cp_model.CpSolver()
    solver.parameters.num_workers = 1
    solver.parameters.cp_model_probing_level = 0
    solver.parameters.max_time_in_seconds = seconds
    status = solver.solve(model)
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(
            "Added groups",
            [(h, k, sorted(g)) for x, (h, k, g) in keep if solver.value(x)],
            flush=True,
        )
    return solver.status_name(status)


def labelled(pool, quota, missing, offset):
    """Cycle all weeks and player labels so the diamond is in week zero."""
    q = {k: v for k, v in quota.items() if isinstance(k, str) and v}
    for i in roster:
        for d in [1, 2]:
            q["d", i, d] = 1
    options = []
    for h in range(9):
        for a in ["pair-slot", "trio-slot"]:
            q[a, h] = 1
        for i in roster:
            if ("seat", i) in quota:
                q["seat", h, i] = 1
        for r, _, n, (roles, g) in pool:
            kind = r[0]
            if (h and kind == "diamond") or (h != offset and kind in ("paw", "star")):
                continue
            keys = [kind]
            if kind in ("triangle", "path"):
                keys.append(("trio-slot", h))
            if kind == "pair":
                keys.append(("pair-slot", h))
            for i, d in roles.items():
                keys.append(("seat", h, i))
                if d < 3:
                    keys.append(("d", rot(i, h), d))
            actual = tuple(sorted(shift(e, h) for e in g))
            options.append(
                (
                    tuple(keys),
                    tuple(e for e in actual if e in missing),
                    n,
                    (h, kind, actual),
                )
            )
    return options, q


def check(j, weeks, budget, seconds, stats):
    full = [[frozenset(x for x in roster if m >> x & 1) for m in w] for w in weeks]
    free = [roster.difference(*w) for w in full]
    assert all(len(s) == 13 for s in free)
    assert all(
        [frozenset(rot(x, h) for x in g) for g in full[0]] == w
        for h, w in enumerate(full)
    )
    left = pairs.difference(*(edges(g) for w in full for g in w))
    assert len(left) == 138
    if len(left.difference(*(edges(s) for s in free))) > budget:
        stats["no shared week"] += 2
        return
    only_low = {x for x in roster if sum(x in s for s in free) == 2}
    need = Counter(label[e] for e in sorted(left))
    slots = free[0]
    q = {("seat", i): 9 for i in slots}
    for start, size in [(0, 9), (9, 9), (18, 3), (21, 3), (24, 1)]:
        for d in [1, 2]:
            q["d", start, d] = size
    rows = []
    for k in [2, 3, 4]:
        for a in combinations(sorted(slots), k):
            for name, g in groups(set(a)):
                roles = Counter(chain.from_iterable(g))
                if any(roles[i] == 3 for i in only_low):
                    continue
                keys = (
                    name,
                    *[("seat", x) for x in a],
                    *[("d", rot(x, -x), d) for x, d in roles.items() if d < 3],
                )
                rows.append(
                    (keys, tuple(label[e] for e in g if e in left), len(g), (roles, g))
                )
    for star in [0, 1]:
        quota = {
            **q,
            "pair": 9,
            "triangle": 6 + star,
            "path": 3 - star,
            "full": 16,
            "diamond": 1,
            "star": star,
            "paw": 1 - star,
        }
        bound, pool = affordable(
            [o for o in rows if quota[o[0][0]]], quota, need, budget
        )
        if not pool:
            stats["orbit prices"] += 1
            continue
        print(
            "layout",
            j,
            "star" if star else "paw",
            "bound",
            bound,
            "groups",
            len(pool),
            flush=True,
        )
        stats["split"] += 1
        missing = {e: 1 for e in sorted(left)}
        for offset in range(9):
            options, quotas = labelled(pool, quota, missing, offset)
            bound, candidates = affordable(options, quotas, missing, budget)
            status = (
                exact(candidates, quotas, missing, budget, seconds)
                if candidates
                else "prices"
            )
            print(j, star, offset, bound, len(candidates), status, flush=True)
            stats[status] += 1


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--target", type=int, default=296, choices=range(292, 301))
    p.add_argument("--seconds", type=float, default=60)
    p.add_argument(
        "--part", nargs=2, type=int, default=[0, 1], metavar=("INDEX", "COUNT")
    )
    a = p.parse_args()
    part, total = a.part
    assert 0 <= part < total
    layouts = build([9, 9, 3, 3, 1], 9, 3)
    assert len(layouts) == 304
    stats = Counter()
    for j, w in enumerate(layouts):
        if j % total == part:
            check(j, w, 300 - a.target, a.seconds, stats)
    print(part, stats)
    if a.target >= 296:
        assert sum(stats[k] for k in ("prices", "INFEASIBLE")) == 9 * stats["split"]
