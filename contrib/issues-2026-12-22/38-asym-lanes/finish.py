"""'SOLVED' text line -> library JSON: scoring couples by backtracking, bowling positions by swaps, bowlers numbered from 1.
usage: finish.py line.txt out.json "method" """
import json,sys,random
from collections import defaultdict
from itertools import combinations, permutations
from look import load
_,W=load(sys.argv[1])[0]; v=sum(len(g) for _,g in W[0]); R=len(W); G=len(W[0])
W=[[(l,sorted(p+1 for p in g)) for l,g in sorted(k)] for k in W]
occ=defaultdict(list); lost=set()
for w,k in enumerate(W):
    for l,g in k:
        if len(g)==3: lost|={(w,p) for p in g}
        for e in combinations(g,2): occ[e].append(w)
assert len(occ)==v*(v-1)//2
E=[e for e in occ if len(occ[e])>1]; keep={e:occ[e][0] for e in occ}
def rec(k):
    if k==len(E): return True
    a,b=E[k]
    for t in occ[E[k]]:
        m=[(w,p) for w in occ[E[k]] if w!=t for p in (a,b)]
        if lost&set(m): continue
        lost.update(m); keep[E[k]]=t
        if rec(k+1): return True
        lost.difference_update(m)
    return False
assert rec(0)
nl=[sum((w,p) in lost for w in range(R)) for p in range(1,v+1)]; assert len(set(nl))==1; L2=nl[0]
# name the lane pairs so bowlers walk least between weeks
at=[{p:l for l,g in k for p in g} for k in W]; mv=[[0]*G for _ in range(G)]
for a,b in zip(at,at[1:]):
    for p in a: mv[a[p]][b[p]]+=1
nm=min(permutations(range(G)),key=lambda q:sum(mv[i][j]*abs(q[i]-q[j]) for i in range(G) for j in range(G)))
W=[sorted((nm[l],g) for l,g in k) for k in W]
# positions: even within each group size
random.seed(1); best=None
size={}
O=[[list(g) for _,g in k] for k in W]
def cost(c): return sum(x*x for x in c.values())
c=defaultdict(int)
for k in O:
    for g in k:
        random.shuffle(g)
        for i,p in enumerate(g): c[p,len(g),i]+=1
def spread():
    s=0
    for p in range(1,v+1):
        for n in (3,4):
            x=[c[p,n,i] for i in range(n)]; s=max(s,max(x)-min(x))
    return s
import math
T=1.0
for it in range(600000):
    g=random.choice(random.choice(O)); n=len(g); i,j=random.sample(range(n),2); a,b=g[i],g[j]
    d=2*(c[a,n,j]-c[a,n,i]+1+c[b,n,i]-c[b,n,j]+1)
    T=max(0.05,2*(1-it/500000))
    if d<=0 or random.random()<math.exp(-d/T):
        c[a,n,i]-=1;c[a,n,j]+=1;c[b,n,j]-=1;c[b,n,i]+=1;g[i],g[j]=b,a
    if it%2000==0 and it>400000 and spread()<=(0 if R%4==0 and v==24 else 1): break
cnt=defaultdict(lambda:[0]*G)
for k in W:
    for l,g in k:
        for p in g: cnt[p][l]+=1
off=sum(any(not R//G<=x<=-(-R//G) for x in cnt[p]) for p in cnt)
json.dump({'players':v,'weeks_count':R,'lane_pairs':G,'mix_1_2_3':[0,L2,R-L2],'lane_bowlers_off':off,'method':sys.argv[3],
 'weeks':[[{'lane':l+1,'group':O[w][i],'scored':[list(e) for e in combinations(g,2) if keep[e]==w]} for i,(l,g) in enumerate(k)] for w,k in enumerate(W)]},open(sys.argv[2],'w'),indent=1)
