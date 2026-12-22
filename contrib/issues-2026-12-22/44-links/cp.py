"""Can a tighter target be met? cp.py M K B lo hi S H seconds workers [cap]. cap: takeover total at most this. Groups only; block 1 fixed."""
import sys
from itertools import combinations
from ortools.sat.python import cp_model
M,K,B,lo,hi,S,H=map(int,sys.argv[1:8]);n=M*K;m=cp_model.CpModel()
x=[[[m.NewBoolVar("") for p in range(M)] for b in range(B)] for a in range(n)]
for a in range(n):
    for b in range(B):m.AddExactlyOne(x[a][b])
    for p in range(M):
        m.AddAtMostOne(x[a][b][p] for b in range(B));m.Add(x[a][0][p]==(a//K==p))
    if a%K:  # bowlers who share a pair in block 1 are interchangeable
        m.Add(sum(p*x[a][1][p] for p in range(M))>=1+sum(p*x[a-1][1][p] for p in range(M)))
for b in range(B):
    for p in range(M):m.Add(sum(x[a][b][p] for a in range(n))==K)
v=[[sum(x[a][b][p] for b in range(B)) for p in range(M)] for a in range(n)]
for p,q in combinations(range(M),2):
    w=[]
    for a in range(n):
        t=m.NewBoolVar("");m.Add(v[a][p]+v[a][q]==2).OnlyEnforceIf(t);m.Add(v[a][p]+v[a][q]<=1).OnlyEnforceIf(t.Not());w.append(t)
    m.AddLinearConstraint(sum(w),lo,hi)
G=[]
for a,c in combinations(range(n),2):
    e={}
    for b in range(B):
        for d in range(B):
            s=m.NewBoolVar("");e[b,d]=s
            for p in range(M):m.AddBoolOr(x[a][b][p].Not(),x[c][d][p].Not(),s);m.AddBoolOr(s.Not(),x[a][b][p].Not(),x[c][d][p])
    m.AddAtMostOne(e[b,b] for b in range(B))
    m.Add(sum(s for (b,d),s in e.items() if b!=d)<=H)
    D=sum((1 if b<d else -1)*s for (b,d),s in e.items() if b!=d);m.AddLinearConstraint(D,-S,S)
    if len(sys.argv)>10:g=m.NewIntVar(0,S,'');m.Add(g>=D);m.Add(g>=-D);G.append(g)
if G:m.Add(sum(G)<=int(sys.argv[10]))
s=cp_model.CpSolver();s.parameters.max_time_in_seconds=float(sys.argv[8]);s.parameters.num_workers=int(sys.argv[9]);st=s.Solve(m)
print(*sys.argv[1:8],'cap',*sys.argv[10:],s.StatusName(st),round(s.WallTime(),1),flush=True)
if st in(2,4):print('P',*[p for b in range(B) for a in range(n) for p in range(M) if s.Value(x[a][b][p])])
