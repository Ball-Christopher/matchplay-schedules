"""lns.py PROBLEM RESULT.json OUT.json SECONDS K SEED : large-neighbourhood search on round 2's lanes.  Each step frees the lanes of K weeks and
solves them exactly (CP-SAT, 1 worker): season visits off first, then visits off within patterns, then same-lane moves."""
import json,sys,random,time
from collections import Counter
from ortools.sat.python import cp_model
prob,res,out,secs,K,seed=sys.argv[1:7]; K=int(K); random.seed(int(seed)); h=list(map(int,open(prob).readline().split())); v,L,n=h[:3]; bl=h[3:]; W=json.load(open(res)); T=2*n; P=range(1,v+1)
import os; WF,WP,WS=[int(z) for z in os.environ.get("W","60,4,1").split(",")]; bt={b:[t for t in range(T) if bl[t]==b] for b in range(max(bl)+1)}; off=lambda c,m:max(0,c-(-(-m//L)))+max(0,m//L-c)
def score(W):
    at=[{p:i//3 for i,p in enumerate(w)} for w in W]; f=sum(off(sum(a[p]==l for a in at),T) for p in P for l in range(L)); q=sum(off(sum(at[t][p]==l for t in ts),len(ts)) for ts in bt.values() for p in P for l in range(L)); s=sum(at[t][p]==at[t-1][p] for t in range(n,T) for p in P)
    return f,q,s,at
f,q,s,at=score(W); print('start',f,q,s,flush=True); t0=time.time(); it=0
while time.time()-t0<float(secs):
    it+=1; trouble=[p for p in P if any(off(sum(a[p]==l for a in at),T) for l in range(L))]
    if random.random()<.5: b=random.choice([b for b in bt if any(t>=n for t in bt[b])]); pool=[t for t in bt[b] if t>=n]; fr=random.sample(pool,min(K,len(pool)))
    else: fr=random.sample(range(n,T),K)
    F=set(fr); m=cp_model.CpModel(); x={}
    G={t:[W[t][i:i+3] for i in range(0,v,3)] for t in fr}
    for t in fr:
        for g in range(L):
            for l in range(L): x[t,g,l]=m.NewBoolVar(''); m.AddHint(x[t,g,l],int(g==l))
            m.AddExactlyOne(x[t,g,l] for l in range(L))
        for l in range(L): m.AddExactlyOne(x[t,g,l] for g in range(L))
    gi={(t,p):g for t in fr for g in range(L) for p in G[t][g]}; obj=[]
    A=lambda t,p,l: x[t,gi[t,p],l] if t in F else int(at[t][p]==l)
    def pen(ex,m_,w):
        lo,hi=m_//L,-(-m_//L); o=m.NewIntVar(0,9,''); u=m.NewIntVar(0,9,''); m.Add(o>=ex-hi); m.Add(u>=lo-ex); obj.append(w*(o+u))
    bs={bl[t] for t in fr}
    for p in P:
        for l in range(L):
            pen(sum(A(t,p,l) for t in fr)+sum(at[t][p]==l for t in range(T) if t not in F),T,WF)
            for b in bs: pen(sum(A(t,p,l) for t in bt[b]),len(bt[b]),WP)
            for t in {u for t in fr for u in (t,t+1) if u<T}:
                y=m.NewBoolVar(''); m.Add(y>=A(t,p,l)+A(t-1,p,l)-1); obj.append(WS*y)
    m.Minimize(sum(obj)); S=cp_model.CpSolver(); S.parameters.num_workers=1; S.parameters.max_time_in_seconds=8; S.parameters.random_seed=it; r=S.Solve(m)
    if r not in(2,4): continue
    W2=W[:]
    for t in fr: W2[t]=[p for l in range(L) for g in range(L) if S.Value(x[t,g,l]) for p in G[t][g]]
    z=score(W2)
    if WF*z[0]+WP*z[1]+WS*z[2]<=WF*f+WP*q+WS*s:
        if (z[0],z[1],z[2])!=(f,q,s): print(it,round(time.time()-t0),S.StatusName(r),z[:3],flush=True)
        W=W2; f,q,s,at=z; json.dump(W,open(out,'w'))
print('end',it,f,q,s)
