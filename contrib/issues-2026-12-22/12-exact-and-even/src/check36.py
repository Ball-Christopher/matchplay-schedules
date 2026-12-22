"""Independent count for lines 'faults + 35 x 36 bowlers in lane order': couples, clashes, season lanes, visits off, repeats."""
import sys
from collections import Counter
from itertools import combinations
best=Counter()
for l in sys.stdin:
    v=list(map(int,l.split())); f=v[0]; W=[v[1+36*i:37+36*i] for i in range(35)]
    assert len(v)==1261 and all(sorted(w)==list(range(1,37)) for w in W)
    B=[11,11,11,2]; pr=Counter(); clash=0; off=0; i=0; grp=Counter()
    for b in B:
        pc=Counter(); lv={p:[0]*9 for p in range(1,37)}
        for w in W[i:i+b]:
            for g in range(9):
                q=w[4*g:4*g+4]; pc.update(combinations(sorted(q),2)); grp[tuple(sorted(q))]+=1
                for p in q: lv[p][g]+=1
        clash+=sum(x-1 for x in pc.values()); pr.update(pc); off+=sum(max(0,x-(-(-b//9)))+max(0,b//9-x) for q in lv.values() for x in q); i+=b
    sea={p:[0]*9 for p in range(1,37)}
    for w in W:
        for k,p in enumerate(w): sea[p][k//4]+=1
    bad=sum(max(x)-min(x)>1 for x in sea.values())
    best[len(pr)==630 and set(pr.values())=={3},clash,bad,off,9*f,sum(x-1 for x in grp.values())]+=1
for k,n in sorted(best.items(),key=lambda x:x[0][3]): print(n,'couples ok',k[0],'clashes',k[1],'bowlers off season',k[2],'visits off',k[3],'claimed',k[4],'repeated foursomes',k[5])
