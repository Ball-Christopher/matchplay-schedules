"""Input for release.cpp: n deleted quota full-foursomes-needed triangles-needed releases use-symmetry. Needs pynauty."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
import json,sys
from itertools import combinations
import pynauty
n,dele,quota,need,tri,R,sym=int(sys.argv[1]),tuple(map(int,sys.argv[2].split(','))),*map(int,sys.argv[3:8])
B=[tuple(sorted(w[i:i+4])) for w in json.load(open(ROOT / f'4way/v{n}.json'))['weeks'] for i in range(0,n,4)]
D=set(dele); V=[x for x in range(1,n+1) if x not in D]; ix={x:i for i,x in enumerate(V)}
I=[b for b in B if not D&set(b)]
P=[tuple(x for x in b if x not in D) for b in B if D&set(b)]
avail=[e for p in P for e in combinations(p,2)]
perms=[]
if sym:
    g=pynauty.Graph(n+len(B),adjacency_dict={n+i:[x-1 for x in b] for i,b in enumerate(B)},vertex_coloring=[set(range(n))-{d-1 for d in D},{d-1 for d in D},set(range(n,n+len(B)))])
    for p in pynauty.autgrp(g)[0]:
        q=[I.index(tuple(sorted(p[x-1]+1 for x in b))) for b in I]; assert sorted(q)==list(range(len(I))); perms.append(q)
print(len(V),len(I),quota,need,tri,R,len(avail),len(perms))
for b in I: print(*(ix[x] for x in b))
for e in avail: print(*(ix[x] for x in e))
for q in perms: print(*q)
