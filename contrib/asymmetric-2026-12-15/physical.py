"""Keep seven physical weeks, rescore everything and build two free weeks."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from itertools import combinations, permutations

from ortools.sat.python import cp_model

from finish import players, price, score_group
from trial_quads import scores
from two_weeks import check, norm, search

unit = 10**6
edges = list(combinations(players, 2))


def physical(rows):
    return norm([[tuple(sorted(set(sum(g, ())))) for g in w] for w in rows])


def tris(fixed, kind):
    """Assign all seven trios, recording zero for a triangle or the path centre."""

    pairs = [g for w in fixed for g in w if len(g) == 2]
    triples = [g for w in fixed for g in w if len(g) == 3]
    ps = set(sum(pairs, ()))
    assert len(ps) == 14 and len(triples) == 7

    def rec(i, ones, twos, remain, choices):
        if i == 7:
            if remain <= 2:
                yield (choices, ones, twos, remain)
            return
        seats = set(triples[i])
        if not seats & twos:
            yield from rec(i + 1, ones, twos | seats, remain, choices + (0,))
        if remain:
            for x in seats - twos:
                if not (seats - {x}) & ones:
                    yield from rec(
                        i + 1,
                        ones | seats - {x},
                        twos | {x},
                        remain - 1,
                        choices + (x,),
                    )

    return rec(0, ps, set(), 2 + (kind == "1223"), ())


def groups(shape, ones, twos, slots=None):
    if slots is None:
        # choose degree 1, then degree 2, then all remaining players
        n, m, q = [shape.count(str(i)) for i in (1, 2, 3)]
        for a in combinations(ones, n):
            for b in combinations(sorted(set(twos) - set(a)), m):
                for c in combinations(sorted(set(players) - set(a) - set(b)), q):
                    r = tuple(sorted(zip(a + b + c, map(int, shape))))
                    yield r, score_group(shape, r)
    else:
        for ds in sorted(set(permutations(map(int, shape)))):
            roles = tuple(zip(slots, ds))
            if all((d != 1 or x in ones) and (d != 2 or x in twos) for x, d in roles):
                yield roles, score_group(shape, roles)


@lru_cache(maxsize=1)
def full():
    return list(groups("3333", (), ()))


def build(fixed, kind, sc):
    # Optional retained foursomes have exactly one scoring each. The two
    # free weeks have two seats per player, before assigning week labels.
    # Degree three fills the seats not charged to either low quota.

    tr, ps, ts, paths = sc
    ones = sorted(set(players) - ps)
    twos = sorted(set(players) - ts)
    q = {"11": 2, "112": paths, "222": 2 - paths, "2233": 1, kind: 1}
    q = {k: n for k, n in q.items() if n}
    opts = []
    prior = Counter()
    mandatory = [[] for w in fixed]
    for t, w in enumerate(fixed):
        for g in w:
            if len(g) < 4:
                ee = tuple(
                    e
                    for e in combinations(g, 2)
                    if len(g) == 2 or not tr[t] or tr[t] in e
                )
                mandatory[t].append(ee)
                prior.update(ee)
                continue
            picks = [((("g", t, g),), tuple(combinations(g, 2)))]
            for k in ["2233", kind]:
                for r, ee in groups(k, ones, twos, g):
                    picks.append(((("g", t, g), k, *(a for a in r if a[1] != 3)), ee))
            if len(picks) == 1:
                prior.update(picks[0][1])
                mandatory[t].append(picks[0][1])
            else:
                q["g", t, g] = 1
                opts.extend(picks)
    for k in [*(k for k in q if isinstance(k, str)), "3333"]:
        arr = full() if k == "3333" else groups(k, ones, twos)
        for r, ee in arr:
            cols = tuple(("seat", x) for x, d in r) + tuple(a for a in r if a[1] != 3)
            if k != "3333":
                cols += (k,)
            opts.append((cols, ee))
    for x in players:
        q["seat", x] = 2
    for x in ones:
        q[x, 1] = 1
    for x in twos:
        q[x, 2] = 1
    return q, opts, prior, mandatory


def solve(job):
    fixed, k, sc, limit, seconds = job
    q, raw, prior, mandatory = build(fixed, k, sc)
    missing = [e for e in edges if e not in prior]
    missing = [("e", *e) for e in missing]
    opts = [
        (r, tuple(("e", *e) for e in ee if e not in prior), len(ee)) for r, ee in raw
    ]
    p = dict(zip([*q, *missing], price(opts, q, missing)))
    assert all(0 <= p[e] <= unit for e in missing)
    slack = [
        (n - len(ee)) * unit + sum(p[e] for e in ee) - sum(p[h] for h in r)
        for r, ee, n in opts
    ]
    c = min(0, min(slack))
    bound = (
        (sum(prior.values()) - len(prior)) * unit
        + sum(p[h] * n for h, n in q.items())
        - sum(p[e] for e in missing)
        + (63 - sum(map(len, mandatory))) * c
    )
    left = limit * unit - bound
    if left < 0:
        return "PRICE"
    idx = [i for i, s in enumerate(slack) if s - c <= left]
    # Avoid waiting on large Boolean models. Enumerate the retained
    # scorings instead. Both paths are exhaustive, including on a timeout.
    if len(idx) > 2600:
        return "SPLIT"

    # Split free-seat quotas by week. The aggregate prices remain valid.
    m = cp_model.CpModel()
    by = defaultdict(list)
    choice = []
    obj = []
    cost = []
    for i in idx:
        r, ee, n = opts[i]
        fixed_group = r[0][0] == "g"
        for t in [r[0][1]] if fixed_group else [7, 8]:
            x = m.new_bool_var("")
            for a in r + ee:
                if a[0] == "seat":
                    by["seat", a[1], t].append(x)
                else:
                    by[a].append(x)
            if not fixed_group and isinstance(r[-1], str) and len(r[-1]) < 4:
                by["size", t, len(r[-1])].append(x)
            choice.append((x, t, raw[i][1]))
            obj.append(x * (n - len(ee)))
            cost.append((slack[i] - c) * x)
    for a, n in q.items():
        if a[0] != "seat":
            m.add(sum(by[a]) == n)
    for t in [7, 8]:
        for a in players:
            m.add_exactly_one(by["seat", a, t])
        for b in [2, 3]:
            m.add_exactly_one(by["size", t, b])
    for e in missing:
        extra = m.new_int_var(0, limit, "")
        loss = m.new_bool_var("")
        m.add(sum(by[e]) == 1 + extra - loss)
        cost.append(p[e] * loss + (unit - p[e]) * extra)
        obj.append(extra)
    m.add(sum(obj) <= limit - (sum(prior.values()) - len(prior)))
    m.add(sum(cost) <= left)
    s = cp_model.CpSolver()
    s.parameters.num_workers = 1
    s.parameters.cp_model_probing_level = 0
    s.parameters.max_time_in_seconds = seconds
    status = s.status_name(s.solve(m))
    if status in ["OPTIMAL", "FEASIBLE"]:
        draw = norm(
            [
                w + [ee for x, t, ee in choice if h == t and s.value(x)]
                for h, w in enumerate(mandatory + [[], []])
            ]
        )
        count = len({e for w in draw for g in w for e in g})
        check(draw, count)
        assert count >= 300 - limit
        print("candidate", draw, flush=True)
        raise RuntimeError("found a better draw")
    if status == "UNKNOWN":
        return "SPLIT"
    assert status == "INFEASIBLE"
    return status


def configs(fixed, k, sc):
    """Enumerate the remaining scoring choices for retained foursomes."""

    q, raw, _, mandatory = build(fixed, k, sc)
    by = defaultdict(list)
    for r, ee in raw:
        if r[0][0] == "g":
            by[r[0]].append((r[1:], ee))

    def rec(a):
        if a == len(keys):
            yield norm(mandatory)
            return
        h = keys[a]
        for r, ee in by[h]:
            if all(q[h] for h in r):
                for name in r:
                    q[name] -= 1
                mandatory[h[1]].append(ee)
                yield from rec(a + 1)
                mandatory[h[1]].pop()
                for name in r:
                    q[name] += 1

    keys = list(by)
    yield from rec(0)


def complete(job):
    fixed, kind, target = job
    results = search(fixed, kind, target)
    if results:
        print("candidate", min(results), flush=True)
        raise RuntimeError("found a better draw")


def starts(trial):
    if trial in ("singleton", "merge"):
        from genparents import inputs

        return [v for i, v in inputs() if i == int(trial == "merge")]
    return list(combinations(physical(norm(scores(trial))), 7))


def run(a):
    openings = starts(a.trial)
    jobs = [
        (v, k, sc, 300 - a.target, 5)
        for v in openings
        for k in ("1113", "1223")
        for sc in tris(v, k)
    ]
    expected = {
        "original": 394,
        "rotated": 354,
        "292": 431,
        "293": 456,
        "293b": 456,
        "294": 314,
        "294b": 454,
        "294c": 328,
        "294d": 328,
        "singleton": 3633,
        "merge": 6743,
    }
    assert len(jobs) == expected[a.trial]
    print("Openings", len(openings), "scenarios", len(jobs), flush=True)
    if a.part:
        i, n = a.part
        assert 0 <= i < n
        jobs = jobs[i::n]
    if a.count:
        return
    totals = Counter()
    splits = []
    with ProcessPoolExecutor(a.workers) as pool:
        for i, status in enumerate(pool.map(solve, jobs, chunksize=2)):
            totals[status] += 1
            if status == "SPLIT":
                f, k, sc, _, _ = jobs[i]
                splits.extend((v, k, a.target) for v in configs(f, k, sc))
            if i % 250 == 249:
                print(i + 1, totals, flush=True)
        print(totals, "further checks", len(splits), flush=True)
        for _ in pool.map(complete, splits, chunksize=3):
            pass
    print("Excluded", a.target, "for", len(jobs), "scenarios")


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument(
        "trial",
        choices=[
            "original",
            "rotated",
            "292",
            "293",
            "293b",
            "294",
            "294b",
            "294c",
            "294d",
            "singleton",
            "merge",
        ],
    )
    p.add_argument("--workers", type=int, default=6)
    p.add_argument("--target", type=int, default=293, choices=range(292, 301))
    p.add_argument("--part", nargs=2, type=int, metavar=("INDEX", "COUNT"))
    p.add_argument(
        "--count", action="store_true", help="check opening and scenario counts only"
    )
    run(p.parse_args())
