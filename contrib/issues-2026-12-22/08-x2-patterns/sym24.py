"""Six weeks missing exactly H, with an order-2 or order-3 symmetry of H demanded.  sym24.py SECONDS"""
import sys,json,collections,itertools,pynauty,time
from sympy.combinatorics import Permutation,PermutationGroup
from six24 import *
secs=float(sys.argv[1]); C=json.load(open('cases24.json')); T=json.load(open('types24.json'))
def elements(H):
    ad=collections.defaultdict(list)
    for a,b in H: ad[a-1].append(b-1)
    g=pynauty.autgrp(pynauty.Graph(24,adjacency_dict=ad))[0]
    return [] if not g else [p for p in PermutationGroup([Permutation(x) for x in g]).elements if p.order() in (2,3)]
W=load(R+'4way/v24_oil.json',4)[:6]; H=sorted(K-set().union(*map(pr,W)))
for f in (4,3,2): print('control: first',f,'weeks of v24_oil block 1 given ->',solve(H,60,fix=W[:f])[:4],flush=True)
for t,i in enumerate(T):
    H=C[i]['H']; done=set()
    for p in elements(H):
        d={x+1:p(x)+1 for x in range(24)}; o=p.order()
        fixed=sum(d[x]==x for x in d)
        wp=[tuple(range(6))]
        if o==2: wp+=[(1,0,2,3,4,5),(1,0,3,2,4,5),(1,0,3,2,5,4)]
        else: wp+=[(1,2,0,3,4,5),(1,2,0,4,5,3)]
        for w in wp:
            q,r,conf,sec,sol=solve(H,secs,sym=(d,w)); print('type',t,'order',o,'fixed bowlers',fixed,'week cycles',w,r,'conflicts',conf,sec,'s',flush=True)
            if sol: json.dump(dict(case=i,weeks=sol),open(f'six24_{t}.json','w')); break
