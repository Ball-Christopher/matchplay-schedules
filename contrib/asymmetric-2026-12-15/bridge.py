"""Recover the 292-pair family through a temporary drop to 290."""

from argparse import ArgumentParser
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations

from trial_quads import scores
from two_weeks import check, norm, solve


def size(draw):
    return len({e for w in draw for g in w for e in g})


def physical(week):
    return sorted(sorted({x for e in g for x in e}) for g in week)


def reachable(start, target, pool):
    # Discard any seven weeks which already spend too many repeats.
    choices = {v for w in start for v in combinations(w, 7)}
    jobs = [
        (v, target)
        for v in sorted(choices)
        if sum(len(g) for w in v for g in w) - size(v) <= 300 - target
    ]
    print("Seven-week sets", len(choices), "within budget", len(jobs), flush=True)
    found = set()
    for s in pool.map(solve, jobs, chunksize=3):
        found.update(s)
    return found


def audit(result):
    old = scores("original")
    stable = norm(old[:5] + old[6:7])
    diamond = norm([[tuple(e for e in g if e != (1, 9)) for g in old[5]]])[0]
    for draw in result:
        check(draw, 292)
        assert set(stable) <= set(draw) and diamond in draw
    assert physical(diamond) == physical(old[5])
    assert norm(scores("292")) in result


def verify():
    # Construct one intermediate week explicitly. The first seven original
    # weeks plus the saved star week and this week give a 290-pair draw.
    old = scores("original")
    end = scores("292")
    (star,) = [
        w
        for w in end
        if any(len(g) == 3 and len(set(sum(tuple(g), ()))) == 4 for g in w)
    ]
    parts = [
        (1, 6, 9, 10),
        (2, 7, 13, 19),
        (3, 8, 14, 20),
        (4, 5, 11),
        (12, 15, 18, 21),
        (16, 17, 22, 23),
        (24, 25),
    ]
    last = [
        [e for e in combinations(g, 2) if e not in [(1, 9), (4, 11)]] for g in parts
    ]
    middle = norm(old[:7] + [star, last])
    check(middle, 290)
    a, b = norm(old), norm(end)
    assert len(set(a) & set(middle)) == len(set(b) & set(middle)) == 7
    audit({b})
    print("Two trades verified", size(a), size(middle), size(b))


def search(workers):
    with ProcessPoolExecutor(workers) as pool:
        first = reachable([norm(scores("original"))], 290, pool)
        middle = {w for w in first if size(w) == 290}
        assert len(first) == 284 and len(middle) == 257
        for draw in first:
            check(draw, size(draw))
        result = reachable(middle, 292, pool)
    audit(result)
    assert len(result) == 18
    print("Intermediate draws at 290", len(middle), "improvements to 292", len(result))


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--search", action="store_true", help="enumerate both steps")
    p.add_argument("--workers", type=int, default=6)
    a = p.parse_args()
    verify()
    if a.search:
        search(a.workers)
