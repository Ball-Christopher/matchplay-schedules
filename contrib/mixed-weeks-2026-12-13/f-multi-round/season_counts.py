"""Counting: shortest seasons of L one-meeting rounds (= L oil patterns) in which every bowler has the same mix
over the SEASON, though not necessarily within each round. Regular groups (2-4, all couples score).
Each round of w weeks: week shapes are partitions of v into 2s, 3s and 4s; sum of couples = v(v-1)/2;
a bowler's round type is (a2,a3,a4) with a2+a3+a4=w and a2+2a3+3a4=v-1, so 2a2+a3 = D = 3w-(v-1)."""
import sys, math, itertools
from functools import lru_cache
def shapes(v): return [((v-3*t-4*q)//2, t, q) for q in range(v//4+1) for t in range((v-4*q)//3+1) if (v-3*t-4*q)%2==0]
@lru_cache(None)
def rounds(v, w):
    """all (T2,T3) totals (T4 follows) of w weeks covering v(v-1)/2 couples, with a2 types in range"""
    S={(0,0,0)}; sh=shapes(v); C=v*(v-1)//2; mx=max(a+3*b+6*c for a,b,c in sh); mn=min(a+3*b+6*c for a,b,c in sh)
    for i in range(w):
        left=w-i-1
        S={n for s in S for a,b,c in sh for n in [(s[0]+a,s[1]+b,s[2]+c)] if n[0]+3*n[1]+6*n[2]+left*mn<=C<=n[0]+3*n[1]+6*n[2]+left*mx}
    D=3*w-(v-1)
    return sorted({(a,b,c) for a,b,c in S if a+3*b+6*c==C and 0<=2*a<=v*(D//2)})
def seasons(v, L, W):
    """list of (mix, round splits) for total W weeks"""
    out={}; lo=math.ceil((v-1)/3)
    for ws in itertools.combinations_with_replacement(range(lo, W+1), L):
        if sum(ws)!=W: continue
        D=3*W-L*(v-1)
        for a2 in range(D//2+1):
            a3=D-2*a2; a4=W-a2-a3
            if a4<0 or v*a2%2 or v*a3%3 or v*a4%4: continue
            sets=[{a for a,b,c in rounds(v,w)} for w in ws]
            S={0}
            for s in sets: S={x+y for x in S for y in s}
            if v*a2//2 in S: out.setdefault((a2,a3,a4),[]).append(ws)
    return out
if __name__=='__main__':
    for v in range(11,41):
        print(v, end=' ')
        for L in (1,2,3):
            lo=L*math.ceil((v-1)/3); res=[]
            for W in range(lo, lo+12):
                s=seasons(v,L,W)
                if s: res.append(f"{W}w "+' '.join('/'.join(map(str,m))+str([x for x in r]).replace(' ','') for m,r in s.items()))
                if len(res)==2: break
            print(f'| L{L}:', '; '.join(res), end=' ')
        print()
