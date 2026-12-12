"""v13 with two scored opponents every night: groups from cyclecover.c (quads scored as 4-cycles in the printed order).
usage: ob13.py cyclecover_output out.json"""
import sys
from asymlib import *
W = [[list(map(int, g.split())) for g in l.split('|')] for l in open(sys.argv[1]).read().strip().split('\n\n')[0].splitlines()]
S = {(w, i): [sorted((g[j], g[(j + 1) % len(g)])) for j in range(len(g))] for w, wk in enumerate(W) for i, g in enumerate(wk)}
write(sys.argv[2], W, S, {k: k[1] for k in S}, 4, (0, 6, 0), 0, 'Oberwolfach OP(4,3,3,3): six 2-factors of K13, each foursome scored as a 4-cycle '
      '(opposite bowlers do not score). Annealed with exact lanes built in (cyclecover.c, seed 1); tools/positions.py ordered the groups.')
