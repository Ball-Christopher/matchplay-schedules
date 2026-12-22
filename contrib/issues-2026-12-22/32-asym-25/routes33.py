# writes the axis-level input of routes33.cpp for the f=3,F=3 cases left by stage2.py
from collections import Counter
from surplus import cases
from surplus import place
from stage2 import decomps
cs=cases()
for c in [5,7,27,31,49,51,61,71,81,83,111,147,151,181,183]:
    E=place(3,cs[c]);ax=lambda v:(v-3)//2;P=Counter();S=Counter();X=Counter();d=Counter()
    for a,b in E:
        if a<3:X[ax(b)]+=1;assert a==0
        elif ax(a)==ax(b):S[ax(a)]+=2
        else:P[tuple(sorted((ax(a),ax(b))))]+=1
        for v in(a,b):
            if v>=3:d[ax(v)]+=1
    n=max(d)+1
    # order axes: the one with X first
    o=sorted(range(n),key=lambda i:(-X[i],-d[i]))
    D=set()
    for t,ab,pa in decomps(E):
        req=[]
        for vs,ty in [(t,4),(ab,4)]+[(p,3) for p in pa]:
            q=[0]*(n+1)
            for v in vs: q[0 if v==0 else 1+o.index(ax(v))]+=1
            req.append((ty,*q))
        D.add(tuple(req))
    print(c,n,*[f'{d[i]//2} {S[i]//2} {X[i]//2}'for i in o],*[P[tuple(sorted((o[i],o[j])))]//2 for i in range(n)for j in range(i)],len(D),*[x for d in sorted(D) for r in [(len(d),)]+list(d) for x in r])
