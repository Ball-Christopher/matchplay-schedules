"""Run share.cpp on every qualifying draw that is not already evenly shared.

    python3 run_all.py SECONDS_SCALE PASS [ID ...]

Starts: the recommended draw, and every saved draw that ties it on the ten
fields (results/opt, astra, walk, succession).  A result is accepted only if the
ten fields tie or improve, the worst takeover gap does not rise, and
stays and quick returns do not rise above the recommended draw's.  Best per
draw kept in results/best.json (0-based); write_results.py copies improvements
to qualifying/results/sharing (1-based).  The seven nested draws are left alone.
"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q = HERE.parents[1] / "qualifying"
sys.path.insert(0, str(Q))
from model import SCORE_FIELDS, evaluate, turn_key, walk_key

NESTED = {"M8_K4_B10", "M8_K4_B11", "M8_K4_B12", "M10_K4_B10", "M10_K4_B11", "M10_K5_B7", "M10_K5_B8"}
OUT = HERE / "results" / "best.json"
STORE = json.load(open(OUT)) if OUT.exists() else {}


def relabel(draw):
    rel = {a: i for i, a in enumerate(x for pr in draw[0] for x in pr)}
    return [[[rel[x] for x in pr] for pr in blk] for blk in draw]


def zero(d):
    return [[[x - 1 for x in pr] for pr in b] for b in d]


def seeds(s):
    out = [relabel(zero(s["draw"]))]
    for d in ("succession", "sharing", "walk", "opt", "astra"):
        p = Q / "results" / d / f"{s['id']}.json"
        if p.exists():
            out.append(relabel(zero(json.load(open(p))["draw"])))
    target = tuple(s["score"][f] for f in SCORE_FIELDS)
    uniq = []
    for d in out:
        if tuple(evaluate(d)["score"]) == target and d not in uniq:
            uniq.append(d)
    return uniq


def full_key(d):
    r = evaluate(d)
    return (*r["score"], *turn_key(r), *walk_key(r["walk"]))


def run(s, d, secs, seed):
    M, K, B = s["M"], s["K"], s["B"]
    sc = s["succession"]
    inp = (f"{M} {K} {B} {secs} {seed} {s['walk']['stays']} {s['walk']['quick_returns']} "
           f"{sc['succ_max']}\n"
           + " ".join(str(s["score"][f]) for f in SCORE_FIELDS) + "\n"
           + "\n".join(" ".join(str(x) for pr in b for x in pr) for b in d) + "\n")
    out = subprocess.run([str(HERE / "share")], input=inp, capture_output=True, text=True, check=True).stdout.split("\n")
    return [[list(map(int, l.split()))[p * K:(p + 1) * K] for p in range(M)] for l in out[1:B + 1]]


def ok(s, d):
    r = evaluate(d)
    return (tuple(r["score"]) <= tuple(s["score"][f] for f in SCORE_FIELDS)
            and r["succession"]["succ_max"] <= s["succession"]["succ_max"]
            and r["walk"]["stays"] <= s["walk"]["stays"]
            and r["walk"]["quick_returns"] <= s["walk"]["quick_returns"])


def job(s, scale, pas):
    M, K, B = s["M"], s["K"], s["B"]
    starts = seeds(s)
    if s["id"] in STORE:
        starts.append(STORE[s["id"]]["draw"])
    best = starts[0]
    for i, d in enumerate(starts):
        nd = run(s, d, max(24.0, scale * M * K * B / 100), 1000 * pas + i)
        if ok(s, nd) and full_key(nd) < full_key(best):
            best = nd
    return s["id"], best


def main():
    scale, pas = float(sys.argv[1]), int(sys.argv[2])
    want = set(sys.argv[3:])
    S = json.load(open(Q / "schemes.json"))["schemes"]
    todo = []
    for s in S:
        if s["B"] < 2 or s["id"] in NESTED or (want and s["id"] not in want):
            continue
        if evaluate(zero(s["draw"]))["sharing"]["share_over"] == 0:
            continue
        todo.append(s)
    todo.sort(key=lambda s: -s["M"] * s["K"] * s["B"])
    print(len(todo), "draws", flush=True)
    with ThreadPoolExecutor(os.cpu_count() - 2) as ex:
        futs = [ex.submit(job, s, scale, pas) for s in todo]
        for f in as_completed(futs):
            id, d = f.result()
            old = STORE.get(id)
            if old is None or full_key(d) < full_key(old["draw"]):
                STORE[id] = {"draw": d, "key": list(full_key(d))}
                OUT.parent.mkdir(exist_ok=True)
                json.dump(STORE, open(OUT, "w"))
            print(id, STORE[id]["key"], flush=True)


if __name__ == "__main__":
    main()
