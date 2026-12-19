"""Give any six scored weeks three free weeks to meet a coverage target."""

import subprocess
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from io import StringIO
from itertools import combinations
from pathlib import Path

from finish import players, score_group
from trial_quads import scores
from two_weeks import check, norm, prepare


def solve(job, all_answers=False):
    binary, name, fixed, profile, target = job
    model = prepare(fixed, profile, target)
    if model is None:
        return "filtered"
    quota, prices, budget, pool, used = model
    kinds = ("11", "112", "222", "3333", "2233", profile)
    out = StringIO()
    print(budget, *(quota.get(k, 0) for k in kinds), file=out)
    for d in (1, 2, 3):
        print(*(quota.get((x, d), 0) for x in players), file=out)
    # Previously scored pairs are charged in full in the group cost.
    for x, y in combinations(players, 2):
        print(-1 if (x, y) in used else 10**6 - prices["edge", x, y], file=out)
    for (k, *roles), _, cost in pool:
        masks = [sum(1 << (x - 1) for x, d in roles if d == h) for h in (1, 2, 3)]
        print(cost, kinds.index(k), *masks, file=out)
    result = subprocess.run(
        [binary, "--all"] if all_answers else [binary],
        text=True,
        input=out.getvalue(),
        stdout=subprocess.PIPE,
        check=True,
    )
    if result.stdout.strip() == "excluded":
        return "excluded"
    lines = result.stdout.splitlines()
    if all_answers:
        assert lines.pop() == "done" and len(lines) % 3 == 0
    else:
        assert len(lines) == 3
    answers = set()
    for i in range(0, len(lines), 3):
        draw = list(fixed)
        for line in lines[i : i + 3]:
            week = []
            for idx in map(int, line.split()):
                (k, *roles), _, _ = pool[idx]
                week.append(score_group(k, roles))
            draw.append(week)
        assert len(draw) == 9
        n = len({e for w in draw for g in w for e in g})
        check(draw, n)
        assert n >= target
        if not all_answers:
            return name, profile, n, norm(draw)
        answers.add(norm(draw))
    return answers


def trials(trial):
    for keep in combinations(range(9), 6):
        yield (
            "".join(str(i + 1) for i in range(9) if i not in keep),
            [w for i, w in enumerate(scores(trial)) if i in keep],
        )


def test(binary):
    # The three removed weeks are available as a planted feasible answer.
    for trial, target, profile in (
        ("original", 291, "1223"),
        ("rotated", 291, "1223"),
        ("292", 292, "1113"),
    ):
        fixed = scores(trial)[3:]
        result = solve((binary, trial, fixed, profile, target))
        assert isinstance(result, tuple) and result[2] >= target
        print(trial, "recovered", result[2])


def run(a):
    if a.trial == "check":
        test(a.binary)
        return
    if a.trial in ("parents", "rotations", "change"):
        from six_openings import cases

        inputs = cases(a.trial)
    else:
        inputs = trials(a.trial)
    jobs = [
        (a.binary, name, draw, k, a.target)
        for name, draw in inputs
        for k in ("1113", "1223")
    ]
    if a.part:
        i, n = a.part
        assert 0 <= i < n
        jobs = jobs[i::n]
    print(a.trial, "profile tests", len(jobs), flush=True)
    counts = Counter()
    with ProcessPoolExecutor(a.workers) as pool:
        for i, status in enumerate(pool.map(solve, jobs)):
            if isinstance(status, tuple):
                print("found", status, flush=True)
                status = "found"
            counts[status] += 1
            if i % 100 == 99:
                print(i + 1, counts, flush=True)
    print(a.trial, "target", a.target, counts)


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("binary", type=lambda f: Path(f).resolve())
    p.add_argument(
        "trial",
        choices=(
            "original",
            "rotated",
            "292",
            "292b",
            "292c",
            "292d",
            "293",
            "293b",
            "parents",
            "rotations",
            "change",
            "check",
        ),
    )
    p.add_argument("--workers", type=int, default=6)
    p.add_argument("--target", type=int, default=293, choices=range(291, 301))
    p.add_argument("--part", type=int, nargs=2, metavar=("INDEX", "COUNT"))
    run(p.parse_args())
