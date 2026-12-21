# separate check: can a balanced draw with max 2 meetings have fewer repeats than the new bound?
from itertools import combinations
from ortools.sat.python import cp_model
def run(M,K,B,cap,limit=150):
    n=M*K; m=cp_model.CpModel()
    x=[[[m.NewBoolVar('') for p in range(M)] for t in range(B)] for b in range(n)]
    for b in range(n):
        for t in range(B): m.AddExactlyOne(x[b][t])
        for p in range(M):
            s=sum(x[b][t][p] for t in range(B)); m.Add(s>=B//M); m.Add(s<=-(-B//M))
            m.Add(x[b][0][p]==int(b//K==p))
    for t in range(B):
        for p in range(M): m.Add(sum(x[b][t][p] for b in range(n))==K)
    ex=[]
    for a,b in combinations(range(n),2):
        z=[]
        for t in range(B):
            for p in range(M):
                v=m.NewBoolVar(''); m.AddImplication(v,x[a][t][p]); m.AddImplication(v,x[b][t][p]); m.AddBoolOr([x[a][t][p].Not(),x[b][t][p].Not(),v]); z.append(v)
        m.Add(sum(z)<=2); e=m.NewBoolVar(''); m.Add(e>=sum(z)-1); ex.append(e)
    m.Add(sum(ex)<=cap)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=limit; s.parameters.num_workers=16
    print(f"{M}x{K} B={B} repeats<={cap}:",s.StatusName(s.Solve(m)),round(s.WallTime(),1),flush=True)
for a in ((3,3,4,8),(3,3,4,9),(3,3,5,11),(3,3,5,12),(3,4,4,23),(3,4,4,24)): run(*a)
