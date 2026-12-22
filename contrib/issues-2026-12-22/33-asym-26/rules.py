"""Which symmetries of order two pass the counting rules (README). usage: rules.py [bowlers]
f fixed bowlers, s swapped couples, N4 foursomes with four fixed bowlers, N2 with two fixed and a swapped couple, q = aa'bb',
d = doubles aa', e = orbits of moving doubles. A fixed bowler's other foursomes (one fixed bowler, three others) come in pairs."""
import sys
V = int(sys.argv[1]) if len(sys.argv) > 1 else 26; R = (V - 2) // 3; r = R; Q = V * (V - 2) // 12; W = R + 1
for f in range(0, V, 2):
    s = (V - f) // 2; ok = []
    for N4 in range(0, (f * ((f - 2) // 3)) // 4 + 1 if f else 1):
        N2 = f * (f - 1) // 2 - f // 2 - 6 * N4                      # fixed couples: doubles f/2, six in N4, one in N2
        if N2 < 0 or N2 > s: continue
        N1 = f * r - 4 * N4 - 2 * N2                                 # foursomes with one fixed bowler
        if N1 < 0 or N1 % 2: continue
        if 3 * N1 + N2 + s > s * (2 * s - 1): continue               # couples among moving bowlers: 3 per N1, 1 per N2, s doubles matches
        for q in range(0, (s - N2) // 2 + 1):
            d = s - N2 - 2 * q; e = (s - d) / 2; rest = Q - N4 - N2 - N1 - q
            if e == int(e) and rest >= 0 and rest % 2 == 0: ok.append(dict(N4=N4, N2=N2, q=q, d=d, e=int(e)))
    for o in ok:
        # weeks kept: a fixed bowler's groups in fixed weeks are exactly their fixed groups, so w = 1 + x4 + x2 (needs f > 0)
        ws = []
        for w in range(W % 2, W + 1, 2):
            if f and f * (w - 1) != 4 * o['N4'] + 2 * o['N2']: continue
            m = (W - w) // 2                                         # each moving pair of weeks has a moving doubles orbit or more
            dbl = f // 2 + o['d']                                    # fixed doubles; weeks hold an odd number of doubles
            if o['e'] < m or o['d'] + f // 2 + 2 * o['e'] != V // 2: continue
            if not f and o['d'] < w: continue                        # an odd number of doubles includes a fixed one
            if f and W > w and f * 4 > V: continue                   # moving week: every fixed bowler in a separate foursome
            ws.append(w)
        print('fixed', f, o, 'weeks kept:', ws or 'none')
