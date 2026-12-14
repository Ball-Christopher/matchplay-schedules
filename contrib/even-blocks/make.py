"""Regenerate the improved translated draws. Run from this directory."""

import json
import subprocess
import sys
from pathlib import Path

Q = Path(__file__).resolve().parents[2] / "qualifying"
sys.path.insert(0, str(Q))
from build_schemes import relabel
from model import evaluate, walk_key

designs = [
    (7, 0, "034265 052136 061453"),
    (8, 2, "017623 032567 064315"),
    (9, 0, "012873 053268 087126"),
    (10, 2, "029831 037469 082917"),
    (8, 1, "03726514 04235176 06341725"),
    (8, 1, "01763245 02315764 04152637 05631472"),
    (9, 4, "01483527 02846715 06135842"),
    (9, 4, "01483527 02846715 03267481 06135842"),
    (10, 2, "01375986 04917823 08536271"),
    (10, 2, "01295864 02781649 05634791 09348517"),
]


def build(m, mode, words):
    k, b = len(words), len(words[0])

    def product(g, y):
        h = m // 2
        if mode == 1:
            return g ^ y
        if mode in (2, 3):
            return ((g // h) ^ (y // h)) * h + (
                g + (y if mode == 3 or g < h else -y)
            ) % h
        if mode == 4:
            return ((g // 3 + y // 3) % 3) * 3 + (g + y) % 3
        return (g + y) % m

    d = [[[None] * k for _ in range(m)] for _ in range(b)]
    for j, w in enumerate(words):
        for t, y in enumerate(map(int, w)):
            for g in range(m):
                d[t][product(g, y)][(j + t) % k] = k * g + j
    return d


def number(d):
    b, m, k = len(d), len(d[0]), len(d[0][0])
    data = [m, k, b] + [
        next(i for i, p in enumerate(t) if x in p) for x in range(m * k) for t in d
    ]
    labels = list(
        map(
            int,
            subprocess.check_output(
                ["./label"], input=" ".join(map(str, data)), text=True
            ).split(),
        )
    )
    return [[t[labels.index(i)] for i in range(m)] for t in d]


def save(d):
    b, m, k = len(d), len(d[0]), len(d[0][0])
    key = f"M{m}_K{k}_B{b}"
    path = Q / "results" / "succession" / (key + ".json")
    old = evaluate(
        [[[x - 1 for x in p] for p in t] for t in json.loads(path.read_text())["draw"]]
    )
    new = evaluate(d)

    def rank(r):
        return (
            r["succession"]["succ_max"],
            r["succession"]["succ_sum"],
            *walk_key(r["walk"]),
        )

    assert old["score"] == new["score"], (key, old["score"], new["score"])
    caps = json.loads(Path(__file__).with_name("before.json").read_text())[key][-2:]
    assert all(
        new["walk"][f] <= cap for f, cap in zip(("stays", "quick_returns"), caps)
    )
    print(key, rank(old), rank(new), flush=True)
    if rank(new) < rank(old):
        path.write_text(
            json.dumps(
                {
                    "draw": relabel(d),
                    "source": "contrib/even-blocks/" + Path(sys.argv[0]).name,
                }
            )
            + "\n"
        )


if __name__ == "__main__":
    for m, mode, words in designs:
        d = build(m, mode, words.split())
        for cut in range(m if len(d) == m else 1):
            save(number(d[cut:] + d[:cut]))
