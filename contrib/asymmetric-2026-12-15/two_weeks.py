"""Enumerate whole components under two-week changes preserving at least 291."""

from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from itertools import chain, combinations

import finish
from trial_quads import scores


def shape(g):
    return "".join(str(x) for x in sorted(Counter(chain.from_iterable(g)).values()))


def prepare(fixed, kind, target):
    """Price all remaining groups before assigning the two or three free weeks."""
    assert len(fixed) in (6, 7)
    used = Counter(e for w in fixed for g in w for e in g)
    shapes = {"11": 9, "112": 3, "222": 6, "3333": 43, "2233": 1, kind: 1}
    if kind == "1113":
        shapes.update({"112": 2, "222": 7})
    need = {x: Counter([1, 2] + [3] * 7) for x in finish.players}
    for w in fixed:
        for g in w:
            k = shape(g)
            if not shapes.get(k):
                return None
            shapes[k] -= 1
            for x, d in Counter(chain.from_iterable(g)).items():
                need[x][d] -= 1
    quota = {k: n for k, n in shapes.items() if n}
    quota.update({(x, d): n for x in need for d, n in need[x].items() if n})
    missing = [("edge", *e) for e in combinations(finish.players, 2) if e not in used]
    options = list(finish.groups([k for k in shapes if shapes[k]], need, used))
    p = dict(zip(list(quota) + missing, finish.price(options, quota, missing)))
    unit = 1000000
    assert all(0 <= p[e] <= unit for e in missing)

    def slack(r, e, n):
        return unit * (n - len(e)) - sum(p[k] for k in r) + sum(p[k] for k in e)

    fixed_repeats = sum(used.values()) - len(used)
    free_groups = 7 * (9 - len(fixed))

    def allowance():
        correction = min(0, min(slack(*o) for o in options))
        bound = (
            unit * fixed_repeats
            + sum(n * p[k] for k, n in quota.items())
            - sum(p[e] for e in missing)
            + free_groups * correction
        )
        return (300 - target) * unit - bound, correction

    budget, correction = allowance()
    if budget < 0:
        return None
    if len(fixed) == 6:
        # Blend with zero prices. A tight lower bound can leave thousands
        # of zero-cost groups that already repeat a score. Half prices
        # charge for these early in the cheapest-week search.
        p = {k: round(v / 2) for k, v in p.items()}
        budget, correction = allowance()
        if budget < 0:
            return None
    pool = [
        (r, e, slack(r, e, n) - correction)
        for r, e, n in options
        if slack(r, e, n) - correction <= budget
    ]
    return quota, p, budget, pool, used


def search(fixed, kind, target):
    assert len(fixed) == 7
    model = prepare(fixed, kind, target)
    if model is None:
        return set()
    quota, p, budget, pool, used = model
    unit = 1000000
    bykey = {k: [o for o in pool if k in o[0]] for k in quota}
    order = sorted(quota, key=lambda k: len(bykey[k]))

    results = set()

    def visit(left, seen, chosen, a, b):
        if len(chosen) == 14:
            if len(used) + len(seen) >= target:
                w = [[], []]
                for i, (shape, *roles) in chosen:
                    w[i].append(finish.score_group(shape, roles))
                trial = norm([*fixed, *w])
                results.add(trial)
            return
        choices = None
        for k in order:
            if not quota[k]:
                continue
            possible = []
            for r, e, s in bykey[k]:
                if s > left or not all(quota[j] for j in r):
                    continue
                mask = sum(1 << x for x, d in r[1:]) | (
                    1 << (26 + len(r[0])) if len(r[0]) < 4 else 0
                )
                if a & mask and b & mask:
                    continue
                cost = s + sum(unit - p[j] for j in e if j in seen)
                if cost <= left:
                    possible.append((r, e, cost, mask))
                    if choices is not None and len(possible) >= len(choices):
                        break
            if not possible:
                return
            if choices is None or len(possible) < len(choices):
                choices = possible
        for r, e, cost, mask in choices:
            for j in r:
                quota[j] -= 1
            if not a & mask:
                visit(left - cost, seen.union(e), chosen + [(0, r)], a | mask, b)
            if a and not b & mask:
                visit(left - cost, seen.union(e), chosen + [(1, r)], a, b | mask)
            for j in r:
                quota[j] += 1

    visit(budget, set(), [], 0, 0)
    return results


def norm(seq):
    return tuple(sorted(tuple(sorted(tuple(sorted(g)) for g in w)) for w in seq))


def solve(job):
    fixed, target = job
    return search(fixed, "1113", target) | search(fixed, "1223", target)


def check(draw, coverage=291):
    tally = Counter()
    roles = {x: [] for x in finish.players}
    for w in draw:
        assert sorted(len(set(chain.from_iterable(g))) for g in w) == [2, 3] + [4] * 5
        assert sorted(x for g in w for x in set(chain.from_iterable(g))) == list(
            finish.players
        )
        degree = Counter(x for g in w for e in g for x in e)
        for x in finish.players:
            roles[x].append(degree[x])
        for g in w:
            tally.update(g)
    assert all(sorted(r) == [1, 2] + [3] * 7 for r in roles.values())
    assert len(tally) == coverage
    return tuple(sorted(tally.items()))


def walk(trial, workers, single):
    todo = {norm(scores(trial))}
    seen = set()
    queries = set()
    with ProcessPoolExecutor(workers) as pool:
        while todo:
            seen.update(todo)
            queue = {v for w in todo for v in combinations(w, 7)} - queries
            queries.update(queue)
            print(
                "new draws",
                len(todo),
                "total",
                len(seen),
                "seven-week sets",
                len(queries),
                flush=True,
            )
            target = 292 if single else 291
            todo = set()
            for res in pool.map(solve, ((q, target) for q in sorted(queue))):
                if single:
                    assert not res
                else:
                    assert res
                    for draw in res:
                        check(draw)
                todo.update(res - seen)
    if single:
        print("All 36 two-week repairs exclude 292.")
        return
    profiles = Counter(
        "paw" if any(len(g) == 4 for w in a for g in w) else "star" for a in seen
    )
    patterns = {check(a) for a in seen}
    print(profiles, "different score counts", len(patterns))
    expected = (96, 2365, 66, 30) if trial == "original" else (6, 210, 1, 0)
    assert (len(seen), len(queries), len(patterns), profiles["star"]) == expected
    if trial == "original":
        import json
        from pathlib import Path

        data = json.loads(Path(__file__).with_name("v25_star.json").read_text())
        assert (
            norm([[list(map(tuple, g["scored"])) for g in w] for w in data["weeks"]])
            in seen
        )


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("trial", choices=["original", "rotated"])
    p.add_argument("--workers", type=int, default=4)
    p.add_argument(
        "--single", action="store_true", help="test one step for strict improvement"
    )
    a = p.parse_args()
    walk(a.trial, a.workers, a.single)
