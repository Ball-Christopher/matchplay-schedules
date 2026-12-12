"""List the cycle types a cyclic automorphism of order m can have on bowlers and weeks.

usage: cycle_types.py v a2-a3-a4 m
Filter (exact counting): take a bowler x in a cycle of length s and let K = <g^s> fix x. In a week whose
K-cycle has length l, x's group is fixed by <(g^s)^l>, so the l images of the group cover whole K-cycles
of other bowlers: their lengths are l*j with the j's adding up to (group size - 1). Every other bowler is
met once, so the K-cycles of bowlers must be shared out exactly among the K-cycles of weeks, with
a2/a3/a4 nights of each size."""
import sys
from math import gcd, lcm
from functools import lru_cache
def parts(n, ds):
    """multisets of divisors ds summing to n"""
    if not ds:
        if n == 0: yield ()
        return
    d = ds[0]
    for k in range(n // d, -1, -1):
        for r in parts(n - d * k, ds[1:]): yield ((d, k),) * (k > 0) + r
def split(t, s):
    """cycle type of g^s"""
    out = {}
    for c, k in t: g = gcd(c, s); out[c // g] = out.get(c // g, 0) + k * g
    return out
@lru_cache(None)
def share(weeks, pts, mix):
    """weeks: sorted tuple of K-week cycles; pts: tuple of (len, count); mix left"""
    if not weeks: return all(k == 0 for _, k in pts) and mix == (0, 0, 0)
    l, rest = weeks[0], weeks[1:]; P = dict(pts)
    for js in ((1,), (2,), (1, 1), (3,), (1, 2), (1, 1, 1)):
        k = sum(js) - 1
        if mix[k] < l: continue
        Q = dict(P); ok = True
        for j in js:
            if Q.get(l * j, 0) < 1: ok = False; break
            Q[l * j] -= 1
        if not ok: continue
        m2 = list(mix); m2[k] -= l
        if share(rest, tuple(sorted(Q.items())), tuple(m2)): return True
    return False
def feasible(pt, wt, mix):
    for s, _ in pt:
        K = split(pt, s); K[1] -= 1
        W = split(wt, s); wl = tuple(sorted((l for l, k in W.items() for _ in range(k)), reverse=True))
        if not share(wl, tuple(sorted(K.items())), mix): return False
    return True
def types(v, mix, m):
    R = sum(mix); ds = [d for d in range(m, 0, -1) if m % d == 0]
    for pt in parts(v, ds):
        if lcm(*[c for c, _ in pt]) != m: continue
        for wt in parts(R, ds):
            if feasible(pt, wt, mix): yield pt, wt
if __name__ == "__main__":
    v = int(sys.argv[1]); mix = tuple(map(int, sys.argv[2].split("-")))
    f = lambda t: ",".join(f"{c}x{k}" for c, k in t)
    for pt, wt in types(v, mix, int(sys.argv[3])): print(f(pt), f(wt))
