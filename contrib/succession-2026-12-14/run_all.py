"""Run full.cpp on every qualifying draw, from every library draw that ties the
recommended one on all ten score fields.  Best per draw -> results/best.json
(kept across runs; a result replaces the stored one only if its key is smaller).

    python3 run_all.py SECONDS_SCALE PASS [ID ...]

PASS seeds the search (use a new number for each pass); pass 1 also tries
exact_fixed.py (best layout and block order for the recommended draw's groups).

Draws that carry stated nesting properties (see special.py in
contrib/qualifying-walk-2026-12-13) are left alone.
"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q = HERE.parents[1] / "qualifying"
sys.path.insert(0, str(Q))
from model import SCORE_FIELDS, evaluate, rule_draw, succ_key, walk_key
sys.path.insert(0, str(HERE))

NESTED = {"M8_K4_B10", "M8_K4_B11", "M8_K4_B12", "M10_K4_B10", "M10_K4_B11", "M10_K5_B7", "M10_K5_B8"}
OUT = HERE / "results" / "best.json"
STORE = json.load(open(OUT)) if OUT.exists() else {}


def relabel(draw):
    first = [x for pr in draw[0] for x in pr]
    rel = {a: i for i, a in enumerate(first)}
    return [[[rel[x] for x in pr] for pr in blk] for blk in draw]


def seeds(s):
    """0-based draws from the library that score the same as the recommended draw."""
    out = [relabel([[[x - 1 for x in pr] for pr in b] for b in s["draw"]])]
    if s.get("rule"):
        r = s["rule"]
        out.append(relabel(rule_draw(s["M"], s["K"], s["B"], r["d"], r["pi"])))
    for d in ("opt", "astra", "walk"):
        p = Q / "results" / d / f"{s['id']}.json"
        if p.exists():
            out.append(relabel(json.load(open(p))["draw"]))
    target = tuple(s["score"][f] for f in SCORE_FIELDS)
    uniq = []
    for d in out:
        if tuple(evaluate(d)["score"]) == target and d not in uniq:
            uniq.append(d)
    return uniq


def full_key(d):
    """Ten score fields, then takeovers, then walking (the ten fields can only tie
    or improve: the search treats the stored score as caps)."""
    r = evaluate(d)
    return (*r["score"], *succ_key(r["succession"]), *walk_key(r["walk"]))


def run(s, d, secs, seed):
    M, K, B = s["M"], s["K"], s["B"]
    inp = (f"{M} {K} {B} {secs} {seed} {s['walk']['stays']} {s['walk']['quick_returns']}\n"
           + " ".join(str(s["score"][f]) for f in SCORE_FIELDS) + "\n"
           + "\n".join(" ".join(str(x) for pr in b for x in pr) for b in d) + "\n")
    out = subprocess.run([str(HERE / "full")], input=inp, capture_output=True, text=True, check=True).stdout.split("\n")
    return [[list(map(int, l.split()))[p * K:(p + 1) * K] for p in range(M)] for l in out[1:B + 1]]


def job(args):
    s, scale, pas = args
    M, K, B = s["M"], s["K"], s["B"]
    target = tuple(s["score"][f] for f in SCORE_FIELDS)
    w0 = s["walk"]
    best = None
    starts = seeds(s)
    if pas > 1 and s["id"] in STORE:
        starts.append(STORE[s["id"]]["draw"])
    for i, d in enumerate(starts):
        secs = max(2.0, scale * M * K * B / 100)
        nd = run(s, d, secs, 1000 * pas + i)
        r = evaluate(nd)
        ok = (tuple(r["score"]) <= target and r["walk"]["stays"] <= w0["stays"]
              and r["walk"]["quick_returns"] <= w0["quick_returns"])
        if ok and (best is None or full_key(nd) < full_key(best)):
            best = nd
    if B <= min(M, 8) and pas == 1:    # exact optimum with the recommended draw's groups
        try:      # own process with a time limit: layout counting can blow up (M10_K4_B8)
            out = subprocess.run([sys.executable, str(HERE / "exact_fixed.py"), "--json", s["id"]],
                                 capture_output=True, text=True, timeout=300, check=True).stdout
            r = json.loads(out)
        except subprocess.TimeoutExpired:
            r = None
        if r is not None:
            nd = relabel(r["draw"]); ev = evaluate(nd)
            if tuple(ev["score"]) <= target and (best is None or full_key(nd) < full_key(best)):
                best = nd
    return s["id"], best


def main():
    scale, pas = float(sys.argv[1]), int(sys.argv[2])
    S = json.load(open(Q / "schemes.json"))["schemes"]
    want = set(sys.argv[3:])
    todo = [s for s in S if s["B"] >= 2 and s["id"] not in NESTED and (not want or s["id"] in want)]
    store = STORE
    todo.sort(key=lambda s: -s["M"] * s["K"] * s["B"])   # long jobs first
    with ThreadPoolExecutor(os.cpu_count() - 2) as ex:
        futs = [ex.submit(job, (s, scale, pas)) for s in todo]
        for f in as_completed(futs):
            id, d = f.result()
            if d is None:
                print(id, "no valid result", flush=True); continue
            old = store.get(id)
            if old is None or full_key(d) < full_key(old["draw"]):
                store[id] = {"draw": d, "key": list(full_key(d))}
                OUT.parent.mkdir(exist_ok=True)
                json.dump(store, open(OUT, "w"))
            print(id, store[id]["key"], flush=True)


if __name__ == "__main__":
    main()
