"""Cyclic symmetries of order n on (bowlers, lanes, blocks) that pass counting tests. usage: cyc.py M K B LAM n[,n..]"""
import sys
from itertools import product
from math import gcd
def parts(total, ds):
    if len(ds) == 1:
        if total % ds[0] == 0: yield (total//ds[0],)
        return
    for a in range(total//ds[0]+1):
        for r in parts(total-a*ds[0], ds[1:]): yield (a,)+r
def lcm(a, b): return a*b//gcd(a, b)
def ok_prime(M, K, B, lam, p, f, e, k):
    N = M*K; lo, hi = B//M, -(-B//M)
    if k:
        if f > K*e or (f-K*e) % p: return False
        if f < e*(K % p): return False
        if k*(K*e-f)//p > lam*((N-f)//p): return False
        if e == 0 and f: return False
        if f and K*e < f: return False
    if f:
        o = (B-k)//p; good = False
        for j in range(o+1):           # j block orbits put a fixed bowler on fixed lanes
            fixed = (k+p*j); mov = p*(o-j)
            if j and hi < p: continue
            if e*lo <= fixed <= e*hi and (M-e)*lo <= mov <= (M-e)*hi and (e < M or mov == 0): good = True
        if not good: return False
        if p > lam and k < B and f > M: return False
    return True
def cyc(lst, ds):
    out, s = [], 0
    for a, z in zip(lst, ds):
        for _ in range(a): out += [s+(i+1) % z for i in range(z)]; s += z
    return out
def primes(n): return [p for p in range(2, n+1) if n % p == 0 and all(p % q for q in range(2, p))]
def cases(M, K, B, lam, n):
    ds = [d for d in range(1, n+1) if n % d == 0]
    fx = lambda t, m: sum(a*d for a, d in zip(t, ds) if m % d == 0)
    P = [list(parts(x, ds)) for x in (M*K, M, B)]
    for b, l, w in product(*P):
        L = 1
        for t in (b, l, w):
            for a, d in zip(t, ds):
                if a: L = lcm(L, d)
        if L != n: continue
        good = True
        for p in primes(n):
            m = n//p
            if not ok_prime(M, K, B, lam, p, fx(b, m), fx(l, m), fx(w, m)): good = False; break
        if good:
            nm = 'z%d:' % n + '/'.join('+'.join('%dx%d' % (a, d) for a, d in zip(t, ds) if a) for t in (b, l, w))
            yield nm, (cyc(b, ds), cyc(l, ds), cyc(w, ds))
if __name__ == '__main__':
    M, K, B, lam = map(int, sys.argv[1:5])
    for n in map(int, sys.argv[5].split(',')):
        for nm, g in cases(M, K, B, lam, n):
            print('case', nm, 1); [print(*x) for x in g]
