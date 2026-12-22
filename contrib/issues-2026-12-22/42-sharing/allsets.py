"""7 pairs of 5, 4 blocks, worst sharing 2 (the even share). README: every set of 4 pairs out of 7 is then used by exactly one bowler,
so the only unknown is the order each bowler visits their four pairs. Exact cover by CP-SAT / SAT.
   allsets.py [t]     t = 2 (question) or 3 (control: couples with 3 pairs in common need not meet)"""
import sys,itertools as I
from ortools.sat.python import cp_model
t=int(sys.argv[1]) if len(sys.argv)>1 else 2
S=list(I.combinations(range(7),4));m=cp_model.CpModel()
x={(i,p,b):m.NewBoolVar("") for i,s in enumerate(S) for p in s for b in range(4)}
for i,s in enumerate(S):
    for p in s:m.AddExactlyOne(x[i,p,b] for b in range(4))
    for b in range(4):m.AddExactlyOne(x[i,p,b] for p in s)
for p in range(7):
    for b in range(4):m.Add(sum(x[i,p,b] for i,s in enumerate(S) if p in s)==5)
for i,j in I.combinations(range(35),2):
    c=sorted(set(S[i])&set(S[j]));y=[]
    for p in c:
        e=m.NewBoolVar("");y.append(e)
        for b in range(4):
            m.AddBoolOr([x[i,p,b].Not(),x[j,p,b].Not(),e]);m.AddBoolOr([e.Not(),x[i,p,b].Not(),x[j,p,b]])
    if len(c)>=2:m.AddAtMostOne(y)
    if len(c)-1>=t:m.AddExactlyOne(y)
for k in range(4):m.Add(x[0,S[0][k],k]==1)      # blocks renamed so that the first bowler goes 1,2,3,4
z=cp_model.CpSolver();z.parameters.num_workers=1;z.parameters.max_time_in_seconds=float(sys.argv[2]) if len(sys.argv)>2 else 300
r=z.Solve(m);print("t",t,z.StatusName(r),round(z.UserTime(),1),"s",z.NumBranches(),"branches",z.NumConflicts(),"conflicts")
if r in(2,4):print([[next(p for p in s if z.Value(x[i,p,b])) for b in range(4)] for i,s in enumerate(S)])
