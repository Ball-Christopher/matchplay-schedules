"""Copy draws from results/best.json that beat the library's draw on
(ten fields, turn_key, walking) to qualifying/results/sharing/ (1-based), and
print what changed.   python3 write_results.py"""
import json
from run_all import OUT, Q, evaluate, full_key, ok, zero

S = {s["id"]: s for s in json.load(open(Q / "schemes.json"))["schemes"]}
store = json.load(open(OUT))
dst = Q / "results" / "sharing"
dst.mkdir(exist_ok=True)
n = 0
for id, v in sorted(store.items()):
    s, d = S[id], v["draw"]
    cur = zero(s["draw"])
    if not ok(s, d) or full_key(d) >= full_key(cur):
        continue
    a, b = evaluate(cur), evaluate(d)
    print(f'{id:11} share {a["sharing"]["share_max"]}/{a["sharing"]["share_over"]} -> '
          f'{b["sharing"]["share_max"]}/{b["sharing"]["share_over"]} (even {b["sharing"]["share_target"]}); '
          f'takeovers {a["succession"]["succ_max"]}/{a["succession"]["succ_sum"]} -> '
          f'{b["succession"]["succ_max"]}/{b["succession"]["succ_sum"]}; '
          f'walk {a["walk"]["total_walk"]} -> {b["walk"]["total_walk"]}')
    json.dump({"id": id, "draw": [[[x + 1 for x in pr] for pr in blk] for blk in d],
               "source": "contrib/sharing-2026-12-15"}, open(dst / f"{id}.json", "w"))
    n += 1
print(n, "draws written")
