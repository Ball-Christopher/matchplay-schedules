"""For a design: every clash-free split of its weeks into 3 patterns, and whether each
pattern on its own can be laned with zero excess (CP-SAT feasibility, time-limited).
usage: explore_splits.py file.json seconds_per_block [processes]
Prints one line per split: sizes, per-block answer (OPTIMAL = zero excess exists,
INFEASIBLE = proven impossible, UNKNOWN = time limit) and the week indices of each block."""
import sys, json
from collections import Counter
from multiprocessing import Pool
from lanelib import *
path, tl = sys.argv[1], float(sys.argv[2]); nproc = int(sys.argv[3]) if len(sys.argv) > 3 else 4
v, L, blocks, weeks = load(path)

def job(ws):
    st, e, bd, _ = lane_block(v, L, [weeks[i] for i in ws], tl, workers=1, target=0)
    return ws, st

if __name__ == '__main__':
    cols = colourings(weeks)
    print(len(cols), 'clash-free 3-splits; sizes', Counter(tuple(sorted(Counter(c).values(), reverse=True)) for c in cols), flush=True)
    parts = [[tuple(i for i in range(len(weeks)) if c[i] == k) for k in range(3)] for c in cols]
    uniq = sorted({ws for p in parts for ws in p})
    print(len(uniq), 'distinct blocks', flush=True)
    with Pool(nproc) as pool: res = dict(pool.imap_unordered(job, uniq))
    for p in sorted(parts, key=lambda p: sum(res[ws] != 'OPTIMAL' for ws in p)):
        print([(len(ws), res[ws][:5]) for ws in p], [list(ws) for ws in p], flush=True)
