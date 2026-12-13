"""Lanes for fixed groups/weeks/patterns: season counts within one of floor/ceil, minimise lane excess per pattern.
usage: relax.py FILE SECONDS [SEASON_SLACK=1] [MAXOFF]"""
import json,sys,itertools
from ortools.sat.python import cp_model
f=sys.argv[1]; secs=float(sys.argv[2]); slack=int(sys.argv[3]) if len(sys.argv)>3 else 1
d=json.load(open(f)); k=d['group']; v=d['players']; W=d['weeks']; T=len(W); L=v//k
B=d.get('blocks') or d.get('oil_blocks')
G=[[tuple(w[l*k:(l+1)*k]) for l in range(L)] for w in W]
pat=[i for i,b in enumerate(B) for _ in range(b)]
m=cp_model.CpModel(); x={}
for w in range(T):
    for g in range(L):
        for l in range(L): x[w,g,l]=m.NewBoolVar('')
        m.AddExactlyOne(x[w,g,l] for l in range(L))
    for l in range(L): m.AddExactlyOne(x[w,g,l] for g in range(L))
at={}  # (w,b)->g
for w in range(T):
    for g,grp in enumerate(G[w]):
        for b in grp: at[w,b]=g
lo,hi=T//L,-(-T//L)
pex=[];sex=[];stay=[]
for b in range(1,v+1):
    for l in range(L):
        s=0
        for p,bl in enumerate(B):
            ws=[w for w in range(T) if pat[w]==p]
            c=sum(x[w,at[w,b],l] for w in ws); s+=c
            plo,phi=bl//L,-(-bl//L)
            e=m.NewIntVar(0,bl,''); m.Add(e>=c-phi); m.Add(e>=plo-c); pex.append(e)
        m.AddLinearConstraint(s,lo-slack,hi+slack)
        e=m.NewIntVar(0,T,''); m.Add(e>=s-hi); m.Add(e>=lo-s); sex.append(e)
    for w in range(1,T):
        for l in range(L):
            y=m.NewBoolVar(''); m.AddBoolAnd([x[w,at[w,b],l],x[w-1,at[w-1,b],l]]).OnlyEnforceIf(y)
            m.AddBoolOr([x[w,at[w,b],l].Not(),x[w-1,at[w-1,b],l].Not(),y]); stay.append(y)
for w in range(T):
    for g in range(L): m.AddHint(x[w,g,g],1)
m.Minimize(1000*sum(pex)+30*sum(sex)+sum(stay))
s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=secs; s.parameters.num_workers=8
st=s.Solve(m)
P=sum(s.Value(e) for e in pex); S=sum(s.Value(e) for e in sex); Y=sum(s.Value(e) for e in stay)
off=0
newW=[]
for w in range(T):
    row=[None]*L
    for g in range(L):
        for l in range(L):
            if s.Value(x[w,g,l]): row[l]=list(G[w][g])
    newW.append([p for g in row for p in g])
cnt={}
for w in newW:
    for l in range(L):
        for b in w[l*k:(l+1)*k]: cnt.setdefault(b,[0]*L)[l]+=1
off=sum(any(not lo<=c<=hi for c in cs) for cs in cnt.values())
print(json.dumps(dict(file=f,status=s.StatusName(st),pattern_excess=P,season_excess=S,bowlers_off=off,stay=Y,bound=s.BestObjectiveBound())))
json.dump(newW,open(sys.argv[1].split('/')[-2]+'_'+sys.argv[1].split('/')[-1].replace('.json',f'_relax{slack}.weeks.json'),'w'))
