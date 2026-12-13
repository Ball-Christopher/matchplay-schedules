"""Phase 2: keep pattern excess <= target, minimise bowlers off over the season, then season visits off, then stays.
usage: relax2.py FILE HINTWEEKS TARGET SECONDS OUT"""
import json,sys
from ortools.sat.python import cp_model
f,hint,target,secs,outf=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
d=json.load(open(f)); k=d['group']; v=d['players']; W=d['weeks']; T=len(W); L=v//k
B=d.get('blocks') or d.get('oil_blocks'); H=json.load(open(hint))
G=[[tuple(w[l*k:(l+1)*k]) for l in range(L)] for w in W]
pat=[i for i,b in enumerate(B) for _ in range(b)]
m=cp_model.CpModel(); x={}
for w in range(T):
    for g in range(L):
        for l in range(L): x[w,g,l]=m.NewBoolVar('')
        m.AddExactlyOne(x[w,g,l] for l in range(L))
    for l in range(L): m.AddExactlyOne(x[w,g,l] for g in range(L))
at={(w,b):g for w in range(T) for g,grp in enumerate(G[w]) for b in grp}
lo,hi=T//L,-(-T//L)
pex=[];sex=[];stay=[];offb=[]
for b in range(1,v+1):
    ob=m.NewBoolVar(''); offb.append(ob)
    for l in range(L):
        s=0
        for p,bl in enumerate(B):
            ws=[w for w in range(T) if pat[w]==p]
            c=sum(x[w,at[w,b],l] for w in ws); s+=c
            e=m.NewIntVar(0,bl,''); m.Add(e>=c-(-(-bl//L))); m.Add(e>=bl//L-c); pex.append(e)
        m.AddLinearConstraint(s,lo-1,hi+1)
        m.Add(s>=lo).OnlyEnforceIf(ob.Not()); m.Add(s<=hi).OnlyEnforceIf(ob.Not())
        e=m.NewIntVar(0,T,''); m.Add(e>=s-hi); m.Add(e>=lo-s); sex.append(e)
    for w in range(1,T):
        for l in range(L):
            y=m.NewBoolVar(''); m.AddBoolOr([x[w,at[w,b],l].Not(),x[w-1,at[w-1,b],l].Not(),y]); stay.append(y)
m.Add(sum(pex)<=target)
# hint
for w in range(T):
    pos={tuple(sorted(H[w][l*k:(l+1)*k])):l for l in range(L)}
    for g in range(L):
        lh=pos[tuple(sorted(G[w][g]))]
        for l in range(L): m.AddHint(x[w,g,l],int(l==lh))
m.Minimize(1000*sum(offb)+30*sum(sex)+sum(stay))
s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=secs; s.parameters.num_workers=8
st=s.Solve(m)
if st not in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    print(json.dumps(dict(file=f,status=s.StatusName(st)))); sys.exit()
newW=[]
for w in range(T):
    row=[None]*L
    for g in range(L):
        for l in range(L):
            if s.Value(x[w,g,l]): row[l]=list(G[w][g])
    newW.append([p for g in row for p in g])
json.dump(newW,open(outf,'w'))
print(json.dumps(dict(file=f,status=s.StatusName(st),pattern=sum(s.Value(e) for e in pex),off=sum(s.Value(e) for e in offb),season=sum(s.Value(e) for e in sex),stay=sum(s.Value(e) for e in stay))))
