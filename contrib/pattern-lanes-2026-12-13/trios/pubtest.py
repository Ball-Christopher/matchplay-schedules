import sys
from lanelib import *
v, L, blocks, weeks = load(sys.argv[1]); a = 0
for b in blocks:
    st, e, bd, _ = lane_block(v, L, weeks[a:a + b], float(sys.argv[2]), workers=4, target=0)
    print(sys.argv[1], b, st, flush=True); a += b
