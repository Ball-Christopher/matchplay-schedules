"""Exact search for ten blocks of 12 bowlers in fours with no ordered follow used twice
and at most LAM meetings, invariant under a point permutation g and a block permutation h.
Usage: sym.py name time [B] [LAM] [workers]     name in CASES
Directed 4-cycles (lane order) are the variables; one variable per orbit of <(h,g)>."""
import sys, json, time
from itertools import permutations
from ortools.sat.python import cp_model

def perm(cyc, n):
    p=list(range(n)); i=0
    for L in cyc:
        for j in range(L): p[i+j]=i+(j+1)%L
        i+=L
    return p
# (point cycle type, block cycle type, reverse direction?)
def solve(pt, bt, rev, tl, LAM=3, workers=3, seed=0, fmax=1):
    B=sum(bt); g=perm(pt,12); h=perm(bt,B)
    can=lambda c: min(c[i:]+c[:i] for i in range(4))
    cyc=sorted({can(p) for p in permutations(range(12),4)})
    def act(k):
        c,q=k; q=tuple(g[x] for x in q)
        if rev: q=q[::-1]
        return h[c],can(q)
    m=cp_model.CpModel(); var={}
    pts={}; arcs={}; prs={}
    for c in range(B):
        for q in cyc:
            if (c,q) in var: continue
            orb=[(c,q)]; k=act((c,q))
            while k!=(c,q): orb.append(k); k=act(k)
            v=m.NewBoolVar(''); 
            for k in orb: var[k]=v
    for (c,q),v in var.items():
        for x in q: pts.setdefault((c,x),[]).append(v)
        for i in range(4):
            arcs.setdefault((q[i],q[(i+1)%4]),[]).append(v)
            for j in range(i): prs.setdefault((min(q[i],q[j]),max(q[i],q[j])),[]).append(v)
    done=set()
    def add(vs,ub,eq=False):
        cnt={}
        for v in vs: cnt[v.Index()]=cnt.get(v.Index(),0)+1
        key=(tuple(sorted(cnt.items())),ub)
        if key in done: return
        done.add(key); byi={v.Index():v for v in vs}
        if eq:
            for i in [i for i,k in cnt.items() if k>1]: m.Add(byi[i]==0); cnt.pop(i)
            m.AddExactlyOne([byi[i] for i in cnt])
        elif ub==1:
            for i in [i for i,k in cnt.items() if k>1]: m.Add(byi[i]==0); cnt.pop(i)
            m.AddAtMostOne([byi[i] for i in cnt])
        else: m.Add(sum(k*byi[i] for i,k in cnt.items())<=ub)
    for vs in pts.values(): add(vs,1,True)
    for vs in arcs.values(): add(vs,fmax)
    for vs in prs.values(): add(vs,LAM)
    s=cp_model.CpSolver(); s.parameters.num_workers=workers; s.parameters.max_time_in_seconds=tl; s.parameters.random_seed=seed
    t=time.time(); st=s.StatusName(s.Solve(m)); draw=None
    if st in('OPTIMAL','FEASIBLE'):
        draw=[[list(q) for q in cyc if s.Value(var[c,q])] for c in range(B)]
    return st,round(time.time()-t,1),draw
if __name__=='__main__':
    tl=float(sys.argv[1]); 
    P={2:[(2,)*6,(2,)*5+(1,)*2,(2,)*4+(1,)*4],3:[(3,)*4,(3,)*3+(1,)*3],5:[(5,5,1,1)],4:[(4,4,4),(4,4,2,2),(4,4,2,1,1),(4,4,1,1,1,1)],
       6:[(6,6),(6,3,3),(6,3,2,1),(6,6)],10:[(10,2),(10,1,1)],8:[(8,4),(8,2,2)],9:[(9,3),(9,1,1,1)]}
    Q={2:[(2,)*5,(2,)*4+(1,)*2,(2,)*3+(1,)*4],3:[(3,)*3+(1,),(3,)*2+(1,)*4],5:[(5,5)],4:[(4,4,2),(4,4,1,1)],6:[(6,3,1),(6,2,2),(6,2,1,1)],10:[(10,)],8:[(8,2),(8,1,1)],9:[(9,1)]}
    # positive control: 11 blocks, 4 meetings, each follow once
    print('control',*solve((11,1),(11,),False,120,LAM=4),flush=True)
    for o in (10,5,9,8,6,4,3,2):
        for a in P[o]:
            for b in Q[o]:
                for rev in ((False,True) if o%2==0 else (False,)):
                    st,t,d=solve(a,b,rev,tl); print(o,a,b,rev,st,t,flush=True)
                    if d:
                        print('FOUND',json.dumps(d),flush=True); open('found.jsonl','a').write(json.dumps(dict(pt=a,bt=b,rev=rev,draw=d))+'\n')
