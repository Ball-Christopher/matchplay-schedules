"""Generate a covering set of triples of clash-free fours weeks."""

import subprocess
from tempfile import TemporaryDirectory

from boards import SIX, build, fixed_board


def inputs():
    for cycles in ((2, 2, 2), (3, 3), (4, 2), (6,)):
        cells, aut = fixed_board(cycles)
        # Reflect one part of each cycle so that the holes become symmetric.
        rev = []
        for k in cycles:
            off = len(rev)
            rev.extend(off + (-i) % k for i in range(k))
        swap = [cells.index((rev[j], rev[i])) for i, j in cells]
        pair = [
            sum(1 << t for t, cell in enumerate(cells) if cell[side] == i)
            for side in (0, 1)
            for i in SIX
        ]
        yield [2 * len(aut), *pair]
        for p in aut:
            yield p
            yield [swap[i] for i in p]


def generate(tmp):
    exe = build(tmp, "ramsey")
    canonical = build(tmp, "canonical")
    data = "".join(" ".join(map(str, line)) + "\n" for line in inputs())
    with subprocess.Popen([canonical], stdin=subprocess.PIPE) as proc:
        subprocess.run([exe], input=data.encode(), stdout=proc.stdin, check=True)
    if proc.returncode:
        raise RuntimeError("failed to reduce triples")


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        generate(tmp)
