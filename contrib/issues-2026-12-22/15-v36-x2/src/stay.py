"""Fewest same-lane-next-week moves inside an 11-week run, over all week orders (Held-Karp), for each layout in lay9.txt.
Writes lay9s.txt = lay9.txt lines whose fewest is <= argv[1] (3 fewer for each visit off above 3)."""
import sys, numpy as np
from collections import Counter
A=[[((a//3+b//3)%3)*3+(a+b)%3 for b in range(9)] for a in range(9)]
cl=[list(map(int,l.split())) for l in open('classes.txt')]; lim=int(sys.argv[1]); c=Counter(); out=[]
for line in open('lay9.txt'):
    k,e,*r=map(int,line.split()); b=cl[k]; at=np.zeros((11,36),int)
    for t in range(9):
        for g in range(9):
            for p in b[4*g:4*g+4]: at[t][9*(p//9)+A[p%9][t]]=A[r[g]][t]
    for z in range(2):
        for x in range(9):
            for i in range(4): at[9+z][9*i+A[x][b[36+4*z+i]]]=A[x][r[9+z]]
    C=(at[:,None,:]==at[None]).sum(2); D=np.full((2048,11),99)
    for i in range(11): D[1<<i,i]=0
    for m in range(1,2048):
        for j in range(11):
            if not m>>j&1:
                D[m|1<<j,j]=min(D[m|1<<j,j],(D[m]+C[:,j]).min())
    s=D[2047].min(); c[e,s]+=1
    if s<=lim-3*max(0,e-3): out.append(line)
print(sorted(c.items())); open('lay9s.txt','w').writelines(out); print(len(out))
