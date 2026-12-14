"""Upper bound on unchanged histories when reducing the peak by one."""

import json
from itertools import permutations
from pathlib import Path

Q = Path(__file__).resolve().parents[2] / "qualifying"


def largest(adj, mask):
    # Largest clique among the remaining vertices, using greedy colouring.
    best = 0

    def visit(p, size):
        nonlocal best
        if not p:
            best = max(best, size)
            return
        order = []
        remaining = p
        colours = 0
        while remaining:
            colours += 1
            choices = remaining
            while choices:
                bit = choices & -choices
                i = bit.bit_length() - 1
                order.append((i, colours))
                remaining ^= bit
                choices &= remaining & ~adj[i]
        for i, bound in reversed(order):
            if size + bound <= best:
                return
            visit(p & adj[i], size + 1)
            p ^= 1 << i

    visit(mask, 0)
    return best


def histories(m):
    draw = json.loads((Q / f"results/succession/M{m}_K4_B6.json").read_text())["draw"]
    return [
        [next(i for i, g in enumerate(b) if x in g) for b in draw]
        for x in range(1, 4 * m + 1)
    ]


def scan(rows, cap):
    n = len(rows)
    overlaps = [
        (
            i,
            j,
            [
                (t, u)
                for t, x in enumerate(a)
                for u, y in enumerate(rows[j])
                if x == y and t != u
            ],
        )
        for i, a in enumerate(rows)
        for j in range(i)
    ]
    for rank in permutations(range(6)):
        if rank[0] > rank[5]:
            continue
        adj = [0] * n
        for i, j, pairs in overlaps:
            if abs(sum(1 if rank[t] > rank[u] else -1 for t, u in pairs)) <= cap:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
        yield largest(adj, (1 << n) - 1)


if __name__ == "__main__":
    for m, cap in [(4, 3), (6, 2), (8, 1), (10, 1)]:
        rows = histories(m)
        sizes = list(scan(rows, cap))
        print(m, cap, 4 * m - sizes[0], 4 * m - max(sizes), flush=True)
        if m == 6:
            print(
                "transpose",
                24 - max(scan([[r.index(t) for t in range(6)] for r in rows], cap)),
            )
