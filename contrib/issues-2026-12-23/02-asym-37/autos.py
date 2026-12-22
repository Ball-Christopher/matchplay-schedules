"""Symmetries of the published 40- and 38-bowler draws (scored groups, weeks kept): group order and every element of order two."""
import json,itertools,sys
from pynauty import Graph,autgrp,canon_label
R='../../../'
def load(p):
    d=json.load(open(R+p));out=[]
    for w in d['weeks']:
        if isinstance(w[0],int):n=d['group'];out.append([tuple(sorted(x-1 for x in w[i:i+n]))for i in range(0,len(w),n)])
        else:
            g=[]
            for b in w:
                adj={x:set()for x in b['group']}
                for x,y in b['scored']:adj[x].add(y);adj[y].add(x)
                left=set(b['group'])
                while left:
                    q=[left.pop()];c=set(q)
                    while q:
                        for y in adj[q.pop()]:
                            if y not in c:c.add(y);q.append(y)
                    left-=c;k=sum(len(adj[x])for x in c)//2;assert k==len(c)*(len(c)-1)//2;g.append(tuple(sorted(x-1 for x in c)))
            out.append(g)
    return d['players'],out
def group(n,W):
    B=[g for w in W for g in w];V=n+len(B)+len(W);a={i:[]for i in range(V)};k=n
    for i,w in enumerate(W):
        for g in w:
            a[k]=list(g)+[n+len(B)+i];k+=1
    G=Graph(V,adjacency_dict=a,vertex_coloring=[set(range(n)),set(range(n,n+len(B))),set(range(n+len(B),V))]);r=autgrp(G)
    return r,len(B)
def elements(gens,V,cap=200000):
    I=tuple(range(V));S={I};q=[I]
    while q:
        x=q.pop()
        for g in gens:
            y=tuple(g[i]for i in x)
            if y not in S:
                S.add(y);q.append(y)
                if len(S)>cap:return S
    return S
if __name__=='__main__':
    import glob
    for p in sys.argv[1:]:
        n,W=load(p);r,nb=group(n,W);print(p,n,'bowlers, order',r[1]*10**r[2],flush=True)
        if r[1]>1:
            S=elements([tuple(g)for g in r[0]],n+nb+len(W));from collections import Counter
            c=Counter()
            for s in S:
                if s!=tuple(range(len(s)))and all(s[s[i]]==i for i in range(len(s))):c[sum(s[i]==i for i in range(n)),sum(s[i]==i for i in range(n+nb,len(s)))]+=1
            print('  order two (fixed bowlers, fixed weeks):',dict(c))
