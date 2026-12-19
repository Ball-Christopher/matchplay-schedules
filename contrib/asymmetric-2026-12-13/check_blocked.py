"""Independently enumerate the projected weeks for each list in blocked.txt."""

from collections import defaultdict
from itertools import combinations_with_replacement, product
from pathlib import Path


def weeks(rows, invariant):
    # Encode fixed-player and axis loads as separate hexadecimal digits.
    # A digit is at most 2 * 7, so summing a week never causes a carry.
    def digits(mask):
        return sum(1 << (4 * i) for i in range(14) if mask >> i & 1)

    weights = {}
    by_size = defaultdict(list)
    for i, (slots, axes) in enumerate(rows, 1):
        size = 2 if slots & 8 else 3 if slots & 16 else 4
        fixed = slots & 7
        copies = 2 if i <= invariant else 1
        assert fixed.bit_count() + copies * axes.bit_count() == size
        weights[i] = digits(fixed) + copies * digits(axes << 3)
        by_size[size].append(i)
    target = digits(7) + 2 * digits(2047 << 3)

    # Meet in the middle. The sorted five fours are split after two.
    # Repeated fours are allowed. A third use would overflow an axis.
    ends = defaultdict(list)
    for tail in combinations_with_replacement(by_size[4], 3):
        ends[sum(weights[i] for i in tail)].append(tail)
    for pair, trio in product(by_size[2], by_size[3]):
        gap = target - weights[pair] - weights[trio]
        for a, b in combinations_with_replacement(by_size[4], 2):
            for tail in ends.get(gap - weights[a] - weights[b], []):
                if b <= tail[0]:
                    yield (pair, trio, a, b, *tail)


def check(line):
    label, first, second, *fields = line.split()
    assert label == "blocked"
    rows = [tuple(map(int, field.split(","))) for field in fields]
    invariant = 2 * len(rows) - 63
    exchanged, compulsory = int(first), int(second)
    assert 1 <= compulsory <= invariant < exchanged <= len(rows)
    options = list(weeks(rows, invariant))
    assert set().union(*options) == set(range(1, len(rows) + 1))
    witnesses = [w for w in options if exchanged in w]
    assert all(w.count(exchanged) == 1 and compulsory in w for w in witnesses)
    return len(options), exchanged, compulsory, witnesses


if __name__ == "__main__":
    lines = Path(__file__).with_name("blocked.txt").read_text().splitlines()
    assert lines
    for i, line in enumerate(lines, 1):
        count, orbit, forced, witnesses = check(line)
        print(
            f"List {i}, {count} weeks, orbit {orbit} requires {forced} in {witnesses}"
        )
