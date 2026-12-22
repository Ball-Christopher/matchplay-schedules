#!/usr/bin/env python3
"""All 11-week clash-free runs of 36 in fours with the symmetry x->x+1 (mod 11) and
(x,layer)->(x,layer+1). Bowlers: 3*x+layer for x in Z_11, and 33,34,35 (fixed by x->x+1).
One base week: triple T and its images, each with a fixed bowler; quads Q1,Q2 and images.
Prints one line per solution: leave type, then the 36 bowlers of the base week in fours."""
import itertools, sys
from collections import defaultdict
P=11
def orbs(pts):            # orbits of differences met by a block; None if one repeats
    s=set()
    for (x,i),(y,j) in itertools.combinations(pts,2):
        if i==j: o=('p',min((x-y)%P,(y-x)%P))
        elif (j-i)%3==1: o=('m',(y-x)%P)
        else: o=('m',(x-y)%P)
        if o in s: return None
        s.add(o)
    return frozenset(s)
ALL={('p',d) for d in range(1,6)}|{('m',d) for d in range(P)}
def blocks(xs):
    for l in itertools.product(range(3),repeat=3): yield tuple(zip(xs,(0,)+l))
Q=defaultdict(list)       # x-set -> quads (up to layer shift)
for xs in itertools.combinations(range(P),4):
    for b in blocks(xs):
        o=orbs(b)
        if o: Q[xs].append((b,o))
seen=set();out=[]
for tx in itertools.combinations(range(P),3):
    if tx[0]!=0: continue                 # translate so that T uses x=0
    for perm in ((0,1,2),(0,2,1)):
        T=tuple(zip(tx,perm));ot=orbs(T)
        if not ot: continue
        rest=[x for x in range(P) if x not in tx]
        for c in itertools.combinations(rest[1:],3):
            q1=(rest[0],)+c;q2=tuple(x for x in rest if x not in q1)
            for b1,o1 in Q[q1]:
                if o1&ot: continue
                for b2,o2 in Q[q2]:
                    if o2&ot or o2&o1: continue
                    (lv,)=ALL-ot-o1-o2
                    kind='3x12' if lv==('m',0) else '3+33' if lv[0]=='m' else '3+11x3'
                    wk=[]
                    for s in range(3):
                        wk+=[3*x+(i+s)%3 for x,i in T]+[33+s]
                        for b in (b1,b2): wk+=[3*x+(i+s)%3 for x,i in b]
                    out.append((kind,lv,wk))
for k,lv,wk in out: print(k,*wk)
from collections import Counter
print(Counter(k for k,_,_ in out),file=sys.stderr)
