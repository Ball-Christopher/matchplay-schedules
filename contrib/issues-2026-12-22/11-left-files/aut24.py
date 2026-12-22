"""Inputs for all24u: the three sets of groups with their symmetries, found here by a plain backtracking search on bowlers.
The group orders must match seven.json (72, 504, 168)."""
import json
from itertools import combinations
for r,rep in enumerate(json.load(open('../../../hybrid/tools/uniform/check017/packing24/seven.json'))):
    G=[frozenset(g) for w in rep['fours'] for g in w]+[frozenset(g) for g in rep['leave']]
    wk={}
    for i,w in enumerate(rep['fours']+[rep['leave']]):
        for g in w: wk[frozenset(g)]=i
    of={}
    for g in G:
        for a,b in combinations(g,2): of[a,b]=of[b,a]=g
    A=[];m={}
    def rec(p,used,wm):
        if p==25:
            if all(frozenset(m[x] for x in g) in wk for g in G): A.append([m[i]-1 for i in range(1,25)])
            return
        for y in range(1,25):
            if y in used: continue
            ok=True;new=dict(wm)
            for z in range(1,p):
                a,b=wk[of[p,z]],wk[of[y,m[z]]]
                if new.get(a,b)!=b or len(of[p,z])!=len(of[y,m[z]]): ok=False;break
                new[a]=b
            if not ok: continue
            if len(set(new.values()))<len(new): continue
            for z,t in combinations(range(1,p),2):
                if (of[p,z]==of[p,t])!=(of[y,m[z]]==of[y,m[t]]): ok=False;break
            if not ok: continue
            m[p]=y;rec(p+1,used|{y},new);del m[p]
    rec(1,frozenset(),{})
    assert len(A)==rep['automorphisms'],len(A)
    with open(f'tmp/u{r}.txt','w') as f:
        for w in rep['fours']: print(*[x for g in w for x in g],file=f)
        print(*[x for g in rep['leave'] for x in g],file=f);print(len(A),file=f)
        for a in A: print(*a,file=f)
    print('set',r+1,'symmetries',len(A))
