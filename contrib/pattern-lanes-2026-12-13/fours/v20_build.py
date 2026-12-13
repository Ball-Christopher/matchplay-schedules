"""Build v20.json from v20_exact.py or v20_lns.py output (patterns with lanes): order the
patterns and weeks.  usage: v20_build.py in.json v20.json"""
import sys, json
import finish
d = json.load(open(sys.argv[1]))
best = None
for seed in range(1, 9):
    seq, blens, c = finish.optimise(d["blocks"], 20, iters=60000, seed=seed)
    print("seed", seed, "cost", c, flush=True)
    if best is None or c < best[2]: best = (seq, blens, c)
src = d.get("base") or d.get("start")
finish.write(sys.argv[2], best[0], best[1], 20,
    ("Start: Z_5 x 4 layers (bowler = 1 + 5*layer + x), three base weeks developed mod 5 + four slope weeks, base "
     "weeks and exact season lanes chosen by complete enumeration (v20_exact.py) for least excess inside patterns. "
     + ("Then improved by CP-SAT large-neighbourhood search with all groups and lanes free (v20_lns.py). " if "start" in d else "")
     + "Pattern and week order by annealing (finish.py). Starting base weeks (point = 5*layer + x): " + json.dumps(src)))
