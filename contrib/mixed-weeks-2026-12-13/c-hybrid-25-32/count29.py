"""Which regular mixes exist by counting for v bowlers in R weeks? Conditions: a2+a3+a4=R, a2+2a3+3a4=v-1, v*a_s divisible by s, weekly shapes sum to totals."""
import itertools, sys
v = int(sys.argv[1])
shapes = [(a, b, c) for a in range(v//2+1) for b in range(v//3+1) for c in range(v//4+1) if 2*a+3*b+4*c == v]
for R in range((v+1)//3, int(sys.argv[2])+1):
    for a4 in range(R+1):
        a3 = v-1-R-2*a4; a2 = R-a3-a4
        if min(a2, a3) < 0: continue
        T = (v*a2, v*a3, v*a4); why = [f'{v}x{a}/{s} not whole' for a, s in zip((a2, a3, a4), (2, 3, 4)) if v*a % s]
        if not why:
            S = {(0, 0, 0)}
            t = tuple(x//s for x, s in zip(T, (2, 3, 4)))
            for _ in range(R): S = {u for x in S for w in shapes for u in [tuple(p+q for p, q in zip(x, w))] if all(p <= q for p, q in zip(u, t))}
            if t not in S: why = ['no set of weekly shapes']
        print(R, f'{a2}/{a3}/{a4}', 'possible' if not why else '; '.join(why))
