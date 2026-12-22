"""Longer runs: type 12's fixed-point-free symmetry with every week kept, then every type with no symmetry.  long24.py SEC1 SEC2"""
import sys; sys.argv=[sys.argv[0]]+sys.argv[1:]
s1,s2=map(float,sys.argv[1:3]); sys.argv[1]='0.01'
from six24 import *
import collections,pynauty
from sympy.combinatorics import Permutation,PermutationGroup
C=json.load(open('cases24.json')); T=json.load(open('types24.json'))
H=C[T[12]]['H']; ad=collections.defaultdict(list)
for a,b in H: ad[a-1].append(b-1)
G=PermutationGroup([Permutation(x) for x in pynauty.autgrp(pynauty.Graph(24,adjacency_dict=ad))[0]])
for p in G.elements:
    if p.order()==2 and all(p(x)!=x for x in range(24)):
        print('type 12 free involution, weeks kept',solve(H,s1,sym=({x+1:p(x)+1 for x in range(24)},list(range(6)))),flush=True)
for t in range(12,-1,-1):
    r=solve(C[T[t]]['H'],s2); print('type',t,'no symmetry',r[:4],flush=True)
    if r[4]: json.dump(dict(case=T[t],weeks=r[4]),open(f'six24_{t}.json','w'))
