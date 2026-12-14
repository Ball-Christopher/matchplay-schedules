"""Check how many histories can survive in a draw with a better peak."""

import subprocess
from pathlib import Path

from retain import histories, scan

HERE = Path(__file__).resolve().parent


def check(m, rows, program, *args):
    result = subprocess.run(
        [HERE / program, str(m), *map(str, args)],
        input=" ".join(str(x) for row in rows for x in row),
        text=True,
        capture_output=True,
        check=True,
    )
    print(m, result.stdout, flush=True)
    if program == "exact":
        assert result.stdout.splitlines()[-1].startswith(f"changes {args[-1]} seeds ")
    elif program == "nine":
        assert result.stdout.count(" nodes") == 8
    else:
        assert result.stdout.startswith(f"excluded {args[0]} retained histories")


if __name__ == "__main__":
    check(4, histories(4), "exact", 3, 0, 9)
    six = histories(6)
    check(6, six, "exact", 2, 0, 9)
    check(6, [[r.index(t) for t in range(6)] for r in six], "exact", 2, 0, 9)
    check(8, histories(8), "extend", 8)
    check(10, histories(10), "extend", 15)
    nine = histories(9)
    sizes = list(scan(nine, 1))
    assert sizes.count(36) == 8 and max(s for s in sizes if s < 36) == 18
    check(9, nine, "nine", 12)
