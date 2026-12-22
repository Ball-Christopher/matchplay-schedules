"""Every action of a cyclic group of prime order p on 17 bowlers and the weeks of a one-meeting round: python3 all17.py weeks primes seconds_each"""
import sys
from orbit_cp import solve
R = int(sys.argv[1])
for p in map(int, sys.argv[2].split(',')):
    for a in range(17 // p, 0, -1):
        for b in range(R // p, -1, -1):
            c, w = [p] * a + [1] * (17 - p * a), [p] * b + [1] * (R - p * b)
            r = solve(17, c, w, float(sys.argv[3]), out=f'tmp/r17_{R}_{p}_{a}_{b}.json')
            print(R, 'weeks, order', p, f'{a} cycles, {17-p*a} fixed; weeks {b} cycles, {R-p*b} fixed:', r, flush=True)
