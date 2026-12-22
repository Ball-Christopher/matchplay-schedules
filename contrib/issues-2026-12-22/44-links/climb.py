# quick hill climb: 3-in 3-out oriented graph on 10 pairs with the largest 3 - sigma2
import numpy as np,random,time,sys
seen=set();M,K=10,3;best=0;t=time.time();random.seed(1)
def lam(A):return K-np.linalg.svd(A-K/M,compute_uv=False)[0]
while time.time()-t<70:
    while 1:
        A=np.zeros((M,M));ok=1
        for i in range(M):
            c=[j for j in range(M) if j!=i and not A[j,i] and A[:,j].sum()<K]
            if len(c)<K:ok=0;break
            A[i,random.sample(c,K)]=1
        if ok:break
    cur=lam(A);T=.1
    for it in range(4000):
        T*=.9985;i,k=random.sample(range(M),2);j=random.choice(np.flatnonzero(A[i]));l=random.choice(np.flatnonzero(A[k]))
        if A[i,l] or A[k,j] or i==l or k==j or A[l,i] or A[j,k]:continue
        A[i,j]=A[k,l]=0;A[i,l]=A[k,j]=1;v=lam(A)
        if v>=cur or random.random()<np.exp((v-cur)/T):cur=v
        else:A[i,j]=A[k,l]=1;A[i,l]=A[k,j]=0
        if cur>1-1e-4:
            t2=tuple(int(sum(1<<x for x in range(M) if r[x])) for r in A)
            if t2 not in seen:seen.add(t2);print(*t2,flush=True)
            if cur>1.0009:print("HIGHER",cur,file=sys.stderr)
