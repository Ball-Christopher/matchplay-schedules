"""walk.py PROBLEM RESULT.json OUT.json SECONDS K SEED : exact season lanes by walking.  Each step frees K weeks of round 2, solves their lanes
exactly for season visits off, with small random costs as tie-break, so equal solutions are walked through instead of sticking."""
import json,sys,random,time
from ortools.sat.python import cp_model
prob,res,out,secs,K,seed=sys.argv[1:7]; K=int(K); random.seed(int(seed)); h=list(map(int,open(prob).readline().split())); v,L,n=h[:3]; W=json.load(open(res)); T=2*n; lo,hi=T//L,-(-T//L); P=range(1,v+1)
C=[[0]*L for _ in range(v+1)]
for w in W:
    for i,p in enumerate(w): C[p][i//3]+=1
off=lambda:sum(max(0,c-hi)+max(0,lo-c) for p in P for c in C[p])
f=off(); best=f; print('start',f,flush=True); t0=time.time(); it=0
while f and time.time()-t0<float(secs):
    it+=1; fr=random.sample(range(n,T),K); G={t:[W[t][i:i+3] for i in range(0,v,3)] for t in fr}; m=cp_model.CpModel(); x={}; terms={(p,l):[] for p in P for l in range(L)}; obj=[]; base=[c[:] for c in C]
    for t in fr:
        for g in range(L):
            for l in range(L):
                y=x[t,g,l]=m.NewBoolVar(''); m.AddHint(y,int(g==l)); obj.append(random.randrange(4)*y)
                for p in G[t][g]: terms[p,l].append(y)
            for p in G[t][g]: base[p][g]-=1
            m.AddExactlyOne(x[t,g,l] for l in range(L))
        for l in range(L): m.AddExactlyOne(x[t,g,l] for g in range(L))
    for p in P:
        for l in range(L):
            e=base[p][l]+sum(terms[p,l]); a=m.NewIntVar(0,9,''); b=m.NewIntVar(0,9,''); m.Add(a>=e-hi); m.Add(b>=lo-e); obj.append(200*(a+b))
    m.Minimize(sum(obj)); s=cp_model.CpSolver(); s.parameters.num_workers=1; s.parameters.max_time_in_seconds=1.5; s.parameters.random_seed=it; r=s.Solve(m)
    if r not in(2,4): continue
    N={t:[p for l in range(L) for g in range(L) if s.Value(x[t,g,l]) for p in G[t][g]] for t in fr}; old={t:W[t] for t in fr}; keep=[c[:] for c in C]; C=base
    for t in fr:
        for i,p in enumerate(N[t]): C[p][i//3]+=1
        W[t]=N[t]
    z=off()
    if z>f:
        C=keep
        for t in fr: W[t]=old[t]
        continue
    f=z
    if f<best: best=f; print(it,round(time.time()-t0),'s',f,flush=True); json.dump(W,open(out,'w'))
print('end',it,f)
