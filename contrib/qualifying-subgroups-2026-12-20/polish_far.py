"""Local search: swap two bowlers within a block (pairs and seats) to cut
couples more than two steps apart, keeping no repeat meeting, distinct pairs,
distinct positions and the 2-3 pair links. Then keeps far fixed and cuts walking.
Run: uv run --with numpy python polish_far.py in.json out.json seconds seed"""
import json, sys, random, time
from itertools import combinations
from connect import connect
import numpy as np, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../qualifying"))
import model
draw = json.load(open(sys.argv[1])); out = sys.argv[2]; T = float(sys.argv[3]); random.seed(int(sys.argv[4]))
B, M, K = len(draw), len(draw[0]), len(draw[0][0])
def ok(d):
    n = M * K; meet = set(); pairs = [set() for _ in range(n)]; posn = [set() for _ in range(n)]
    for blk in d:
        for p, pr in enumerate(blk):
            for q, x in enumerate(pr):
                if p in pairs[x] or q in posn[x]: return False
                pairs[x].add(p); posn[x].add(q)
            for e in combinations(sorted(pr), 2):
                if e in meet: return False
                meet.add(e)
    co = {e: 0 for e in combinations(range(M), 2)}
    for V in pairs:
        for e in combinations(sorted(V), 2): co[e] += 1
    return min(co.values()) >= 2 and max(co.values()) <= 3
def key(d, phase):
    c = connect(d); w = model.walk(d)
    wk = (w['worst_walk'] + w['longest_move'], w['worst_walk'], w['total_walk'])
    return (c['far'], -c['lambda2']) + wk if phase == 0 else (c['far'],) + wk
assert ok(draw)
for phase, frac in ((0, 0.6), (1, 0.4)):
    cur = key(draw, phase); end = time.time() + T * frac
    while time.time() < end:
        t = random.randrange(1, B); p1, p2 = random.sample(range(M), 2); q1, q2 = random.randrange(K), random.randrange(K)
        d = [[pr[:] for pr in blk] for blk in draw]
        d[t][p1][q1], d[t][p2][q2] = d[t][p2][q2], d[t][p1][q1]
        if not ok(d): continue
        k = key(d, phase)
        if k <= cur:
            draw, cur = d, k
    print("phase", phase, cur, flush=True)
json.dump(draw, open(out, "w"))
