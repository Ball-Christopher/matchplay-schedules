"""Collect distinct groupings from the search output files into pool.txt (soft cost, then 120 numbers)."""
import sys
S={}
can=lambda c:min(tuple(c[i:]+c[:i]) for i in range(4))
for f in sys.argv[1:]:
    for l in open(f):
        k,b=l.split(':'); a=list(map(int,b.split()))
        if len(a)<120: continue
        S[tuple(sorted(tuple(sorted(can(a[12*t+4*g:12*t+4*g+4]) for g in range(3))) for t in range(10)))]=int(k)
P=sorted(S.items(),key=lambda x:x[1])
open('pool.txt','w').write(''.join(f'{k} : '+' '.join(str(x) for t in d for q in t for x in q)+'\n' for d,k in P))
from collections import Counter
print(len(P),'distinct; soft cost',Counter(S.values()))
