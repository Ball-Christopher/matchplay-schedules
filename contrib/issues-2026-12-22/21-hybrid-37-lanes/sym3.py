"""Exact lanes with the order-3 symmetry of the 37-bowler groups: the relabelling h = g^2 also permutes lane pairs (cycles 3,3,3,1,1).
usage: sym3.py raw.json out.txt seconds seed [excuse]   (excuse = bowler orbits allowed off)"""
import json,sys
from ortools.sat.python import cp_model
r=json.load(open(sys.argv[1]));W=[[frozenset(b) for b in w] for w in r['weeks']];n=11;R=14
g=list(range(38));s=1
for c in r['cycles']:
    for i in range(c):g[s+i]=s+(i+1)%c
    s+=c
h=[g[g[x]] for x in range(38)];sig=[1,2,0,4,5,3,7,8,6,9,10]
S=[frozenset(w) for w in W];img=[S.index(frozenset(frozenset(h[x] for x in b) for b in w)) for w in W]
M=cp_model.CpModel();X={}
for w in range(R):
    for b in W[w]:
        for l in range(n):X[w,b,l]=M.NewBoolVar('')
for w in range(R):
    for b in W[w]:
        M.AddExactlyOne(X[w,b,l] for l in range(n));hb=frozenset(h[x] for x in b)
        for l in range(n):M.Add(X[w,b,l]==X[img[w],hb,sig[l]])
    for l in range(n):M.AddAtMostOne(X[w,b,l] for b in W[w])
ex=[]
for p in range(1,38):
    if min(p,h[p],h[h[p]])!=p:continue
    e=M.NewBoolVar('');ex.append(e)
    for l in range(n):
        t=sum(X[w,b,l] for w in range(R) for b in W[w] if p in b);M.Add(t>=1).OnlyEnforceIf(e.Not());M.Add(t<=2).OnlyEnforceIf(e.Not())
M.Add(sum(ex)<=int(sys.argv[5]) if len(sys.argv)>5 else sum(ex)==0)
Z=cp_model.CpSolver();Z.parameters.num_workers=1;Z.parameters.max_time_in_seconds=float(sys.argv[3]);Z.parameters.random_seed=int(sys.argv[4])
q=Z.Solve(M);print(Z.StatusName(q),Z.WallTime(),Z.NumBranches())
if q in(2,4):
    print('off orbits',sum(Z.Value(e) for e in ex));o=[]
    for w in range(R):
        a=[None]*n
        for b in W[w]:
            for l in range(n):
                if Z.Value(X[w,b,l]):a[l]=sorted(b)
        o.append(a)
    json.dump(o,open(sys.argv[2],'w'))
