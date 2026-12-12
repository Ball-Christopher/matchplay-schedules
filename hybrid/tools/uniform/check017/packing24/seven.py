"""Classify the seven-week packings and independently verify their leaves."""

import json
import subprocess
import sys
from collections import Counter
from hashlib import sha256
from itertools import combinations, permutations
from tempfile import TemporaryDirectory

from boards import HERE, SIX, build


def labellings(a, b):
    """Traverse every hole cycle from each possible origin and direction."""
    across = [[j for j in SIX if not a[i] & b[j]] for i in SIX]
    down = [[i for i in SIX if not a[i] & b[j]] for j in SIX]

    def visit(rows, cols):
        if len(rows) == 6:
            order = {}
            for i in rows:
                for j in cols:
                    cell = a[i] & b[j]
                    if cell:
                        order[cell.bit_length()] = 6 * rows.index(i) + cols.index(j)
            yield order
            return
        for r in SIX:
            if r in rows:
                continue
            for c in across[r]:
                i, j = r, c
                x, y = rows.copy(), cols.copy()
                while i not in x:
                    x.append(i)
                    y.append(j)
                    i = sum(down[j]) - i
                    j = sum(across[i]) - j
                yield from visit(x, y)

    yield from visit([], [])


def players(g):
    return [i + 1 for i in range(24) if g >> i & 1]


def classify(weeks):
    groups = [[players(g) for g in w] for w in weeks]
    people = list(range(1, 25))
    assert len(weeks) == 7
    unmet = set(combinations(people, 2))
    for w in groups:
        assert sorted(p for g in w for p in g) == people
        for g in w:
            assert len(g) == 4
            for pair in combinations(g, 2):
                unmet.remove(pair)
    trios = [
        list(t) for t in combinations(people, 3) if unmet.issuperset(combinations(t, 2))
    ]
    assert len(trios) == 8 and sorted(p for t in trios for p in t) == people
    best, ties = None, 0
    for i, j in permutations(range(7), 2):
        for order in labellings(weeks[i], weeks[j]):
            # Include the two defining weeks to retain the board shape.
            key = tuple(
                sorted(
                    tuple(sorted(sum(1 << order[p] for p in g) for g in w))
                    for w in groups
                )
            )
            if best is None or key < best:
                best, ties = key, 1
            elif key == best:
                ties += 1
    return best, ties, groups, trios


def representatives(rows):
    counts = Counter()
    reps = {}
    for line in rows:
        masks = list(map(int, line.split()))
        assert len(masks) == 42
        key, ties, groups, trios = classify([masks[k : k + 6] for k in range(0, 42, 6)])
        counts[key] += 1
        reps[key] = {"automorphisms": ties, "fours": groups, "leave": trios}
    return [dict(completions=counts[key], **reps[key]) for key in sorted(reps)]


if __name__ == "__main__":
    ref = json.loads((HERE / "ramsey_results.json").read_text())
    with TemporaryDirectory() as tmp:
        data = subprocess.check_output([sys.executable, HERE / "ramsey.py"])
        assert sha256(data).hexdigest() == ref["sha256"]
        lines = data.splitlines(keepends=True)
        positive = b"".join(
            line
            for i, line in enumerate(lines)
            if ref["batches"][i // ref["batch_size"]][2]
        )
        exe = build(tmp, "cliques")
        proc = subprocess.run(
            [exe, "--seven"], input=positive, stderr=subprocess.PIPE, check=True
        )
        rows = proc.stderr.splitlines()
        assert len(rows) == sum(b[2] for b in ref["batches"])
        reps = representatives(rows)
        assert reps == json.loads((HERE / "seven.json").read_text())
        print(len(rows), "completions,", len(reps), "isomorphism classes")
