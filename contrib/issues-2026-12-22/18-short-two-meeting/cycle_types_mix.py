"""Copied from d-hybrid-34-38/cycle_types.py, with classes of bowlers of different mixes."""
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
def feasible(cyc, mixes, wt):
    """cyc: list of cycle lengths, mixes: one per cycle"""
    pt = tuple(sorted({c: cyc.count(c) for c in cyc}.items())); done = set()
    for s, mix in zip(cyc, mixes):
        if (s, mix) in done: continue
        done.add((s, mix)); K = split(pt, s); K[1] -= 1
        W = split(wt, s); wl = tuple(sorted((l for l, k in W.items() for _ in range(k)), reverse=True))
        if not share(wl, tuple(sorted(K.items())), mix): return False
    return True
def types(classes, R, m):
    """classes: list of (number of bowlers, mix); yields (cycles, mixes, week cycles)"""
    ds = [d for d in range(m, 0, -1) if m % d == 0]
    for ch in __import__("itertools").product(*[list(parts(n, ds)) for n, _ in classes]):
        cyc = [(c, x) for pt, (_, x) in zip(ch, classes) for c, k in pt for _ in range(k)]
        cyc.sort(key=lambda z: -z[0])
        L = [c for c, _ in cyc]; M = [x for _, x in cyc]
        for wt in parts(R, ds):
            if lcm(*L, *[c for c, _ in wt]) == m and lcm(*L) == m and feasible(L, M, wt): yield L, M, [c for c, k in wt for _ in range(k)]
