"""Every measure the library scores for a two-round file, straight from its weeks.  score.py FILE.json [FILE.json ...]"""
import json,sys
from itertools import combinations
from collections import Counter
from blocks import cuts,pr
def score(W,k,vs=None):
    v=max(x for g in W[0] for x in g); L=v//k; T=len(W); n=T//2; X=range(1,v+1); m={}
    assert all(sorted(x for g in w for x in g)==list(X) and len(w)==L for w in W)
    at=[{x:l for l,g in enumerate(w) for x in g} for w in W]; ps=[{x:q for g in w for q,x in enumerate(g)} for w in W]
    c=Counter(); sp=[]; K=list(combinations(X,2)); one=None
    for t,w in enumerate(W):
        c.update(pr(w)); z=[c[e] for e in K]; sp.append(max(z)-min(z))
        if t==n-1: one=set(z)
    m['meets']=(sorted(one),sorted({c[e] for e in K}))
    B=cuts(W); m['patterns']=len(B); m['blocks']=B
    f=lambda A,N,a,b:sum(max(0,y-(-(-(b-a)//N)))+max(0,(b-a)//N-y) for x in X for y in [Counter(A[t][x] for t in range(a,b))[i] for i in range(N)]) if 0 else sum(sum(max(0,C[i]-(-(-(b-a)//N)))+max(0,(b-a)//N-C[i]) for i in range(N)) for x in X for C in [Counter(A[t][x] for t in range(a,b))])
    m['lanes off, season']=f(at,L,0,T); m['positions off, season']=f(ps,k,0,T)
    m['lanes off, round 1 / round 2']=(f(at,L,0,n),f(at,L,n,T))
    G=[{frozenset(g) for g in w} for w in W]; A=set().union(*G[:n]); m['groups repeated between rounds']=sum(len(g&A) for g in G[n:]); m['groups repeated, all']=T*L-len(set().union(*G))
    m['same lane pair next week']=sum(at[t][x]==at[t-1][x] for t in range(1,T) for x in X)
    m['consecutive-week meetings']=sum(len(pr(W[t])&pr(W[t-1])) for t in range(1,T))
    m['worst prefix spread']=max(sp[:-1]); m['weeks at worst spread']=sp.count(max(sp))
    def gap(A,N):
        C={x:[0]*N for x in X}; r=0; tot=0
        for t in range(T):
            for x in X: C[x][A[t][x]]+=1
            q=[max(C[x])-min(C[x]) for x in X]; r=max(r,max(q)); tot+=sum(max(0,d-1) for d in q)
        return r,tot
    m['running lane gap, worst']=gap(at,L)[0]; m['running position gap, worst']=gap(ps,k)[0]; m['bowler-weeks with position gap over 1']=gap(ps,k)[1]
    a=e=0
    for b in B: e+=f(at,L,a,a+b); a+=b
    m['lane excess per pattern']=e; m['average walk']=round(sum(abs(at[t][x]-at[t-1][x]) for t in range(1,T) for x in X)/(v*(T-1)),2)
    return m
def read(p):
    d=json.load(open(p)); k=d['group']; return [[w[i:i+k] for i in range(0,len(w),k)] for w in d['weeks']],k
if __name__=='__main__':
    R=[score(*read(p)) for p in sys.argv[1:]]
    for q in R[0]: print(f'{q:40}',' | '.join(str(r[q]) for r in R))
