"""K=2, two blocks, M pairs: shortest walking with no couple of pairs linked twice and the meeting graph one ring
(largest lambda2 for a 2-regular graph). Arc p->q; next arc on the ring shares a head, then a tail."""
import sys,json
from ortools.sat.python import cp_model
def solve(M,W,tl=300):
    m=cp_model.CpModel();a={(p,q):m.NewBoolVar("") for p in range(M) for q in range(M) if p!=q and abs(p-q)<=W}
    for p in range(M):
        m.Add(sum(v for (i,j),v in a.items() if i==p)==2);m.Add(sum(v for (i,j),v in a.items() if j==p)==2)
        for q in range(p):
            if (p,q) in a:m.Add(a[p,q]+a[q,p]<=1)
    # Hamiltonian ring in the bipartite graph tails 0..M-1, heads M..2M-1
    C=[]
    for (p,q),v in a.items():
        f,g=m.NewBoolVar(""),m.NewBoolVar("");C+=[(p,M+q,f),(M+q,p,g)];m.Add(f+g==v)
    m.AddCircuit(C);m.Minimize(sum(abs(p-q)*v for (p,q),v in a.items()))
    s=cp_model.CpSolver();s.parameters.num_workers=1;s.parameters.max_time_in_seconds=tl;st=s.Solve(m)
    return s.StatusName(st),(int(s.ObjectiveValue()),s.BestObjectiveBound(),[sum(1<<q for q in range(M) if (p,q) in a and s.Value(a[p,q])) for p in range(M)]) if st in(2,4) else None
for M in (6,7,8,9,10):
    for W in range(2,M):
        r=solve(M,W);print(M,W,*r,flush=True)
        if r[1]:break
