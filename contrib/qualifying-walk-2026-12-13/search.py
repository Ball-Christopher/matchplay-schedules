"""Search every ordinary draw with two or more blocks for less walking.

    uv run --with ortools python search.py MODE MINUTES [id ...]

MODE 0 moves the existing groups; MODE 1 also regroups bowlers where no couple
meets twice (MODE 2: the same, starting cool). The best draw so far is kept in results/best.json as
lane[b][x], bowlers numbered as in the previous library draw.

Draws compare by worst + longest, then worst, then total. Each round asks, for
every allowed longest move L, for a smaller worst + longest, or a better draw
with the same sum, until MINUTES run out.
"""
import json
import math
import random
import sys
import time

from common import HERE, job, lanes, old_schemes, run, stats
from walk_bounds import total_bound  # in qualifying/, which common puts on the path

BEST = HERE / "results/best.json"
# Groups stay fixed: the README or a checker states a construction for them.
FIXED = {"M9_K4_B10", "M10_K4_B10", "M10_K4_B11", "M10_K4_B12", "M8_K4_B10", "M8_K4_B11", "M8_K4_B12",
         "M10_K5_B7", "M10_K5_B8"}


def key(s):
    return s["worst"] + s["longest"], s["worst"], s["total"]


def load():
    return json.loads(BEST.read_text()) if BEST.exists() else {}


def floor(s, old, L):
    t = total_bound(s["M"], s["K"], s["B"], s["score"]["repeats"], old["stays"], L)
    return None if t is None else (math.ceil(t / (s["M"] * s["K"])), t)


def main():
    mode, minutes = int(sys.argv[1]), float(sys.argv[2])
    only = set(sys.argv[3:])
    best = load()
    S = [s for s in old_schemes() if s["B"] > 1 and (not only or s["id"] in only)]
    if mode:   # 1, or 2 = the same starting cool
        S = [s for s in S if s["score"]["max_meet"] == 1 and s["id"] not in FIXED]
    end, fails, rnd = time.time() + 60 * minutes, {}, 0
    while time.time() < end:
        rnd += 1
        jobs, meta = [], {}
        for s in S:
            id, M, K, B = s["id"], s["M"], s["K"], s["B"]
            L0 = lanes(s["draw"])
            o = stats(L0)
            b = best.setdefault(id, dict(lane=L0, mode=0, **o))
            if fails.get(id, 0) >= (3 if mode else 6):
                continue
            sm, todo = b["worst"] + b["longest"], []
            for L in range(1, M):
                f = floor(s, o, L)
                if f is None:
                    continue
                for W in (sm - L - 1, sm - L):
                    if W < f[0] or (W == sm - L and W > b["worst"]):
                        continue
                    if (W, L) == (b["worst"], b["longest"]) and b["total"] <= f[1]:
                        continue
                    todo.append((W, L))
            if not todo:
                fails[id] = 99
                continue
            random.seed(rnd * 1000 + M * 100 + K * 10 + B)
            for W, L in random.sample(todo, min(len(todo), 4 if mode == 0 else 3)):
                j = f"{id}:{W}:{L}"
                meta[j] = id
                its = 2e6 if mode == 0 else 4e6 + 1e6 * M * K * B / 40
                jobs.append(job(j, b["lane"], M, K, W, L, mode, o["stays"], o["maxstay"], o["aba"],
                                seeds=2, iters=its * min(3, 1 + fails.get(id, 0) / 2), seed=rnd * 17 + mode))
        if not jobs:
            break
        random.shuffle(jobs)
        better = set()
        for j, rs in run(jobs).items():
            id = meta[j]
            for *_, lane in rs:
                st = stats(lane)
                if key(st) < key(best[id]):
                    best[id] = dict(lane=lane, mode=max(min(mode, 1), best[id]["mode"]), **st)
                    better.add(id)
        for id in set(meta.values()):
            fails[id] = 0 if id in better else fails.get(id, 0) + 1
        BEST.parent.mkdir(exist_ok=True)
        BEST.write_text(json.dumps(best, separators=(",", ":")))
        print(f"round {rnd}: {len(set(meta.values()))} draws, {len(better)} better, "
              f"sums {sum(b['worst'] for b in best.values())} {sum(b['longest'] for b in best.values())} "
              f"{sum(b['total'] for b in best.values())}, {(end - time.time()) / 60:.0f} min left", flush=True)


if __name__ == "__main__":
    main()
