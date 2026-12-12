"""Exact lanes for fixed weekly groups, then balanced playing positions, in hybrid/verify.py format.

usage: lanes.py raw.json n out.json seconds workers wraps method   (wraps: most wrapped lanes allowed, or min)
Every bowler visits each of the n lane pairs floor(R/n) or ceil(R/n) times (hard constraints).
With wraps = min, uses the fewest wrapped lanes the weekly groups allow."""
import sys, json, os, collections
from ortools.sat.python import cp_model
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3] / "tools"))
from positions import assign
d = json.load(open(sys.argv[1])); n = int(sys.argv[2]); out = sys.argv[3]; tl = float(sys.argv[4]); nw = int(sys.argv[5])
W = [[list(g) for g in w] for w in d["weeks"]]; R = len(W); v = d["players"]; lo, hi = R // n, -(-R // n)
need = [max(0, len(w) - n) for w in W]
for w, k in zip(W, need): assert 2 * k <= sum(len(g) == 2 for g in w), "too few lane pairs"
cap = sum(need) if sys.argv[6] == "min" else int(sys.argv[6])
M = cp_model.CpModel(); Y = {}; wr = []
at = collections.defaultdict(list)
for w in range(R):
    for i, g in enumerate(W[w]):
        for L in range(n):
            Y[w, i, L] = y = M.NewBoolVar("")
            for p in g: at[p, L].append(y)
        M.AddExactlyOne(Y[w, i, L] for L in range(n))
    for L in range(n):
        big = [Y[w, i, L] for i, g in enumerate(W[w]) if len(g) > 2]; two = [Y[w, i, L] for i, g in enumerate(W[w]) if len(g) == 2]
        if (need[w] or cap > sum(need)) and len(two) > 1:
            x = M.NewBoolVar(""); wr.append((w, x)); M.Add(sum(big) + sum(two) <= 1 + x); M.Add(sum(big) + x <= 1)
        else: M.AddAtMostOne(big + two)
if cap == sum(need):
    for w in range(R): 
        if need[w]: M.Add(sum(x for ww, x in wr if ww == w) == need[w])
else: M.Add(sum(x for _, x in wr) <= cap)
k = 0                                      # lane names are interchangeable: pin week 1's larger groups
for i, g in enumerate(W[0]):
    if len(g) > 2: M.Add(Y[0, i, k] == 1); k += 1
for p in range(1, v + 1):
    for L in range(n): M.AddLinearConstraint(sum(at[p, L]), lo, hi)
S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = nw
st = S.Solve(M); print("lanes", n, "wraps", cap, S.StatusName(st), f"{S.WallTime():.0f}s", flush=True)
if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): sys.exit(1)
pos = {}
for s in (2, 3, 4):
    o = assign([[g for g in w if len(g) == s] for w in W], s)
    for w, row in enumerate(o):
        for g in row: pos[w, frozenset(g)] = g
F = []
for w in range(R):
    row = []
    for L in range(n):
        gs = [pos[w, frozenset(g)] for i, g in enumerate(W[w]) if S.Value(Y[w, i, L])]
        row.append(None if not gs else gs[0] if len(gs) == 1 else {"wrapped": gs})
    F.append(row)
method = sys.argv[7] + " Lanes: CP-SAT with exact balance as a hard constraint (lanes.py). Positions: edge colouring (tools/positions.py)."
json.dump({"players": v, "lane_pairs": n, "mix_2_3_4": d["mix"], "weeks": F, "method": method}, open(out, "w"))
