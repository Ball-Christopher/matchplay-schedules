"""exact36.py PROBLEM RESULT.json OUT.json SECONDS : any laning of round 2 with exact season lanes (no objective; the given laning is the hint)"""
import json,sys
from ortools.sat.python import cp_model
prob,res,out,secs=sys.argv[1:5]; h=list(map(int,open(prob).readline().split())); v,L,n=h[:3]; W=json.load(open(res)); T=2*n; m=cp_model.CpModel(); x={}
G=[[w[i:i+3] for i in range(0,v,3)] for w in W]
for t in range(n,T):
    for g in range(L):
        for l in range(L): x[t,g,l]=m.NewBoolVar(''); m.AddHint(x[t,g,l],int(g==l))
        m.AddExactlyOne(x[t,g,l] for l in range(L))
    for l in range(L): m.AddExactlyOne(x[t,g,l] for g in range(L))
for p in range(1,v+1):
    for l in range(L):
        c=sum(p in G[t][l] for t in range(n)); m.AddLinearConstraint(sum(x[t,g,l] for t in range(n,T) for g in range(L) if p in G[t][g]),T//L-c,-(-T//L)-c)
s=cp_model.CpSolver(); s.parameters.num_workers=2; s.parameters.max_time_in_seconds=float(secs); s.parameters.repair_hint=True; r=s.Solve(m); print(s.StatusName(r),round(s.WallTime()),'s')
if r in(2,4):
    for t in range(n,T): W[t]=[p for l in range(L) for g in range(L) if s.Value(x[t,g,l]) for p in G[t][g]]
    json.dump(W,open(out,'w'))
