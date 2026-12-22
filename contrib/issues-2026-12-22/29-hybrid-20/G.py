"""Symmetry group for grp.cpp on stdout. usage: G.py GROUP pcb wcb (gscan.py's numbering of the orbit types)"""
import sys
from gscan import setup,build,GR
G,acts=setup(sys.argv[1]);P,_=build(G,acts,tuple(map(int,sys.argv[2].split(','))));W,_=build(G,acts,tuple(map(int,sys.argv[3].split(','))))
g=[tuple(x) for x in GR[sys.argv[1]]];o=g+[x for x in G if x not in g];print(len(o),len(g))
for x in o: print(*P[x],*W[x])
