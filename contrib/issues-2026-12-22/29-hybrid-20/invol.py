"""For each class in ten.txt with an involution: how many bowlers and weeks it fixes."""
import pynauty
for n,l in enumerate(open('ten.txt'),1):
    W=l[:167].split('|');ix={};adj={i:[] for i in range(78)}
    for w,r in enumerate(W):
        for p,g in enumerate(r):
            if (w,g) not in ix: ix[w,g]=28+len(ix);adj[20+w].append(ix[w,g])
            adj[ix[w,g]].append(p)
    a=pynauty.autgrp(pynauty.Graph(78,adjacency_dict=adj,vertex_coloring=[set(range(20)),set(range(20,28)),set(range(28,78))]))
    G={tuple(range(78))};f=list(G)
    while f:
        g=f.pop()
        for h in a[0]:
            x=tuple(h[y] for y in g)
            if x not in G:G.add(x);f.append(x)
    print(n,'max groups',max(len(set(r)) for r in W),'order',len(G),'involutions (fixed bowlers, fixed weeks)',sorted((sum(g[i]==i for i in range(20)),sum(g[i]==i for i in range(20,28))) for g in G if any(g[i]!=i for i in range(20)) and all(g[g[i]]==i for i in range(78))))
