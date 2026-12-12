"""25 bowlers 0/6/4 in 10 weeks: Z_5 on 5 tracks, two week orbits ((7 trios,1 four) and (3,4)), plus an extra multiplier x->a x with track permutation."""
import json, sys, itertools
from ptwin import solve
out = sys.argv[1]; T = float(sys.argv[2]); pt = lambda x, i: i * 5 + x % 5
sh = tuple(pt(x + 1, i) for i in range(5) for x in range(5))
PI = {'id': (0,1,2,3,4), '2': (1,0,2,3,4), '22': (1,0,3,2,4), '3': (1,2,0,3,4), '4': (1,2,3,0,4), '5': (1,2,3,4,0), '32': (1,2,0,4,3)}
for a in (4, 1, 2):
    for nm, pi in PI.items():
        if a == 1 and nm == 'id': continue
        ph = tuple(pt(a * x, pi[i]) for i in range(5) for x in range(5))
        st, W = solve(25, {2: 0, 3: 6, 4: 4}, [sh, ph], [([ph], (0, 7, 1)), ([ph], (0, 3, 4))], T)
        print('mult', a, 'tracks', nm, st, flush=True)
        if W: json.dump({'weeks': W}, open(out, 'w')); sys.exit()
