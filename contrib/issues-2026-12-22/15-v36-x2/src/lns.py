"""Improve the lanes of a 70-week season (groups and week order fixed): free the lanes of K weeks, solve them exactly (CP-SAT), repeat.
Kept hard: round 1 exact (3-4 visits), season exact (7-8), running lane gap at most 3. Minimised: WP*visits off within patterns
+ WS*same-lane moves + WG*bowler-weeks at gap 3. usage: lns.py IN OUT SECONDS K SEED [WP WS]"""
import sys,random,time
from ortools.sat.python import cp_model
inp,out,secs,K,seed=sys.argv[1:6]; K=int(K); random.seed(int(seed)); WP,WS=map(int,sys.argv[6:8]) if len(sys.argv)>7 else (3,3)
W=[list(map(int,l.split())) for l in open(inp)]; T=70; L=9; P=range(1,37); B=[11,11,11,4,11,11,11]; bl=[b for b,n in enumerate(B) for _ in range(n)]
bt={b:[t for t in range(T) if bl[t]==b] for b in range(7)}
def score(W):
    at=[{p:i//4 for i,p in enumerate(w)} for w in W]; off=0; g3=0; ok=True
    for b,ts in bt.items():
        lo,hi=len(ts)//L,-(-len(ts)//L)
        for p in P:
            c=[0]*L
            for t in ts: c[at[t][p]]+=1
            off+=sum(max(0,x-hi)+max(0,lo-x) for x in c)
    for p in P:
        c=[0]*L
        for t in range(T):
            c[at[t][p]]+=1; g=max(c)-min(c); g3+=g==3; ok&=g<=3
            if t==34: ok&=min(c)>=3 and max(c)<=4
        ok&=min(c)>=7 and max(c)<=8
    st=sum(at[t][p]==at[t-1][p] for t in range(1,T) for p in P)
    return ok,off,st,g3,at
def val(z): return 100*(WP*z[1]+WS*z[2])+z[3]
z=score(W); assert z[0]; print('start',z[1:4],flush=True); t0=time.time(); it=0
while time.time()-t0<float(secs):
    it+=1; r=random.random()
    if r<.3: b=random.randrange(7); fr=random.sample(bt[b],min(K,len(bt[b])))
    elif r<.6: a=random.sample(range(7),2); pool=bt[a[0]]+bt[a[1]]; fr=random.sample(pool,min(K,len(pool)))
    elif r<.8: a=random.randrange(T-K+1); fr=list(range(a,a+K))
    else: fr=random.sample(range(T),K)
    F=set(fr); m=cp_model.CpModel(); x={}; at=z[4]; obj=[]
    for t in fr:
        for g in range(L):
            for l in range(L): x[t,g,l]=m.NewBoolVar(''); m.AddHint(x[t,g,l],int(g==l))
            m.AddExactlyOne(x[t,g,l] for l in range(L))
        for l in range(L): m.AddExactlyOne(x[t,g,l] for g in range(L))
    A=lambda t,p,l: x[t,at[t][p],l] if t in F else int(at[t][p]==l)
    f1=[t for t in fr if t<35]
    for p in P:
        for l in range(L):
            if f1: k=sum(at[t][p]==l for t in range(35) if t not in F); m.AddLinearConstraint(sum(A(t,p,l) for t in f1),3-k,4-k)
            k=sum(at[t][p]==l for t in range(T) if t not in F); m.AddLinearConstraint(sum(A(t,p,l) for t in fr),7-k,8-k)
            for b in {bl[t] for t in fr}:
                n=len(bt[b]); lo,hi=n//L,-(-n//L); s=sum(A(t,p,l) for t in bt[b]); o=m.NewIntVar(0,9,''); m.Add(o>=s-hi); obj.append(WP*o)
                if lo: u=m.NewIntVar(0,1,''); m.Add(u>=lo-s); obj.append(WP*u)
            for t in {u for t in fr for u in (t,t+1) if 0<u<T}:
                y=m.NewBoolVar(''); m.Add(y>=A(t,p,l)+A(t-1,p,l)-1); obj.append(WS*y)
    m.Minimize(sum(obj)); S=cp_model.CpSolver(); S.parameters.num_workers=1; S.parameters.max_time_in_seconds=10; S.parameters.random_seed=it
    if S.Solve(m) not in (2,4): continue
    W2=W[:]
    for t in fr: W2[t]=[p for l in range(L) for g in range(L) if S.Value(x[t,g,l]) for p in W[t][4*g:4*g+4]]
    y=score(W2)
    if y[0] and val(y)<=val(z):
        if val(y)<val(z): print(it,round(time.time()-t0),y[1:4],flush=True); open(out,'w').write('\n'.join(' '.join(map(str,w)) for w in W2)+'\n')
        W=W2; z=y
print('end',it,z[1:4])
