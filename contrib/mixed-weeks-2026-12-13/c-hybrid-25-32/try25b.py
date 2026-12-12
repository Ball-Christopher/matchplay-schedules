"""25 bowlers 0/6/4 in 10 weeks: order-3 symmetry (one fixed bowler, 2+2 fixed weeks) extended to Z_6 or S_3."""
import json, sys
from ptwin import solve
out = sys.argv[1]; T = float(sys.argv[2]); a7, b4 = (0, 7, 1), (0, 3, 4)
for name in ('Z6', 'S3'):
    for b in (0, 2, 4, 6, 8):
        if name == 'Z6' and b > 3: continue      # an involution may fix at most ten bowlers
        r = list(range(25)); t = list(range(25)); pos = 0
        for _ in range((24 - 3 * b) // 6):
            for e in (0, 1):
                for x in range(3):
                    r[pos + 3 * e + x] = pos + 3 * e + (x + 1) % 3
                    t[pos + 3 * e + x] = pos + 3 * (1 - e) + (x if name == 'Z6' else -x % 3)
            pos += 6
        for _ in range(b):
            for x in range(3):
                r[pos + x] = pos + (x + 1) % 3; t[pos + x] = pos + (x if name == 'Z6' else -x % 3)
            pos += 3
        r, t = tuple(r), tuple(t)
        if len(sys.argv) > 3 and (name, str(b)) != tuple(sys.argv[3].split(',')): continue   # optional single case, e.g. Z6,0
        for fa in (0, 1):
            for fb in (0, 1):
                sp = [([t], a7), ([t], b4)] + ([([r, t], a7)] * 2 if fa else [([r], a7)]) + ([([r, t], b4)] * 2 if fb else [([r], b4)])
                st, W = solve(25, {2: 0, 3: 6, 4: 4}, [r, t], sp, T)
                print(name, 'three-orbits', b, 'A fixed' if fa else 'A swapped', 'B fixed' if fb else 'B swapped', st, flush=True)
                if W: json.dump({'weeks': W}, open(out, 'w')); sys.exit()
