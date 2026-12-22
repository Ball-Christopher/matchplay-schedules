"""designs of gen36 -> problem files (round 1 = new v36, blocks 12+11+14+16+17), checked: every couple twice, parts clash-free"""
import json,sys
from itertools import combinations
from collections import Counter
one=json.load(open('../05-pattern-lanes-trios/v36.json'))['weeks']; r1={frozenset(w[i:i+3]) for w in one for i in range(0,36,3)}
for k,l in enumerate(open(sys.argv[1])):
    a=list(map(int,l.split())); R=[a[i:i+36] for i in range(0,1260,36)]; c=Counter(); 
    for x,y in ((0,2),(2,18),(18,35)):
        e=Counter(frozenset(p) for w in R[x:y] for i in range(0,36,3) for p in combinations(w[i:i+3],2)); assert max(e.values())==1; c+=e
    assert len(c)==630 and set(c.values())=={2} and all(sorted(w)==list(range(1,37)) for w in R)
    t=[frozenset(w[i:i+3]) for w in R for i in range(0,36,3)]; bl=[0]*12+[1]*11+[2]*14+[3]*16+[4]*17
    open(f'{sys.argv[2]}_{k}','w').write('\n'.join(['36 12 35 '+' '.join(map(str,bl))]+[' '.join(map(str,w)) for w in one+R]+['0 0 0 0 4 2 0 0 0 0 0'])+'\n'); print(k,'inside repeats',len(t)-len(set(t)))
