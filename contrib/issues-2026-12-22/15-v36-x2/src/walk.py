"""Rename lane pairs for the whole season to walk least (all else unchanged): pairwise swaps from many starts. walk.py IN OUT"""
import sys,random
W=[list(map(int,l.split())) for l in open(sys.argv[1])]; at=[{p:i//4 for i,p in enumerate(w)} for w in W]
M=[[0]*9 for _ in range(9)]
for a,b in zip(at,at[1:]):
    for p in a: M[a[p]][b[p]]+=1
c=lambda q:sum(M[i][j]*abs(q[i]-q[j]) for i in range(9) for j in range(9)); random.seed(1); best=None
for _ in range(400):
    q=random.sample(range(9),9); v=c(q); go=True
    while go:
        go=False
        for i in range(9):
            for j in range(i):
                q[i],q[j]=q[j],q[i]; u=c(q)
                if u<v: v=u; go=True
                else: q[i],q[j]=q[j],q[i]
    if best is None or v<best[0]: best=(v,q[:])
print('walk',c(range(9)),'->',best[0])
with open(sys.argv[2],'w') as f:
    for w in W:
        r=[None]*9
        for l in range(9): r[best[1][l]]=w[4*l:4*l+4]
        print(*[p for g in r for p in g],file=f)
