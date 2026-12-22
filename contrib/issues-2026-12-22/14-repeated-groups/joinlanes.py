"""18: the two weeks that can share round 1's last pattern are fixed, so try all 720 x 720 lanings: least visits off in that 7-week pattern."""
import json
from itertools import permutations
from collections import Counter
W=json.load(open('../05-pattern-lanes-trios/v18.json'))['weeks'];T=W[12:]
F=[list(map(int,l.split())) for l in open('tmp/f18_0').read().strip().split('\n')[18:20]];F=[[w[i:i+3] for i in range(0,18,3)] for w in F]
c={p:[sum(w.index(p)//3==l for w in T) for l in range(6)] for p in range(1,19)}; assert all(max(x)==1 for x in c.values())
miss={p:c[p].index(0) for p in c}; print([[ [miss[p]+1 for p in g] for g in w] for w in F])
P=list(permutations(range(6)));H=Counter()
hit=[[sum(1<<p for g,l in zip(w,q) for p in g if miss[p]==l) for q in P] for w in F]
where=[[{p:l for g,l in zip(w,q) for p in g} for q in P] for w in F]
for i in range(720):
    for j in range(720):
        z=18-bin(hit[0][i]|hit[1][j]).count('1')
        if z<=7: # triple visits
            a,b=where[0][i],where[1][j]; z+=sum(a[p]==b[p]!=miss[p] for p in a); H[z]+=1
print(sorted(H.items())[:6])
O=[]
for i in range(720):
    for j in range(720):
        z=18-bin(hit[0][i]|hit[1][j]).count('1')
        if z<=7:
            a,b=where[0][i],where[1][j]; z+=sum(a[p]==b[p]!=miss[p] for p in a)
            if z<=7:
                rows=[]
                for w,q in zip(F,(P[i],P[j])):
                    r=[None]*6
                    for g,l in zip(w,q): r[l]=g
                    rows+=[p for g in r for p in g]
                O.append((z,rows))
O.sort(key=lambda x:x[0]); open('tmp/F18lay','w').write('\n'.join(' '.join(map(str,[z]+r)) for z,r in O)+'\n')
