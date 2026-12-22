"""Fewest oil patterns (runs of weeks in which no couple meets twice) any gap-2, spread-2 order can have: exact search over
(weeks used, weeks in the current run). Then the best order at that number: fewest same-lane repeats + weight x consecutive couples."""
import sys,json
from itertools import combinations
from fromsol import sols
from measure import measure
F=(1<<100)-1;full=(1<<190)-1;P=range(1,21);ix={c:i for i,c in enumerate(combinations(P,2))}
any_=lambda x:(x|x>>20|x>>40|x>>60|x>>80)&0xfffff
def fewest(W,ws=None,wc=0,maxpat=9):
    B=len(W);at=[[None]*21 for _ in W];E=[]
    for t,w in enumerate(W):
        for i,p in enumerate(w):at[t][p]=i//4
        E.append({c for l in range(5) for c in combinations(sorted(w[4*l:4*l+4]),2)})
    st=[[(ws or 0)*sum(at[a][p]==at[b][p] for p in P)+wc*len(E[a]&E[b]) for b in range(B)] for a in range(B)]
    m=[sum(1<<ix[c] for c in e) for e in E];v=[sum(1<<(20*(i//4)+p-1) for i,p in enumerate(w)) for w in W]
    legal={}
    def ok(S):
        if S not in legal:
            a=b=c=x=y=z=u=0
            for t in range(B):
                if S>>t&1:
                    q,r=m[t],v[t];c|=b&q;b|=a&q;a|=q;u|=z&r;z|=y&r;y|=x&r;x|=r
            legal[S]=not(c and a!=full) and (S==(1<<B)-1 or not(any_(z)&any_(F&~x) or any_(u)&any_(F&~y)))
        return legal[S]
    # state (S, C, last) -> (patterns, cost); last only matters when costs are asked for
    cur={(1<<t,1<<t,t if ws is not None else 0):((1,0),None) for t in range(B) if ok(1<<t)};hist=[cur]
    for k in range(1,B):
        n={}
        for K,((pt,c),_) in cur.items():
            S,C,a=K;used=0
            for t in range(B):
                if C>>t&1:used|=m[t]
            for t in range(B):
                if S>>t&1 or not ok(S|1<<t):continue
                same=not(used&m[t]);d=(pt+(not same),c+(st[a][t] if ws is not None else 0))
                if d[0]>maxpat:continue
                K2=(S|1<<t,(C|1<<t) if same else 1<<t,t if ws is not None else 0)
                if K2 not in n or d<n[K2][0]:n[K2]=(d,K)
        cur=n;hist.append(n)
        if not n:return None
    K=min(cur,key=lambda z:cur[z][0]);res=cur[K][0]
    if ws is None:return res[0]
    o=[]
    for h in reversed(hist):o.append(K[2]);K=h[K][1]
    return res,o[::-1]
if __name__=='__main__':
    from collections import Counter
    A=list(sols(sys.argv[1:]));c=Counter()
    for d,o,W in A:c[d,fewest(W)]+=1
    print('(design, fewest patterns): assignments',dict(c),flush=True)
