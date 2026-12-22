"""Large-neighbourhood repair: groups, patterns fixed; re-lane a few weeks at a time, season lanes exact,
fewest bowler-weeks with lane gap >= 3 (excess). usage: repair36.py start.json out.json seconds seed"""
import sys,json,random,time
from ortools.sat.python import cp_model
N=36;L=9
def load(f):
    d=json.load(open(f)); w=d['weeks'] if isinstance(d,dict) else d
    if isinstance(w[0][0],int): w=[[x[4*i:4*i+4] for i in range(L)] for x in w]
    lo=min(p for g in w[0] for p in g); return [[[p-lo for p in g] for g in x] for x in w]
def viol(W):
    n=[[0]*L for _ in range(N)];v=[]
    for w in W:
        for l,g in enumerate(w):
            for p in g:n[p][l]+=1
        v.append(sum(max(0,max(r)-min(r)-2) for r in n))
    return v, sum(c not in(3,4) for r in n for c in r)
def relane(W,F,limit,seed,ub):
    m=cp_model.CpModel(); F=sorted(F); x={}
    for w in F:
        for g in range(L):
            for l in range(L): x[w,g,l]=m.new_bool_var('')
            m.add_exactly_one(x[w,g,l] for l in range(L))
        for l in range(L): m.add_exactly_one(x[w,g,l] for g in range(L))
        for g in range(L):
            for l in range(L): m.add_hint(x[w,g,l],g==l)
    where=[{p:g for g,gr in enumerate(w) for p in gr} for w in W]
    obj=[]
    for p in range(N):
        fix=[0]*L; var=[[] for _ in range(L)]
        for t in range(len(W)):
            if t in F:
                for l in range(L): var[l].append(x[t,where[t][p],l])
            else: fix[where[t][p]]+=1
            if t==len(W)-1:
                for l in range(L): m.add_linear_constraint(sum(var[l])+fix[l],3,4)
            elif t>=2:
                lo=min(fix); hi=max(f+len(v) for f,v in zip(fix,var))
                if hi-lo<=2: continue
                b=m.new_int_var(0,4,''); e=m.new_int_var(0,2,''); obj.append(e)
                for l in range(L):
                    s=sum(var[l])+fix[l]; m.add(s>=b); m.add(s<=b+2+e)
    m.add(sum(obj)<=ub); m.minimize(sum(obj))
    s=cp_model.CpSolver(); s.parameters.num_workers=2; s.parameters.max_time_in_seconds=limit; s.parameters.random_seed=seed
    r=s.solve(m)
    if r not in(2,4): return None,s.status_name(r)
    out=[w[:] for w in W]
    for w in F: out[w]=[W[w][next(g for g in range(L) if s.value(x[w,g,l]))] for l in range(L)]
    return out,s.status_name(r)
if __name__=='__main__':
    W=load(sys.argv[1]); out=sys.argv[2]; T=float(sys.argv[3]); rng=random.Random(int(sys.argv[4])); t0=time.time()
    v,o=viol(W); print('start',sum(v),o,v,flush=True); k=5; n=0
    while sum(v) and time.time()-t0<T:
        n+=1; bad=[t for t,c in enumerate(v) if c]; t=rng.choice(bad)
        F={t}
        while len(F)<k:
            F.add(rng.choice([rng.randrange(35),max(0,min(34,t+rng.randint(-6,6)))]))
        A,st=relane(W,F,40,n,sum(v)); 
        if A:
            nv,o=viol(A); assert o==0
            if sum(nv)<sum(v): print(n,k,sorted(F),st,sum(nv),round(time.time()-t0),flush=True)
            W,v=A,nv; json.dump([[[p+1 for p in g] for g in w] for w in W],open(out,'w'))
        k=5 if st=='UNKNOWN' or st=='FEASIBLE' and k>5 else min(12,k+(n%3==0))
    print('end',n,sum(v),v,'k',k,round(time.time()-t0))
