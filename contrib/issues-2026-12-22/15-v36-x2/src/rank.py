"""Rank round lines by visits off and the fewest same-lane moves inside their runs."""
import sys,numpy as np
from collections import Counter
from expand import expand,check
memo={}
def hk(C):
    k=C.tobytes()
    if k in memo: return memo[k]
    D=np.full((2048,11),99)
    for i in range(11): D[1<<i,i]=0
    for m in range(1,2048):
        for j in range(11):
            if not m>>j&1: D[m|1<<j,j]=min(D[m|1<<j,j],(D[m]+C[:,j]).min())
    memo[k]=D[2047].min(); return memo[k]
out=[]
for l in set(open(sys.argv[1])):
    o,W=expand(l); at=np.array([[next(i for i,g in enumerate(w) if p in g) for p in range(1,37)] for w in W]); s=0
    for r in range(3): a=at[11*r:11*r+11]; s+=hk((a[:,None,:]==a[None]).sum(2))
    out.append((o,s,check(W,[11,11,11,2],3)['rep'],l))
out=[x for x in out if x[2]==0]; print(sorted(Counter(x[:2] for x in out).items()))
f=eval('lambda o,s:'+sys.argv[2]); open(sys.argv[3],'w').writelines(x[3] for x in out if f(x[0],x[1]))
