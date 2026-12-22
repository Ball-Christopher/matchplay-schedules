"""Symmetries (weeks to weeks, scored couples to scored couples) of every asymmetric draw in the library, with the layout of each
Z2 x Z2 inside. usage: uv run -q --with pynauty python autos2.py [files]"""
import json,sys,glob,itertools
from collections import Counter
from pynauty import Graph,autgrp
def read(p):
    d=json.load(open(p));n=d['players']
    if isinstance(d['weeks'][0][0],int):k=d['group'];return n,[[[frozenset(e)for e in itertools.combinations([x-1 for x in w[i:i+k]],2)]for i in range(0,n,k)]for w in d['weeks']]
    return n,[[[frozenset(x-1 for x in e)for e in g['scored']]for g in w]for w in d['weeks']]
def group(n,W):
    E=[(e,i)for i,w in enumerate(W)for g in w for e in g];V=n+len(E)+len(W);a={n+i:list(e)+[n+len(E)+w]for i,(e,w)in enumerate(E)}
    r=autgrp(Graph(V,adjacency_dict=a,vertex_coloring=[set(range(n)),set(range(n,n+len(E))),set(range(n+len(E),V))]));return r,n+len(E),V
def elements(gens,V,cap=20000):
    I=tuple(range(V));S={I};q=[I]
    while q:
        x=q.pop()
        for g in gens:
            y=tuple(g[i]for i in x)
            if y not in S:S.add(y);q.append(y)
        if len(S)>cap:return None
    return S
if __name__=='__main__':
    for p in sys.argv[1:]or sorted(glob.glob('../../../hybrid/asymmetric/draws/*.json')+glob.glob('../../../4way/v??.json')):
        n,W=read(p);r,b,V=group(n,W);o=round(r[1]*10**r[2])
        if o%2:continue
        S=elements([tuple(g)for g in r[0]],V)
        if S is None:print(p.split('/')[-1],'order',o,'too many');continue
        I=tuple(range(V));inv=[s for s in S if s!=I and all(s[s[i]]==i for i in range(V))];fx=lambda s:(sum(s[i]==i for i in range(n)),sum(s[i]==i for i in range(b,V)))
        c=Counter(map(fx,inv));lay=Counter()
        for x,y in itertools.combinations(inv,2):
            z=tuple(x[i]for i in y)
            if z==tuple(y[i]for i in x):
                f0=sum(x[i]==i==y[i]for i in range(n));F0=sum(x[i]==i==y[i]for i in range(b,V));lay[f0,F0,tuple(sorted(map(fx,(x,y,z))))]+=1
        print(p.split('/')[-1],'order',o,'swaps',dict(c),'Z2xZ2',{k:v//3 for k,v in lay.items()},flush=True)
