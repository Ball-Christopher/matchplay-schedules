"""Rank layouts of one season: off, visits out, worst bowler, most visits, fewest same-lane moves over all week orders. usage: pickl.py season.txt layouts..."""
import sys
import numpy as np
L=[list(map(int,x.split())) for x in open(sys.argv[1])];v,G,R=L[0];W=[]
for a in L[1:R+1]:
    i=1;w=[]
    for _ in range(a[0]): w.append(a[i+1:i+1+a[i]]);i+=1+a[i]
    W.append(w)
lo,hi=R//G,-(-R//G);res=[]
for f in sys.argv[2:]:
    o=[list(map(int,x.split())) for x in open(f)][1:];at=np.zeros((R,v),int)
    for w in range(R):
        for l in range(G):
            for x in o[w*G+l][1:]: at[w][W[w][x]]=l
    c=np.array([[(at[:,p]==l).sum() for l in range(G)] for p in range(v)]);e=np.maximum(lo-c,0)+np.maximum(c-hi,0);e=e.sum(1)
    s=np.array([[(at[a]==at[b]).sum() for b in range(R)] for a in range(R)]);np.fill_diagonal(s,99)
    C=np.full((1<<R,R),999)
    for i in range(R): C[1<<i][i]=0
    by=[[] for _ in range(R+1)]
    A=np.arange(1<<R);pc=np.array([bin(x).count('1') for x in range(1<<R)])
    for k in range(2,R+1):
        M=A[pc==k]
        for i in range(R):
            m=M[(M>>i&1)==1];C[m,i]=(C[m^(1<<i)]+s[i]).min(1)
    res.append((int((e>0).sum()),int(e.sum()),int(C[-1].min()),int(c.max()),int(e.max()),f))
for r in sorted(res)[:12]: print(*r)
