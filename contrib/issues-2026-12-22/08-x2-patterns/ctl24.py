"""Control for sym24: drop one week from a 7-week packing (round 1's last 4 weeks + A); its own order-2 symmetries must be found."""
import json,itertools
from sympy.combinatorics import Permutation,PermutationGroup
import pynauty,collections
from six24 import *
C=json.load(open('cases24.json')); W7=load(R+'4way/v24.json',4)[-4:]+C[0]['A']
for drop in range(7):
    D=[w for i,w in enumerate(W7) if i!=drop]; bl=[g for w in D for g in w]
    # incidence graph: bowlers 0-23, groups 24-59, weeks 60-65
    ad={24+i:[x-1 for x in g]+[60+i//6] for i,g in enumerate(bl)}
    g=pynauty.Graph(66,adjacency_dict=ad,vertex_coloring=[set(range(24)),set(range(24,60)),set(range(60,66))])
    gens,m,e=pynauty.autgrp(g)[:3]; G=PermutationGroup([Permutation(x) for x in gens]) if gens else None
    inv=[p for p in itertools.islice(G.elements,5000) if p.order()==2] if G and G.order()<5000 else []
    print('drop',drop,'aut',m*10**e,'involutions',len(inv),flush=True)
    H=sorted(K-set().union(*map(pr,D)))
    kinds={}
    for p in inv: kinds.setdefault((sum(p(x)==x for x in range(24)),sum(p(60+w)==w+60 for w in range(6))),p)
    for kd,p in kinds.items():
        print('  fixed bowlers, weeks',kd,solve(H,60,sym=({x+1:p(x)+1 for x in range(24)},[p(60+w)-60 for w in range(6)]))[:4],flush=True)
