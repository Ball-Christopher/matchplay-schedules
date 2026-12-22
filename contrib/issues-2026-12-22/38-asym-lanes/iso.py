"""Are sets of foursomes the same up to renaming bowlers? (nauty certificates, weeks ignored.) usage: iso.py v < hex mask lines"""
import sys, pynauty
v=int(sys.argv[1]); seen={}
for n,l in enumerate(sys.stdin,1):
    b=[int(x,16) for x in l.split()]
    if not b: continue
    g=pynauty.Graph(v+len(b),adjacency_dict={v+i:[p for p in range(v) if x>>p&1] for i,x in enumerate(b)},vertex_coloring=[set(range(v)),set(range(v,v+len(b)))])
    c=pynauty.certificate(g); a=pynauty.autgrp(g); k=seen.setdefault(c,len(seen)+1)
    print(f'set {n}: type {k}, symmetries {a[1]*10**a[2]:.0f}, bowler orbits {len(set(a[3][:v]))}')
