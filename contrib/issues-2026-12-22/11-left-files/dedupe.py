"""Keep one season per set of groups up to renaming (nauty certificate of the bowler-group graph). usage: dedupe.py glob -> names of representatives, with group orders"""
import sys,glob,pynauty,hashlib
seen={}
for f in sorted(glob.glob(sys.argv[1])):
    L=[list(map(int,l.split())) for l in open(f)][1:];B=[]
    for l in L:
        i=1
        for _ in range(l[0]): B.append(l[i+1:i+1+l[i]]);i+=1+l[i]
    g=pynauty.Graph(36+len(B),adjacency_dict={36+j:b for j,b in enumerate(B)},vertex_coloring=[set(range(36)),set(range(36,36+len(B)))])
    c=hashlib.md5(pynauty.certificate(g)).hexdigest()
    seen.setdefault(c,[]).append(f)
    if len(seen[c])==1: a=pynauty.autgrp(g);print(f,round(a[1]*10**a[2]))
print(sum(map(len,seen.values())),'files',len(seen),'different',file=sys.stderr)
