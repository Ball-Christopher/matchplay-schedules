"""4w12-moves-x2: every round-2 arrangement that keeps the file's totals, with the junction limits given.
Round 2 may be any week order of the design with the same same-lane/repeat-meeting totals as now, forwards, with any
lane-pair relabelling and any renaming. usage: moves.py"""
import itertools, time
from orders_lib import orders_of
from rename import *
f = "4way/v12_moves_x2"; d, A, B, k, v, miss = load(f); lim = limits(A, B, v)
arr = orders_of(B, v); print("orders of round 2 as laid, spread <= 2, by (stay, meet):", Counter(o[:2] for o in arr), flush=True)
for js, jm in ((0, 12), (1, 5), (1, 6), (2, 4)):
    c = Counter(); hit = []
    for s, m, o in arr:
        if (s, m) != (24, 36): continue
        for pm in itertools.permutations(range(3)):
            C = [[B[i][q] for q in pm] for i in o]; st, sg, t = solve(A, C, miss, k, v, (js, jm, None, lim[3]), 60); c[st] += 1
            if sg: W = A+[[tuple(sg[p] for p in g) for g in w] for w in C]; hit.append((sum(junction(W[t-1], W[t])[2] for t in range(1, 22)), o, pm, W))
    print("junction at most", js, "stays,", jm, "couples:", dict(c), "best walk", min(hit)[0] if hit else None, flush=True)
    if hit and js == 2:
        W = min(hit)[3]; json.dump({"weeks": W}, open(H/"groups"/"4way_v12_moves_x2_groups.json", "w")); break
