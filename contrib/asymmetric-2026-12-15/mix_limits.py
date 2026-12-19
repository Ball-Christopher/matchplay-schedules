"""Keep selected full groups. Let some players take three two-opponent nights."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations

from ortools.sat.python import cp_model as cp

from trial_quads import scores

PLAYERS = set(range(1, 26))
BASE = [(t, g) for t, w in enumerate(scores("294")) for g in w if len(g) == 6]


def remaining(skip):
    return [
        [g for i, (t, g) in enumerate(BASE) if t == j and i not in skip]
        for j in range(9)
    ]


def vacancies(full):
    return [PLAYERS.difference(x for g in w for e in g for x in e) for w in full]


def bound(full):
    """Sum of the individual lower bounds on missed opponents."""
    counts = Counter(e for w in full for g in w for e in g)
    possible = counts.keys() | {
        e for free in vacancies(full) for e in combinations(sorted(free), 2)
    }
    reachable = Counter(x for e in possible for x in e)
    repeats = Counter(x for e, n in counts.items() for x in e for _ in range(n - 1))
    return sum(max(24 - reachable[x], repeats[x]) for x in PLAYERS)


def solve(job):
    skip, target, exceptions = job
    full = remaining(skip)
    fixed = Counter(e for w in full for g in w for e in g)
    high = Counter(x for w in full for g in w for x in {a for e in g for a in e})
    budget = 300 - target - (fixed.total() - len(fixed))
    model = cp.CpModel()
    edges = defaultdict(list)
    roles = defaultdict(list)
    for free in vacancies(full):
        seats = defaultdict(list)
        kind = defaultdict(list)
        for size in (2, 3, 4):
            if len(free) == 5 and size == 4:
                continue
            for group in combinations(sorted(free), size):
                pairs = list(combinations(group, 2))
                for length in range((size + 1) // 2, len(pairs) + 1):
                    for scored in combinations(pairs, length):
                        if sum(e in fixed for e in scored) > budget:
                            continue
                        degrees = Counter(x for e in scored for x in e)
                        if len(degrees) != size:
                            continue
                        if any(v == 3 and high[x] == 7 for x, v in degrees.items()):
                            continue
                        choice = model.new_bool_var("")
                        kind[size].append(choice)
                        for x, r in degrees.items():
                            seats[x].append(choice)
                            roles[x, r].append(choice)
                        for e in scored:
                            edges[e].append(choice)
        for x in free:
            model.add_exactly_one(seats[x])
        for size, n in [(2, 1), (3, 1), (4, (len(free) - 5) // 4)]:
            model.add(sum(kind[size]) == n)
    changed = []
    for x in sorted(PLAYERS):
        bad = model.new_bool_var("")
        changed.append(bad)
        # 2*a1+a2=3. Each player appears nine times, so these are the only mixes.
        model.add(sum(roles[x, 1]) == 1 - bad)
        model.add(sum(roles[x, 2]) == 1 + 2 * bad)
        model.add(sum(roles[x, 3]) + high[x] == 7 - bad)
    model.add(sum(changed) <= exceptions)
    distinct = []
    for e, choices in edges.items():
        if e in fixed:
            continue
        present = model.new_bool_var("")
        model.add(present <= sum(choices))
        distinct.append(present)
    model.add(sum(distinct) + len(fixed) >= target)
    solver = cp.CpSolver()
    solver.parameters.num_workers = 1
    status = solver.solve(model)
    if status == cp.INFEASIBLE:
        return None
    if status != cp.OPTIMAL:
        raise RuntimeError(solver.status_name(status))
    return skip, tuple(x for x, v in enumerate(changed, 1) if solver.value(v))


def test(pool, k, target, exceptions):
    # Released groups may be restored. Testing exactly k also covers fewer changes.
    jobs = [
        (skip, target, exceptions)
        for skip in combinations(range(43), k)
        if bound(remaining(skip)) <= 2 * (300 - target)
    ]
    feasible = [r for r in pool.map(solve, jobs) if r is not None]
    print(
        "released, target, exceptions, models, feasible",
        k,
        target,
        exceptions,
        len(jobs),
        len(feasible),
        feasible[:4],
        flush=True,
    )
    return feasible


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--workers", type=int, default=8)
    p.add_argument(
        "--case", type=int, nargs=3, metavar=("RELEASE", "TARGET", "EXCEPTIONS")
    )
    a = p.parse_args()
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    with ProcessPoolExecutor(a.workers) as pool:
        if a.case:
            test(pool, *a.case)
        else:
            for k, target, allowed, expected in [
                (0, 294, 0, True),
                (0, 295, 0, False),
                (0, 296, 1, True),
                (0, 297, 25, False),
                (1, 297, 1, False),
                (1, 297, 2, True),
                (3, 298, 25, False),
            ]:
                assert bool(test(pool, k, target, allowed)) == expected
