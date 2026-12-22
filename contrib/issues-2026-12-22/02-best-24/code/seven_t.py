"""Do the three 7-week packings have an involution without fixed bowlers that keeps all six groups of one week
and swaps the other weeks in pairs?  Also lists the elements of order 3 without fixed bowlers."""
import json,pynauty
from collections import Counter
d=json.load(open('/Users/chris/Documents/projects/League/schedules/hybrid/tools/uniform/check017/packing24/seven.json'))
P=d if isinstance(d,list) else next(v for v in d.values() if isinstance(v,list))
for k,p in enumerate(P):
    W=p.get('weeks') or p.get('packing') or p.get('fours')
    W=[[tuple(sorted(x-1 for x in g)) for g in w] for w in W]
    if len(W)!=7: W=W[:7]
    ad={};n=24+42+7
    for w in range(7):
        for j in range(6): ad[24+6*w+j]=list(W[w][j])+[66+w]
    gens=[tuple(g[:24]) for g in pynauty.autgrp(pynauty.Graph(n,adjacency_dict=ad,vertex_coloring=[set(range(24)),set(range(24,66)),set(range(66,73))]))[0]]
    e=tuple(range(24));S={e};q=[e]
    for a in q:
        for g in gens:
            b=tuple(g[x] for x in a)
            if b not in S: S.add(b);q.append(b)
    C=Counter()
    for a in S:
        if a==e: continue
        o=1;b=a
        while b!=e: b=tuple(a[x] for x in b);o+=1
        if o not in(2,3): continue
        fx=sum(a[x]==x for x in range(24)); inv=[]
        for w in W:
            im={tuple(sorted(a[x] for x in g)) for g in w}
            if im==set(w): inv.append(sum(tuple(sorted(a[x] for x in g))==g for g in w))
        C[o,'fixed bowlers',fx,'fixed weeks, groups kept in each',tuple(inv)]+=1
    print(k,'automorphisms',len(S)); [print('   order',*x,':',n) for x,n in sorted(C.items(),key=str)]
