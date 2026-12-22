import sys,pynauty,collections
def rd(f):
    L=open(f).read().split('\n');V,n,R=map(int,L[0].split());W=[]
    for l in L[1:R+1]:
        x=list(map(int,l.split()))[1:];i=0;w=[]
        while i<len(x):w.append(x[i+1:i+1+x[i]]);i+=1+x[i]
        W.append(w)
    return V,W
C=collections.defaultdict(list)
for f in sys.argv[1:]:
    V,W=rd(f);adj=collections.defaultdict(list);k=V;gn=[]
    for w in W:
        for g in w:adj[k]=[p-1 for p in g];gn.append(k);k+=1
    q=V
    wk=[]
    for w in W:
        adj[k]=list(range(q,q+len(w)));q+=len(w);wk.append(k);k+=1
    G=pynauty.Graph(k,adjacency_dict=adj,vertex_coloring=[set(range(V)),set(gn),set(wk)])
    C[pynauty.certificate(G)].append((f,pynauty.autgrp(G)[1]))
for c in C.values():print(c[0][1],' '.join(f for f,_ in c))
print(len(C),'classes')
