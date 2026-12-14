"""Build the new draws, optimise physical pair numbers and check scores."""

import json
from pathlib import Path
import subprocess
import sys

Q = Path(__file__).resolve().parents[2] / "qualifying"
sys.path.insert(0, str(Q))
from model import evaluate, walk_key
from build_schemes import relabel


def build(m, words):
    def product(g, y):
        if m == 8:
            return g ^ y
        if m == 9:
            return (g + y) % m
        # Dihedral group on five points. g acts by rotation or reflection.
        return ((g // 5) ^ (y // 5)) * 5 + (g + (y if g < 5 else -y)) % 5

    draw = [[[None] * 4 for _ in range(m)] for _ in range(6)]
    for j, word in enumerate(words):
        for t, y in enumerate(map(int, word)):
            for g in range(m):
                draw[t][product(g, y)][(j + t) % 4] = 4 * g + j
    return draw


def number(d):
    m = len(d[0])
    paths = [
        [next(i for i, p in enumerate(b) if x in p) for b in d] for x in range(m * 4)
    ]
    data = " ".join(map(str, [m] + sum(paths, [])))
    labels = list(
        map(int, subprocess.check_output(["./label"], text=True, input=data).split())
    )
    return [[b[labels.index(i)] for i in range(m)] for b in d]


def save(m, d):
    key = f"M{m}_K4_B6"
    r = evaluate(d)
    print(key, r["score"], r["succession"], r["walk"], flush=True)
    assert r["score"] == (
        (1, 1, 1, 0, 0, 1, 0, 0, 0, 1) if m > 6 else (0, 2, 1, 17, 0, 1, 0, 0, 0, 1)
    )
    data = dict(draw=relabel(d), source="contrib/six-blocks/make.py")
    (Q / "results" / "succession" / (key + ".json")).write_text(json.dumps(data) + "\n")


if __name__ == "__main__":
    d = json.loads((Q / "results/walk/M6_K4_B6.json").read_text())["draw"]
    save(6, number([[[x - 1 for x in p] for p in d[j]] for j in (3, 1, 2, 0, 5, 4)]))
    for m, words in [
        (8, "012346 043561 064172 076415"),
        (9, "012873 046731 053268 087126"),
        (10, "015387 046829 057293 069732"),
    ]:
        save(m, number(build(m, words.split())))
