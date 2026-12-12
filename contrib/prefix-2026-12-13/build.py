"""Generate both rounds from their starters and replay the lane and order searches."""

import argparse
import sys
from itertools import permutations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
from schedlib import assign, write


def optimise(block, before, prefer_first=False):
    """Optimise lane balance over permutations of a block, given all previous weeks.

    For a subset the lane counts are independent of the order used to reach it.
    Minimise bowler-weeks at gap >= 3, then affected weeks, then total gaps.
    """
    n = len(block[0])
    masks = [[0] * n for _ in range(4 * n)]
    initial = [[0] * n for _ in masks]
    for week in before:
        for lane, group in enumerate(week):
            for p in group:
                initial[p][lane] += 1
    for i, week in enumerate(block):
        for lane, group in enumerate(week):
            for p in group:
                masks[p][lane] |= 1 << i
    best = [((0, 0, 0), [])]
    for subset in range(1, 1 << len(block)):
        gaps = []
        for base, row in zip(initial, masks):
            counts = [x + (m & subset).bit_count() for x, m in zip(base, row)]
            gaps.append(max(counts) - min(counts))
        high = sum(g >= 3 for g in gaps)
        # Break ties from the end, or from the start for the mirrored half.
        candidates = []
        for i in range(len(block)):
            if subset >> i & 1:
                score, order = best[subset ^ (1 << i)]
                candidates.append((score, order + [i]))
        score, order = min(
            candidates, key=lambda t: (t[0], t[1] if prefer_first else t[1][::-1])
        )
        total = score[0] + high, score[1] + bool(high), score[2] + sum(gaps)
        best.append((total, order))
    score, order = best[-1]
    return score, [block[i] for i in order]


# For 24, p = 12*layer + 3*row + column. Rows add by XOR.
def translate(week, row, col=0):
    return [[3 * (p // 3 ^ row) + (p + col) % 3 for p in g] for g in week]


def tracks(x, y):
    return [translate([g], 0, k)[0] for g in (x, y) for k in range(3)]


def develop(start):
    for col in range(3):
        # The lane label rotates with the column, separately in each track.
        shifted = [start[3 * (i // 3) + (i - col) % 3] for i in range(6)]
        for row in range(2):
            yield translate(shifted, row, col)


def visits(weeks):
    # The six developed weeks, each five-week end and the centre are invariant
    # under row XOR 1 and simultaneous column/lane rotation. Four rows suffice.
    return tuple(
        sum(p in w[l] for w in weeks) for p in range(0, 24, 6) for l in range(6)
    )


def draw24():
    x = tracks([8, 20, 14, 15], [11, 1, 3, 22])
    y = tracks([13, 18, 22, 5], [2, 15, 10, 6])
    z = tracks([7, 10, 20, 23], [2, 5, 14, 17])
    centre = tracks([0, 3, 6, 9], [12, 15, 18, 21])
    first = [translate(x, 1), x, translate(y, 1), y, z]
    end = []
    for w, order in [(x, "453201"), (y, "012345"), (z, "453120")]:
        g = translate([w[int(i)] for i in order], 2)
        end.append(g)
        if w != z:
            end.append(translate(g, 1))

    starter = [
        [12, 1, 2, 17],
        [10, 15, 22, 23],
        [8, 6, 16, 5],
        [14, 13, 7, 21],
        [11, 3, 20, 9],
        [0, 18, 19, 4],
    ]
    # Keep the two five-week ends. Search the two six-week lane orders
    # independently. The two blocks need only complement each other in total.
    fixed = visits(first + [centre] + end)
    halves = []
    for row in (0, 2):
        pool = []
        for order in permutations(translate(starter, row)):
            weeks = list(develop(order))
            pool.append((visits(weeks), weeks))
        halves.append(pool)
    best = None
    for (a, left), (b, right) in product(*halves):
        if any(f + i + j not in (3, 4) for f, i, j in zip(fixed, a, b)):
            continue
        s, early = optimise(left, first)
        t, late = optimise(right, first + left + [centre], prefer_first=True)
        score = tuple(i + j for i, j in zip(s, t))
        if best is None or score < best[0]:
            best = score, first + early + [centre] + late + end
    return best[1]


# For 36, encode a + bi as a + 3b with i^2 = -1 over GF(3).
def add(a, b):
    return (a + b) % 3 + 3 * ((a // 3 + b // 3) % 3)


def mul(a, b):
    u, x = divmod(a, 3)
    v, y = divmod(b, 3)
    return (x * y - u * v) % 3 + 3 * ((x * v + y * u) % 3)


def sub(a, b):
    return add(a, mul(2, b))


def faces():
    # For each layer j orient its opposite face. Its edge opposite k gives
    # (doubled, missing) lane offsets when j,k are opposite in the cycle.
    arcs = {}
    for j in range(4):
        face = [i for i in range(4) if i != j]
        if j % 2:
            face.reverse()
        for a, b, k in zip(face, face[1:] + face[:1], face[2:] + face[:2]):
            arcs[j, k] = a, b
    return arcs


def cycle_block(cycle, arcs):
    a, b, c, d = cycle
    r, m = arcs[a, c]
    s, n = arcs[b, d]
    u, v = mul(2, add(r, m)), mul(2, add(s, n))

    def linear(z):
        return add(mul(sub(n, v), z % 3), mul(sub(r, u), z // 3))

    assert len({linear(z) for z in range(9)}) == 9

    def point(layer, z):
        origin = sub(u, v) if layer in (b, d) else 0
        return 9 * layer + add(linear(z), origin)

    groups = [[point(j, 0) for j in range(4)]]
    for j, k in zip(cycle, cycle[1:] + cycle[:1]):
        for x, y in ((1, 4), (3, 5)):
            groups.append(
                [point(j, x), point(j, mul(2, x)), point(k, y), point(k, mul(2, y))]
            )
    block = []
    for h in range(9):
        week = [None] * 9
        for lane, group in zip((0, 3, 4, 5, 2, 6, 8, 7, 1), groups):
            week[add(add(u, linear(lane)), h)] = [
                9 * (p // 9) + add(p % 9, h) for p in group
            ]
        block.append(week)
    return block


def draw36():
    blocks = [
        cycle_block(c, faces()) for c in ((0, 3, 1, 2), (0, 2, 3, 1), (0, 1, 2, 3))
    ]
    blocks.append(
        [
            [
                [9 * j + add(sub(lane, mul(s, 4)), mul(j, s)) for j in range(4)]
                for lane in range(9)
            ]
            for s in range(1, 9)
        ]
    )
    result = []
    for block in blocks:
        _, order = optimise(block, result)
        result.extend(order)
    return result


def generate(v):
    raw = draw24() if v == 24 else draw36()
    return assign([[[p + 1 for p in g] for g in w] for w in raw], 4)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write", action="store_true", help="replace the standalone JSON and TOML"
    )
    args = parser.parse_args()
    for v in (24, 36):
        weeks = generate(v)
        header = (
            f"# {v} bowlers, {v - 1} weeks. Each couple meets three times. No foursome repeats.\n"
            "# Three or four visits per lane pair. Peak opponent spread two.\n"
        )
        if v == 24:
            method = (
                "Two layers of Z2 x Z2 x Z3. Two related halves of 5 and 6 weeks surround "
                "a central week. Each half has its own lane assignments and week order."
            )
        else:
            method = (
                "Four layers over GF(9). Change coordinates on each Hamilton cycle, shifting "
                "alternate layers. Balance lanes using the four oriented faces of a tetrahedron. "
                "Finish the design with eight transversal weeks."
            )
            header += "# Clash-free blocks of 9, 9, 9, 8 weeks.\n"
        if args.write:
            write(HERE, f"v{v}", weeks, v, 4, 1, method, header)
        else:
            import json

            stored = json.loads((HERE / f"v{v}.json").read_text())
            assert [[p for g in w for p in g] for w in weeks] == stored["weeks"], v
            print(f"{v} bowlers, reproduced {v - 1} weeks including positions")
