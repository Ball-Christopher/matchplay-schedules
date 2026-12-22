"""The one surviving action of order 3 for each round, split into cases by relabelling: python3 z3cases.py a17|b23|b26 seconds_each
Cycle i = bowlers 3i,3i+1,3i+2; X, Y = the two fixed bowlers. Turning a cycle (3i -> 3i+1 -> 3i+2) commutes with the symmetry, so the
groups X is in during the base weeks can all be taken to use bowler 3i of each cycle."""
import sys
from orbit_cp import solve
def grp(x, c): return [x] + [3 * i for i in c]
n, secs = sys.argv[1], float(sys.argv[2])
if n == 'a17':     # weeks 3,3,1. X Y share the fixed week's group (otherwise they meet three times); X meets the five cycles as a trio + a four
    X, Y = 15, 16; J = [([3] * 5 + [1] * 2, [3, 3, 1], None, [(2, [X, Y]), (0, grp(X, (0, 1))), (1, grp(X, (2, 3, 4)))])]
elif n == 'b23':   # weeks 3,3,1,1,1. Fixed weeks {XY}; {X C0}{Y C1}; {X C2}{Y C3}. X's trio takes two of C1 C3 C4 C5 C6, its four the rest
    X, Y = 21, 22; F = [(2, [X, Y]), (3, [X, 0, 1, 2]), (3, [Y, 3, 4, 5]), (4, [X, 6, 7, 8]), (4, [Y, 9, 10, 11])]; mx = [(2, 1, 6)] * 7 + [(1, 3, 5)] * 2; J = []
    for t in ((1, 3), (1, 4), (4, 5)): J.append(([3] * 7 + [1] * 2, [3, 3, 1, 1, 1], mx, F + [(0, grp(X, t)), (1, grp(X, [i for i in (1, 3, 4, 5, 6) if i not in t]))]))
else:              # weeks 3,3,3,1. Fixed week has {XY}; X meets the eight cycles as a trio and two fours
    X, Y = 24, 25; mx = [(2, 1, 7)] * 8 + [(1, 3, 6)] * 2; J = [([3] * 8 + [1] * 2, [3, 3, 3, 1], mx, [(3, [X, Y]), (0, grp(X, (0, 1))), (1, grp(X, (2, 3, 4))), (2, grp(X, (5, 6, 7)))])]
for c, w, m, fx in J: print(n, fx, solve(sum(c), c, w, secs, m, out=f'tmp/z3_{n}.json', fix=fx), flush=True)
