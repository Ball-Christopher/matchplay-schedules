"""Automorphisms of the 50 groups alone, weeks forgotten."""
import sys,pynauty
S={}
for l in sys.stdin:
    B=set()
    for r in l[:167].split('|'):
        for g in set(r): B.add(frozenset(p for p in range(20) if r[p]==g))
    B=sorted(map(sorted,B));G=pynauty.Graph(70,adjacency_dict={20+i:b for i,b in enumerate(B)},vertex_coloring=[set(range(20)),set(range(20,70))]);c=pynauty.certificate(G)
    if c not in S:
        S[c]=0;a=pynauty.autgrp(G);print('design',len(S),'aut',a[1]*10**a[2],'point orbits',len(set(a[3][:20])));
        for g in a[0]: print('  gen fixed points',sum(g[p]==p for p in range(20)))
        print([x for x in B if len(x)==2])
    S[c]+=1
print(len(S),'designs',list(S.values()))
