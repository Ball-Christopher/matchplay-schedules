"""relane.py PROBLEM OUT : relabel round 2's lane pairs (same relabelling every week) so season lanes are nearest to exact, then
few same-lane moves at the join and lane excess on the shared pattern.  Exact: an assignment problem."""
import sys,numpy as np
from scipy.optimize import linear_sum_assignment
L_=open(sys.argv[1]).read().strip().split('\n'); h=list(map(int,L_[0].split())); v,L,n=h[:3]; bl=h[3:]; W=[list(map(int,x.split())) for x in L_[1:2*n+1]]
at=[{p:i//3 for i,p in enumerate(w)} for w in W]; lo,hi=2*n//L,-(-2*n//L); C=np.zeros((L,L))
bad=lambda c,a,b:max(0,c-b)+max(0,a-c); tb=[t for t in range(2*n) if bl[t]==bl[n]]; bo,bh=len(tb)//L,-(-len(tb)//L)
for p in range(1,v+1):
    A=[0]*L;B=[0]*L;a=[0]*L;b=[0]*L
    for t in range(n): A[at[t][p]]+=1
    for t in range(n,2*n): B[at[t][p]]+=1
    for t in tb: (a if t<n else b)[at[t][p]]+=1
    for x in range(L):
        for y in range(L): C[x,y]+=1000*bad(B[x]+A[y],lo,hi)+3*bad(b[x]+a[y],bo,bh)+6*(at[n][p]==x and at[n-1][p]==y)
r,c=linear_sum_assignment(C); inv=[0]*L
for x,y in zip(r,c): inv[y]=x
for t in range(n,2*n): W[t]=[p for y in range(L) for p in W[t][3*inv[y]:3*inv[y]+3]]
print('cost',C[r,c].sum(),'(was',np.trace(C),')')
open(sys.argv[2],'w').write('\n'.join([L_[0]]+[' '.join(map(str,w)) for w in W]+[L_[-1]])+'\n')
