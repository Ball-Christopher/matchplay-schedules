"""Which (fixed bowlers f, fixed weeks F) can a physical involution have at 25 in nine weeks?
Projection onto the fixed bowlers; movers are anonymous. Physical groups follow the
involution, scoring need not. Relaxation: INFEASIBLE excludes the case.
uv run --with ortools python fixed_cases.py [f F [star|paw]]"""
import sys, itertools
from ortools.sat.python import cp_model
def model(f,F,prof,relax=False):
    M=cp_model.CpModel(); B=lambda:M.NewBoolVar('')
    X=range(f); n=(25-f)//2; O=(9-F)//2
    weeks=[('F',i) for i in range(F)]+[('M',i) for i in range(O)]
    cap=[2,3,4,4,4,4,4]
    fm_meet=[[] for _ in X]; ff={p:[] for p in itertools.combinations(X,2)}
    lo1=[[] for _ in X]; lo2=[[] for _ in X]
    ffm={p:[] for p in ff}; fmm=[[] for _ in X]  # misses
    sw=[]; S=[];D=[];P=[]
    for wk in weeks:
        inn=[[B() for g in range(7)] for x in X]
        mult=1 if wk[0]=='F' else 2
        for x in X: M.AddExactlyOne(inn[x])
        cn=[sum(inn[x][g] for x in X) for g in range(7)]
        swapped=[]
        for g in range(7):
            M.Add(cn[g]<=cap[g])
            s=M.NewIntVar(0,cap[g]//2,'')          # swap couples inside the group
            if mult==1:
                if g<2: M.Add(cn[g]+2*s==cap[g])
                else:
                    sp=B(); swapped.append(sp)     # group exchanged with another in this week
                    M.Add(cn[g]+2*s==cap[g]).OnlyEnforceIf(sp.Not())
                    M.Add(cn[g]==0).OnlyEnforceIf(sp); M.Add(s==0).OnlyEnforceIf(sp)
            else: M.Add(cn[g]+2*s<=cap[g])
            sw.append(mult*s)
            for x in X:
                m=M.NewIntVar(0,3,'')
                M.Add(m==cap[g]-cn[g]).OnlyEnforceIf(inn[x][g]); M.Add(m==0).OnlyEnforceIf(inn[x][g].Not())
                fm_meet[x].append(mult*m)
        if mult==1: h=M.NewIntVar(0,2,''); M.Add(sum(swapped)==2*h)
        tog={}
        for (x,y) in ff:
            for g in range(7):
                t=B(); M.AddBoolAnd(inn[x][g],inn[y][g]).OnlyEnforceIf(t); M.AddBoolOr(inn[x][g].Not(),inn[y][g].Not(),t)
                tog[x,y,g]=t; ff[x,y].append(mult*t)
        for side in range(mult):
            for x in X: lo1[x].append(inn[x][0])
            # trio: path?
            p=B(); P.append(p); e=[B() for x in X]; c=[B() for x in X]
            M.Add(sum(e)<=2);M.Add(sum(c)<=1)
            for x in X:
                M.Add(e[x]+c[x]==1).OnlyEnforceIf(p,inn[x][1]); M.Add(e[x]+c[x]==0).OnlyEnforceIf(p.Not()); M.Add(e[x]+c[x]<=inn[x][1])
                lo1[x].append(e[x]); 
                q=B(); M.Add(q==inn[x][1]-e[x]); lo2[x].append(q)
            M.Add(cn[1]-sum(e)<=1+3*(1-p)) ; miss(M,X,ff,ffm,fmm,e,e,1,None)
            for g in range(2,7):
                d=B(); D.append(d); a=[B() for x in X]; M.Add(sum(a)<=2*d)
                for x in X: M.Add(a[x]<=inn[x][g]); lo2[x].append(a[x])
                M.Add(cn[g]-sum(a)<=2+2*(1-d)); miss(M,X,ff,ffm,fmm,a,a,1,None)
                s=B(); S.append(s); M.Add(s+d<=1)
                if prof=='star':
                    l=[B() for x in X]; M.Add(sum(l)<=3*s); M.Add(cn[g]-sum(l)<=1+3*(1-s))
                    for x in X: M.Add(l[x]<=inn[x][g]); lo1[x].append(l[x])
                    miss(M,X,ff,ffm,fmm,l,l,2,None)
                else:
                    r=[B() for x in X]; t=[B() for x in X]
                    M.Add(sum(r)<=1*s); M.Add(sum(t)<=2*s); M.Add(cn[g]-sum(r)-sum(t)<=1+3*(1-s))
                    for x in X:
                        M.Add(r[x]+t[x]<=inn[x][g]); lo1[x].append(r[x]); lo2[x].append(t[x])
                    # leaf misses both mids; mid misses leaf
                    for x in X:
                        z=M.NewIntVar(0,2,''); M.Add(z==2-sum(t)).OnlyEnforceIf(r[x]); M.Add(z==0).OnlyEnforceIf(r[x].Not()); fmm[x].append(z)
                        z=B(); M.Add(z==1-sum(r)).OnlyEnforceIf(t[x]); M.Add(z==0).OnlyEnforceIf(t[x].Not()); fmm[x].append(z)
                    for (x,y) in ff:
                        for u,v in((x,y),(y,x)):
                            z=B(); M.AddBoolAnd(r[u],t[v]).OnlyEnforceIf(z); M.AddBoolOr(r[u].Not(),t[v].Not(),z); ffm[x,y].append(z)
    if relax: return M
    M.AddExactlyOne(S);M.AddExactlyOne(D);M.Add(sum(P)==(2 if prof=='star' else 3))
    for x in X:
        M.AddExactlyOne(lo1[x]);M.AddExactlyOne(lo2[x])
        h=M.NewIntVar(0,1,''); M.Add(sum(fmm[x])==2*h)
        M.Add(sum(fm_meet[x])==25-f+2*h)
    for p in ff: M.Add(sum(ff[p])==1+sum(ffm[p]))
    asw=M.NewIntVar(0,6,''); M.Add(sum(sw)==n+asw)
    amm=M.NewIntVar(0,3,''); M.Add(asw+2*amm+sum(sum(v) for v in ffm.values())+sum(sum(v) for v in fmm)==6)
    return M,asw
def miss(M,X,ff,ffm,fmm,a,b,k,_):
    # members of set a (total size k+1 incl. movers) mutually miss
    for x in X:
        z=M.NewIntVar(0,k,''); M.Add(z==k+1-sum(a)).OnlyEnforceIf(a[x]); M.Add(z==0).OnlyEnforceIf(a[x].Not()); fmm[x].append(z)
    for (x,y) in ff:
        z=M.NewBoolVar(''); M.AddBoolAnd(a[x],a[y]).OnlyEnforceIf(z); M.AddBoolOr(a[x].Not(),a[y].Not(),z); ffm[x,y].append(z)
if __name__=='__main__':
    A=sys.argv
    cs=[(int(A[1]),int(A[2]))] if len(A)>2 else [(f,F) for f in range(1,24,2) for F in range(1,10,2)]
    for f,F in cs:
        for prof in ([A[3]] if len(A)>3 else ['star','paw']):
            M,a=model(f,F,prof); s=cp_model.CpSolver(); s.parameters.num_workers=2; s.parameters.max_time_in_seconds=60
            st=s.Solve(M); print(f,F,prof,s.StatusName(st),round(s.WallTime(),1),flush=True)
