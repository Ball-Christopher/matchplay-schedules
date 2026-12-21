"""Enumerate groupings with an order-5 or order-10 symmetry: follows once, meetings 2..3,
every couple follows at least one way. Writes groupings.txt (30 cycles of 4 per line)."""
import sys, time, hashlib
from itertools import permutations
from ortools.sat.python import cp_model
from sym import perm
def run(pt,bt,rev,tl,out,seen,cap,lo=2,workers=1,enum=True):
    B=10; g=perm(pt,12); h=perm(bt,B)
    can=lambda c: min(c[i:]+c[:i] for i in range(4))
    cyc=sorted({can(p) for p in permutations(range(12),4)})
    def act(k):
        q=tuple(g[x] for x in k[1]); return h[k[0]],can(q[::-1] if rev else q)
    m=cp_model.CpModel(); var={}; reps=[]
    for c in range(B):
        for q in cyc:
            if (c,q) in var: continue
            v=m.NewBoolVar(''); k=(c,q); reps.append(v)
            while k not in var: var[k]=v; k=act(k)
    P={};A={};M={}
    for (c,q),v in var.items():
        for x in q: P.setdefault((c,x),[]).append(v)
        for i in range(4):
            A.setdefault((q[i],q[(i+1)%4]),[]).append(v)
            for j in range(i): M.setdefault((min(q[i],q[j]),max(q[i],q[j])),[]).append(v)
    for v in P.values(): m.Add(sum(v)==1)
    for v in A.values(): m.Add(sum(v)<=1)
    for (a,b),v in M.items():
        m.AddLinearConstraint(sum(v),lo,3)
        if lo: m.Add(sum(A[a,b])+sum(A[b,a])>=1)
    n=[0,0]
    class CB(cp_model.CpSolverSolutionCallback):
        def on_solution_callback(s):
            n[0]+=1
            d=[[q for q in cyc if s.Value(var[c,q])] for c in range(B)]
            # colour-refinement hash (invariant under renaming)
            col=[0]*12
            suc={a:[] for a in range(12)}
            for t in range(5):
                blk=[hash(tuple(sorted(min(tuple(col[x] for x in q[i:]+q[:i]) for i in range(4)) for q in b))) for b in d]
                new=[[] for _ in range(12)]
                for bi,b in enumerate(d):
                    for q in b:
                        for i,x in enumerate(q): new[x].append((blk[bi],)+tuple(col[y] for y in q[i:]+q[:i]))
                # couple counts enter in the first round
                if t==0:
                    mt={}
                    for b in d:
                        for q in b:
                            for i in range(4): mt[q[i],q[(i+2)%4]]=mt[q[(i+2)%4],q[i]]=mt.get((q[i],q[(i+2)%4]),0)+1
                    adj={x:[y for y in range(12) if y!=x and mt.get((x,y),0)==0] for x in range(12)}
                col=[hash((col[x],tuple(sorted(new[x])),tuple(sorted(col[y] for y in adj[x])))) for x in range(12)]
            key=(tuple(sorted(col)),)
            if key not in seen:
                seen.add(key); n[1]+=1; out.write(' '.join(str(x) for b in d for q in b for x in q)+'\n'); out.flush()
            if n[0]>=cap: s.StopSearch()
    s=cp_model.CpSolver(); s.parameters.num_workers=workers; s.parameters.enumerate_all_solutions=enum; s.parameters.max_time_in_seconds=tl
    s.parameters.random_seed=1
    st=s.StatusName(s.Solve(m,CB())); print(pt,bt,rev,st,'solutions',n[0],'new classes',n[1],flush=True)
if __name__=='__main__':
    mode=sys.argv[1]; seen=set(); out=open(f'groupings_{mode}.txt','w')
    if mode=='relaxed':   # two fixed bowlers never meet: only max_meet and max_follow at the bound
        run((10,2),(10,),True,60,out,seen,10**6,lo=0)
        run((10,1,1),(10,),False,60,out,seen,10**6,lo=0)
        run((5,5,1,1),(5,5),False,200,out,seen,20000,lo=0)
    else:                 # every couple meets 2 or 3 times and follows at least one way
        T=float(sys.argv[2])
        for pt in [(3,)*4,(4,4,4),(4,4,2,2),(2,)*6,(2,)*5+(1,)*2,(2,)*4+(1,)*4,(3,3,3,1,1,1)]:
            for bt in {3:[(3,3,3,1),(3,3)+(1,)*4],4:[(4,4,2),(4,4,1,1),(4,2,2,2)],2:[(2,)*5,(2,)*4+(1,)*2,(2,)*3+(1,)*4]}[pt[0]]:
                for rev in ((False,True) if pt[0]!=3 else (False,)):
                    run(pt,bt,rev,T,out,seen,1,workers=2,enum=False)
