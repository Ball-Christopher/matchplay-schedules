"""Try all pair assignments and orders for the current groups."""

import argparse
import subprocess
from pathlib import Path

from make import Q, evaluate, json, number, save
from order import candidates

caps = json.loads((Path(__file__).with_name("before.json")).read_text())
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "--limit", type=int, default=0, help="maximum layouts per draw, zero for all"
)
parser.add_argument(
    "--archive", action="store_true", help="also try archived score ties"
)
parser.add_argument(
    "--count",
    action="store_true",
    help="count balanced layouts without trying block orders",
)
parser.add_argument("keys", nargs="+")
args = parser.parse_args()


def search(key, draw, peak, total):
    d = [[[i - 1 for i in g] for g in t] for t in draw]
    b, m, k = len(d), len(d[0]), len(d[0][0])
    paths = [
        next(i for i, p in enumerate(t) if x in p) for x in range(m * k) for t in d
    ]
    data = [m, k, b, *caps[key][-2:], peak, total, *paths]
    print(key, flush=True)
    if args.count:
        subprocess.run(
            ["./layouts", str(args.limit), "count"],
            text=True,
            input=" ".join(map(str, data)),
            check=True,
        )
        return peak, total
    with (
        subprocess.Popen(
            ["./layouts", str(args.limit)],
            text=True,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
        ) as generator,
        subprocess.Popen(
            ["./reorder"], text=True, stdin=subprocess.PIPE, stdout=subprocess.PIPE
        ) as proc,
    ):
        generator.stdin.write(" ".join(map(str, data)) + "\n")
        generator.stdin.close()
        best = None
        orders = 0
        for line in generator.stdout:
            v = list(map(int, line.split()))
            v[5:7] = [peak, total]
            proc.stdin.write(" ".join(map(str, v)) + "\n")
            proc.stdin.flush()
            if proc.stdout.readline().strip() != f"{m} {k} {b}":
                raise RuntimeError("unexpected reorder output")
            while True:
                out = proc.stdout.readline().split()
                if out[0] == "orders":
                    orders += int(out[1])
                    break
                peak, total = map(int, out[1:3])
                best = [
                    sorted(d[t], key=lambda group: v[7 + group[0] * b + t])
                    for t in map(int, out[3])
                ]
                print(peak, total, flush=True)
                save(number(best))
        proc.stdin.close()
        if generator.wait() or proc.wait():
            raise RuntimeError("layout or block-order search failed")
    print("orders", orders, flush=True)

    return peak, total


library = {r["id"]: r for r in json.loads((Q / "schemes.json").read_text())["schemes"]}
for key in args.keys:
    if key in ("M8_K4_B10", "M10_K4_B10"):
        parser.error("linked draws require session constraints")
    draw = json.loads((Q / "results" / "succession" / (key + ".json")).read_text())[
        "draw"
    ]
    current = evaluate([[[x - 1 for x in p] for p in t] for t in draw])
    g = current["succession"]
    best = search(key, draw, g["succ_max"], g["succ_sum"])
    if args.archive:
        for source, other in candidates(library[key]):
            if source in ("start", "succession") or other == draw:
                continue
            if (
                evaluate([[[x - 1 for x in p] for p in t] for t in other])["score"]
                == current["score"]
            ):
                print(source, flush=True)
                best = search(key, other, *best)
