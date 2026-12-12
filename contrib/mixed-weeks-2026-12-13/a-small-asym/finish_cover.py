"""Score, lane (exact) and order a given cover. usage: finish_cover.py cover.txt lanepairs a1-a2-a3 out.json 'method' [lane time]"""
import sys
from asymlib import *
W = read(open(sys.argv[1]).read()); n = int(sys.argv[2]); mix = tuple(map(int, sys.argv[3].split('-'))); tl = float(sys.argv[6]) if len(sys.argv) > 6 else 120
s = score(W, mix, 120); assert not isinstance(s, str), s
nm, off, L = lanes(W, n, tl); print('exact lanes:', nm)
if L is None:
    nm, off, L = lanes(W, n, tl, True); print('fewest bowlers off:', nm, off)
write(sys.argv[4], W, s, L, n, mix, off, sys.argv[5])
