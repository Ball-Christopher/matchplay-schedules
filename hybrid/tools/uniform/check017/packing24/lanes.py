"""Verify the 13-player lane witness and exclude 14 in all seven-week types."""

import json
import subprocess
import sys
from itertools import permutations
from tempfile import TemporaryDirectory

from boards import HERE, build
from seven import labellings


def mask(group):
    return sum(1 << (p - 1) for p in group)


def image(groups, order):
    return frozenset(
        frozenset(frozenset(order[p] for p in g) for g in w) for w in groups
    )


def check(exe, rep):
    groups = rep["fours"]
    weeks = [[mask(g) for g in w] for w in groups]
    # Place two weeks on a fixed board, then map every other ordered
    # pair there. Explicitly verify every permutation used for pruning.
    base = next(labellings(*weeks[:2]))
    reverse = {v: k for k, v in base.items()}
    expected = image(groups, base)
    aut = set()
    season = groups + [rep["leave"]]
    original = image(season, range(25))
    for a, b in permutations(weeks, 2):
        for order in labellings(a, b):
            if image(groups, order) == expected:
                perm = [0] + [reverse[order[i]] for i in range(1, 25)]
                assert (
                    sorted(perm) == list(range(25)) and image(season, perm) == original
                )
                aut.add(tuple(i - 1 for i in perm[1:]))
    assert len(aut) == rep["automorphisms"]
    rows = [*weeks, list(map(mask, rep["leave"])), [len(aut)], *sorted(aut)]
    data = "".join(" ".join(map(str, line)) + "\n" for line in rows)
    checked = int(subprocess.check_output([exe], input=data, text=True))
    print(
        len(aut), "symmetries,", checked, "surviving targets, none feasible", flush=True
    )
    assert checked > 0


if __name__ == "__main__":
    witness = HERE / "v24_0-1-7.json"
    result = subprocess.check_output(
        [sys.executable, HERE.parents[3] / "verify.py", witness], text=True
    )
    info = json.loads(result.splitlines()[0])
    assert info["valid"] and info["format_fair"] and info["mix_2_3_4"] == [[0, 1, 7]]
    assert info["v"] == 24 and info["lane_pairs"] == 8
    assert info["lane_off_bowlers"] == 11 and info["position_off"] == 0
    print("13 exact bowlers, balanced positions", flush=True)
    with TemporaryDirectory() as tmp:
        exe = build(tmp, "lanes")
        for rep in json.loads((HERE / "seven.json").read_text()):
            check(exe, rep)
