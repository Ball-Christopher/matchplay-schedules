"""hweek lines -> 'hi lo 3 0 h0 h1 h2 cells' lines"""
import sys
from itertools import combinations
def A(x,y):return (x%3+y%3)%3+3*((x//3+y//3)%3)
N=[next(y for y in range(9) if A(x,y)==0) for x in range(9)]
pu={};k=0
for x in range(1,9):
    if x<N[x]:pu[x]=pu[N[x]]=k;k+=1
mi={p:i for i,p in enumerate(combinations(range(4),2))}
for l in sys.stdin:
    v=list(map(int,l.split()))
    if len(v)!=49:continue
    C=0
    for k in range(9):
        for p,q in combinations(sorted(v[5+5*k:9+5*k]),2):
            i,j=p//9,q//9;d=A(q%9,N[p%9]);C|=1<<(4*i+pu[d] if i==j else 16+9*mi[i,j]+d)
    print(C>>64,C&(2**64-1),3,0,*v[1:])
