"""Joint search over cyclic lane assignments and prefix orders for 20 in fours."""
from functools import lru_cache
from itertools import combinations, permutations, product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from schedlib import assign, groups, stats, write

WEEKS = groups(json.loads((ROOT / '4way/v20_oil.json').read_text())['weeks'], 4)
LANES = range(5)
STARTS = (0, 9, 14)


def rotate(t):
    return tuple((i + t) % 5 for i in LANES)


def counts(start, perm, length):
    # The four bowlers numbered 1 mod 5 represent the four translation orbits.
    # Encode their 20 lane counts as base-32 digits, so addition has no carries.
    return sum(1 << (5 * (p - 1 + perm[lane]))
               for week in WEEKS[start:start + length]
               for lane, group in enumerate(week) for p in group if p % 5 == 1)


def develop(start, perm):
    for t in LANES:
        week = WEEKS[start + t]
        yield [week[(perm.index((lane - t) % 5) + t) % 5] for lane in LANES]


def assignments():
    # Each representative needs four visits per lane except one lane with three.
    target = sum(4 << (5 * i) for i in range(20))
    gaps = [sum(1 << (5 * (5 * i + lane)) for i, lane in enumerate(missing))
            for missing in product(LANES, repeat=4)]
    fixed = [[counts(w, rotate(r), 1) for r in LANES] for w in range(5, 9)]
    lookup = {}
    for shifts in product(LANES, repeat=4):
        remaining = target - sum(row[r] for row, r in zip(fixed, shifts))
        for gap in gaps:
            lookup.setdefault(remaining - gap, []).append(shifts)

    # In a translated week, lane i+t goes to perm[i]+t. Thus the lane
    # permutation for week zero must be conjugated for each later week.
    choices = []
    for start in STARTS:
        options = []
        for perm in permutations(LANES):
            if start == 0 and perm[0] != 0:  # common lane rotation
                continue
            weeks = list(develop(start, perm))
            code = sum(1 << (5 * (p - 1 + lane)) for week in weeks
                       for lane, group in enumerate(week) for p in group if p % 5 == 1)
            options.append((code, weeks))
        choices.append(options)
    for (a, first), (b, second), (c, third) in product(*choices):
        for shifts in lookup.get(a + b + c, ()):
            middle = [[WEEKS[w][(lane - r) % 5] for lane in LANES]
                      for w, r in enumerate(shifts, 5)]
            weeks = first + middle + second + third
            assert stats(weeks, 20, 4)['lane_off'] == 0
            yield weeks


def order(weeks, cap, ends):
    # Each bit records a couple or a (lane, bowler) combination. The masks
    # for counts >=1, >=2, ... depend only on the subset already scheduled.
    pairs = {p: i for i, p in enumerate(combinations(range(1, 21), 2))}
    meetings = [sum(1 << pairs[e] for g in w for e in combinations(sorted(g), 2))
                for w in weeks]
    visits = [sum(1 << (20 * l + p - 1) for l, g in enumerate(w) for p in g)
              for w in weeks]

    def bowlers(mask):
        return (mask | mask >> 20 | mask >> 40 | mask >> 60 | mask >> 80) & ((1 << 20) - 1)

    @lru_cache(None)
    def best(used, once, twice, thrice, one, two, three, four):
        n = used.bit_count() + 1
        if n == 20:
            return (0, 0, 0, ())
        result = None
        for i, (m, v) in enumerate(zip(meetings, visits)):
            if used >> i & 1:
                continue
            a, b, c = once | m, twice | (once & m), thrice | (twice & m)
            if c and a.bit_count() < 190:
                continue
            if (n <= ends and b) or (n >= 19 - ends and b.bit_count() < 190):
                continue
            x, y, z, u = one | v, two | (one & v), three | (two & v), four | (three & v)
            if bowlers(u) & bowlers(~x):
                continue
            off = (bowlers(z) & bowlers(~x)) | (bowlers(u) & bowlers(~y))
            if cap == 2 and off:
                continue
            tail = best(used | (1 << i), a, b, c, x, y, z, u)
            if tail is None:
                continue
            spread_two = (b and a.bit_count() < 190) or (c and b.bit_count() < 190)
            score = (tail[0] + int(bool(spread_two)), tail[1] + off.bit_count(),
                     tail[2] + bool(off), (i,) + tail[3])
            if result is None or score < result:
                result = score
        return result

    answer = best(0, 0, 0, 0, 0, 0, 0, 0)
    best.cache_clear()
    return answer


def main():
    candidates = list(assignments())
    print(len(candidates), 'cyclic assignments')
    assert all(order(w, 2, 0) is None for w in candidates)
    score, index = min((s, i) for i, w in enumerate(candidates)
                       if (s := order(w, 3, 5)) is not None)
    print('score and zero-based order', score, 'assignment', index)
    weeks = assign([candidates[index][i] for i in score[-1]], 4)
    write(HERE, 'v20', weeks, 20, 4, 1,
          'Oil groups, cyclic lane assignments and subset search for week order (search.py).',
          '# 20 bowlers in fours, 19 weeks. Each couple meets three times.\n'
          '# Opponent spread at most 2 and lane spread at most 3 after every week.\n')


if __name__ == '__main__':
    main()
