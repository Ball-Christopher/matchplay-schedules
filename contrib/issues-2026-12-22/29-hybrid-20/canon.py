"""Count groupings up to renaming bowlers and reordering weeks, with nauty. stdin lines as filt.cpp. usage: canon.py [limit]"""
import sys,pynauty
S={};n=0;lim=int(sys.argv[1]) if len(sys.argv)>1 else 10**9
for l in sys.stdin:
    W=l[:167].split('|');n+=1
    if n>lim:break
    ix={};adj={i:[] for i in range(78)}
    for w,r in enumerate(W):
        for p,g in enumerate(r):
            if (w,g) not in ix: ix[w,g]=28+len(ix);adj[20+w].append(ix[w,g])
            adj[ix[w,g]].append(p)
    g=pynauty.Graph(78,adjacency_dict=adj,vertex_coloring=[set(range(20)),set(range(20,28)),set(range(28,78))])
    c=pynauty.certificate(g)
    if c not in S:S[c]=1;a=pynauty.autgrp(g);print('new',n,'aut',a[1]*10**a[2],flush=True) if len(S)<20 else None
    else:S[c]+=1
print('read',n,'classes',len(S))
