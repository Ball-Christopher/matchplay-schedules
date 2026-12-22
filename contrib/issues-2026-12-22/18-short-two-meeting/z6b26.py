"""26 bowlers, 10 weeks, symmetry of order 6 fixing X and Y (cycles 6,6,6,6,1,1; weeks 6,3,1). X must be in a trio {X,a,g^3 a} in the
3-cycle of weeks and a four with one bowler of each other cycle in the 6-cycle; relabelling makes these {X,0,3} and {X,6,12,18}."""
import sys
from orbit_cp import solve
X, Y = 24, 25; mx = [(2, 1, 7)] * 4 + [(1, 3, 6)] * 2; fx = [(2, [X, Y]), (1, [X, 0, 3]), (0, [X, 6, 12, 18])]
for name, y in (('Y with C0', [Y, 1, 4]), ('Y with C0 (2)', [Y, 2, 5]), ('Y with C1, 0', [Y, 6, 9]), ('Y with C1, 1', [Y, 7, 10]), ('Y with C1, 2', [Y, 8, 11])):
    print(name, solve(26, [6] * 4 + [1] * 2, [6, 3, 1], float(sys.argv[1]), mx, out='tmp/z6b26.json', fix=fx + [(1, y)]), flush=True)
