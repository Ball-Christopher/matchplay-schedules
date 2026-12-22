import json,sys
from pynauty import Graph,autgrp
from res32 import flat,delete
def aut(bl,v):
    n=v+len(bl); adj={v+i:[p-1 for p in b] for i,b in enumerate(bl)}
    g=Graph(n,adjacency_dict=adj,vertex_coloring=[set(range(v)),set(range(v,n))]); a=autgrp(g); return a[0],a[1]*10**a[2],a[3][:v]
if __name__=='__main__':
    W=flat(json.load(open(sys.argv[1]))); bl=[g for w in W for g in w]; v=max(map(max,bl)); g,o,orb=aut(bl,v); print('order',o,'orbits',len(set(orb)))
    for h in g:
        h=h[:v]; s=[0]*v; c=[]
        for p in range(v):
            if not s[p]:
                k=0;q=p
                while not s[q]: s[q]=1;q=h[q];k+=1
                c.append(k)
        print(sorted(c))
    if v==32:
        for pr in [g for g in bl if len(g)==2]:
            b=delete(bl,pr); g,o,orb=aut(b,30); print(pr,o,len(set(orb)),end='; ')
