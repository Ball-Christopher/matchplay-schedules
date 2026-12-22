"""Season counts for 38 bowlers, 13 weeks, mix 1/0/12, by brute force over the split of each week, then the order-three cases."""
from collections import Counter
from itertools import combinations_with_replacement as cwr
# a week: d separate scored doubles, s stars, f full fours: 2d + 4s + 4f = 38, lane pairs f + s + ceil(d/2) = 10
wk = [(d, s, (38 - 2 * d - 4 * s) // 4) for s in range(5) for d in range(1, 20, 2) if 2 * d + 4 * s <= 38]
assert all(f + s + (d + 1) // 2 == 10 for d, s, f in wk)
for S in range(0, 13):                      # one-opponent nights: 2D + 3S = 38, D odd total over 13 odd weeks
    if (38 - 3 * S) % 2 or (38 - 3 * S) // 2 < 13: continue
    D = (38 - 3 * S) // 2
    if (D - 13) % 2: continue
    F = (13 * 38 - 2 * D - 4 * S) // 4; assert 6 * F + 3 * S + D == 703
    print('stars', S, 'doubles', D, 'full fours', F, 'extra pairs of doubles to place', (D - 13) // 2)
# no stars, order three, two fixed bowlers (partners): fixed weeks 1 mod 3; the fixed bowlers' week has 1 or 7 doubles, other fixed weeks 3
for w0 in range(1, 14, 3):
    for own in (1, 7, 13):
        for orb in cwr((1, 3, 5, 7), (13 - w0) // 3):
            if own + 3 * (w0 - 1) + 3 * sum(orb) == 19: print('no stars, order 3: fixed weeks', w0, 'doubles in the fixed bowlers\' week', own, 'in the moved weeks', orb)
