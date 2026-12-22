"""lane[36] lines (regular base weeks) -> 'hi lo | lanes' lines of met classes"""
import sys
def A(x,y):return (x%3+y%3)%3+3*((x//3+y//3)%3)
N=[next(y for y in range(9) if A(x,y)==0) for x in range(9)]
pu={};k=0
for x in range(1,9):
    if x<N[x]:pu[x]=pu[N[x]]=k;k+=1
mi={};k=0
for i in range(4):
    for j in range(i+1,4): mi[i,j]=k;k+=1
for l in sys.stdin:
    L=list(map(int,l.split()))[:36];C=0
    for p in range(36):
        for q in range(p+1,36):
            if L[p]==L[q]:
                d=A(q%9,N[p%9]);i,j=p//9,q//9
                C|=1<<(4*i+pu[d] if i==j else 16+9*mi[i,j]+d)
    print(C>>64,C&(2**64-1),*L)
