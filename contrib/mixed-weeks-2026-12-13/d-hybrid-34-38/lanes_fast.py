"""Lanes by annealing (lane_anneal.c), then balanced positions, written in hybrid/verify.py format.
usage: lanes_fast.py raw.json n out.json seconds seed method [--extra wraps] [--off]   (--off: save the best even if not exact)"""
import sys, json, os, subprocess
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3] / "tools"))
from positions import assign
raw, n, out, secs, seed, method = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6]
ex = int(sys.argv[sys.argv.index("--extra") + 1]) if "--extra" in sys.argv else 0
d = json.load(open(raw)); W = d["weeks"]; R = len(W); v = d["players"]
inp = f"{v} {R} {n} {ex}\n" + "\n".join(f"{len(w)} " + " ".join(f"{len(g)} " + " ".join(map(str, g)) for g in w) for w in W)
exe = os.environ.get("LANE_EXE", "./lane_anneal")
t = list(map(int, subprocess.run(["nice", "-n", "10", exe, secs, seed], input=inp, capture_output=True, text=True).stdout.split()))
E = t.pop(0); print("lanes", n, "penalty", E, flush=True)
if E and "--off" not in sys.argv: sys.exit(1)
pos = {}
for s in (2, 3, 4):
    for w, row in enumerate(assign([[g for g in w if len(g) == s] for w in W], s)):
        for g in row: pos[w, frozenset(g)] = g
F = []
for w in range(R):
    row = []
    for L in range(n):
        k = t.pop(0); gs = [pos[w, frozenset(W[w][t.pop(0)])] for _ in range(k)]
        row.append(None if not k else gs[0] if k == 1 else {"wrapped": gs})
    F.append(row)
json.dump({"players": v, "lane_pairs": n, "mix_2_3_4": d["mix"], "weeks": F,
           "method": method + " Lanes: annealing (lane_anneal.c). Positions: edge colouring (tools/positions.py)."}, open(out, "w"))
