"""Necessary group counts for an involution of the scored groups at 25.

all_inventories ignores weeks. The original three-week test in
inventories adds the invariant-week bounds at five or seven fixed players.
At nine or more fixed players the group counts alone suffice.
"""

from collections import Counter
from itertools import product
from typing import NamedTuple


class Partial(NamedTuple):
    # Counts refer to fixed players except for the last field.
    ones: int
    twos: int
    highs: int
    scores: int  # both ends fixed
    internal: int  # ends swapped with each other

    def fixed(self):
        return self.ones + self.twos + self.highs


DIAMONDS = (
    Partial(0, 2, 2, 5, 0),  # all fixed
    Partial(0, 0, 2, 1, 0),  # missing edge between movers
    Partial(0, 2, 0, 0, 1),  # missing edge between fixed players
    Partial(0, 0, 0, 0, 1),  # two swapped pairs
)


def counts(total):
    # (all fixed, invariant with movers). The rest occur in exchanged pairs.
    for fixed in range(total + 1):
        for mixed in range(total - fixed, -1, -2):
            yield fixed, mixed


def all_inventories(f, paw):
    """Yield counts before imposing any conditions on the weeks.

    Pairs, paths and triangles each give two fields (all fixed, mixed or
    mover-only invariant). Full foursomes give invariant counts with 4,
    2 or 0 fixed players, then the number with one fixed player and the
    number of exchanged orbits on movers. The last fields index the
    diamond and star/paw arrangements.
    """
    special = (
        Partial(3 - 2 * paw, 2 * paw, 1, 3 + paw, 0),  # all fixed
        Partial(1, 0, 1, 1, paw),  # fixed centre and leaf
    )
    for d, h in product(DIAMONDS, special):
        for (p, u), (s, v) in product(counts(9), counts(2 + paw)):
            # p fixed pairs, u swapped pairs, s fixed paths, v mixed paths
            if 2 * p + 2 * s + d.ones + h.ones != f:
                continue
            for t, w in counts(7 - paw):  # fixed and mixed triangles
                if s + v + 3 * t + w + d.twos + h.twos != f:
                    continue
                for q in range(44):  # full foursomes with four fixed players
                    # Fixed-fixed scores force the number with two fixed players.
                    two = f * (f - 1) // 2 - (
                        p + 2 * s + 3 * t + 6 * q + d.scores + h.scores
                    )
                    if two < 0:
                        break
                    # Each invariant full foursome on movers uses two internal scores.
                    left = (25 - f) // 2 - (u + w + two + d.internal + h.internal)
                    if left < 0 or left % 2:
                        continue
                    zero = left // 2
                    # Remaining high appearances of fixed players force the
                    # exchanged full foursomes with one fixed player each.
                    one = 7 * f - (4 * q + 2 * two + d.highs + h.highs)
                    other = 43 - q - two - zero - one
                    if min(one, other) < 0 or one % 2 or other % 2:
                        continue
                    yield (
                        p,
                        u,
                        s,
                        v,
                        t,
                        w,
                        q,
                        two,
                        zero,
                        one,
                        other // 2,
                        DIAMONDS.index(d),
                        special.index(h),
                    )


def inventories(f, paw):
    for p, u, s, v, t, w, q, two, zero, one, _, i, j in all_inventories(f, paw):
        if f in (5, 7):
            if p + u < 3 or s + v + t + w < 3:
                continue
            # No one-fixed foursome can occur in a fixed week.
            if one > 30:
                continue
            if f == 7:
                # Five in one week force an all-fixed pair.
                if one > 24 + min(p, p + u - 3):
                    continue
            else:
                # Each fixed week needs an all-fixed pair or trio,
                # or an invariant four with zero or four fixed players.
                end_fours = q + zero + (DIAMONDS[i].fixed() != 2) + (j == 0)
                if p + s + t + end_fours < 3:
                    continue
        yield one


if __name__ == "__main__":
    for f in range(5, 25, 2):
        for paw in (0, 1):
            result = Counter(inventories(f, paw))
            print(f, "paw" if paw else "star", dict(sorted(result.items())))
            if f == 5:
                expected = ({26: 6, 28: 22, 30: 23}, {26: 9, 28: 20, 30: 14})
                assert result == expected[paw]
            else:
                assert not result
