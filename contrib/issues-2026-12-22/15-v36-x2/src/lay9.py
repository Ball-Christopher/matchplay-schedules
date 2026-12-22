"""Best translation-following lane layouts: visits off even (per bowler orbit) for each run in runs.json."""
import json, itertools, numpy as np
from collections import Counter
S=np.array([[((a//3-b//3)%3)*3+(a-b)%3 for b in range(9)] for a in range(9)])
P=np.array([(0,)+p for p in itertools.permutations(range(1,9))])
R=json.load(open('runs.json'))
for k,r in enumerate(R):
    C=np.zeros((len(P),4,9),np.int8)
    for g,q in enumerate(r['base']):
        for p in q: C[np.arange(len(P)),p//9,S[P[:,g],p%9]]+=1
    tot=Counter();best=99
    for c1 in range(9):
        for c2 in range(9):
            D=C.copy()
            for i in range(4): D[:,i,S[c1,r['T'][0][i]]]+=1; D[:,i,S[c2,r['T'][1][i]]]+=1
            e=(np.maximum(D-2,0)+np.maximum(1-D,0)).sum((1,2))
            tot.update(e.tolist())
    print(k,sorted(tot.items())[:5])
# layouts with at most 3 off per orbit -> lay9.txt : class e l0..l8 c1 c2 ; classes.txt : base (36) T1 T2
import sys
E_=int(sys.argv[1]) if len(sys.argv)>1 else 3
with open('lay9.txt','w') as f, open('classes.txt','w') as h:
    for k,r in enumerate(R):
        print(*[p for q in r['base'] for p in q],*r['T'][0],*r['T'][1],file=h)
        C=np.zeros((len(P),4,9),np.int8)
        for g,q in enumerate(r['base']):
            for p in q: C[np.arange(len(P)),p//9,S[P[:,g],p%9]]+=1
        for c1 in range(9):
            for c2 in range(9):
                D=C.copy()
                for i in range(4): D[:,i,S[c1,r['T'][0][i]]]+=1; D[:,i,S[c2,r['T'][1][i]]]+=1
                e=(np.maximum(D-2,0)+np.maximum(1-D,0)).sum((1,2))
                for j in np.nonzero(e<=E_)[0]: print(k,e[j],*P[j],c1,c2,file=f)
