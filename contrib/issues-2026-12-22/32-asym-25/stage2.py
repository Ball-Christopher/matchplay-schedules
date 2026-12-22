"""Stage 2: fixed bowlers pinned (stage1.py), movers named. Exact meetings 1+E for every couple with a
fixed bowler, every swapped couple and every E couple; scoring places: each path edge inside a trio,
star triangle / paw r,s,t inside a foursome, diamond couple in another foursome.
full=True adds every couple: then a solution IS a 300 draw with this physical involution.
stage2.py f F secs [full] [-v]"""
import sys,itertools
from collections import Counter
try: from ortools.sat.python import cp_model
except ImportError: pass
from surplus import cases
from surplus import place
from stage1 import arrange
def decomps(E):
    """all readings of E: list of (foursome sets for star/paw, diamond couple, path edges)"""
    E=[tuple(e)for e in E];out=set()
    for i in range(6):
        ab=E[i];R=E[:i]+E[i+1:]
        for j,k in itertools.combinations(range(5),2):
            pa=[R[j],R[k]];T=[R[z]for z in range(5)if z not in(j,k)]
            v={x for e in T for x in e}
            if len(v)==3 and len(set(T))==3 and len(set(pa[0]+pa[1])|v)==7:out.add((tuple(sorted(v)),ab,tuple(sorted(pa))))
        for tr in itertools.combinations(range(5),3):
            pa=[R[z]for z in tr];T=[R[z]for z in range(5)if z not in tr]
            c=set(T[0])&set(T[1])
            if len(c)!=1:continue
            r=min(c);st=(set(T[0])|set(T[1]))-c
            if len({r}|{x for e in pa for x in e})==7 and not st&set(ab):out.add((tuple(sorted({r}|st)),ab,tuple(sorted(pa))))
    return sorted(out)
def build(f,F,E,arr,full=False,upto=0):
    # upto: also every couple among bowlers below this number (control_surplus.py)
    M=cp_model.CpModel();B=lambda:M.NewBoolVar('')
    O=(9-F)//2;cap=[2,3,4,4,4,4,4];sg=lambda p:p if p<f else f+((p-f)^1)
    mult=Counter(E);deg=[sum(v in e for e in E)for v in range(25)]
    def orb(a,b):
        x=(min(a,b),max(a,b));c,d=sg(a),sg(b);y=(min(c,d),max(c,d));return min(x,y),x==y
    T,Fa=M.NewConstant(1),M.NewConstant(0)
    def AND(l):
        l=[v for v in l if v is not T]
        if any(v is Fa for v in l):return Fa
        if not l:return T
        if len(l)==1:return l[0]
        t=B();M.AddBoolOr([v.Not()for v in l]+[t])
        for v in l:M.AddImplication(t,v)
        return t
    wk=[];k2=[[]for _ in range(25)];k3=[[]for _ in range(25)];meets={}
    want=[(a,b)for a in range(25)for b in range(a+1,25)if full or b<upto or a<f or orb(a,b)[1]or mult[orb(a,b)[0]]]
    H=[]
    for w in range(F+O):
        fix=w<F;I=[None]*25
        if fix:pr,tr,qs=arr[0][w]
        else:pr,(tr,qs)=(),arr[1][w-F]
        pos={v:0 for v in pr};pos.update({v:1 for v in tr})
        g=2
        for q in qs:
            for v in q:pos[v]=g
            g+=1
        for v in range(f):
            if v not in pos:pos[v]=g;g+=1
        assert g<=7
        for v in range(f):I[v]=[T if pos[v]==j else Fa for j in range(7)]
        for p in range(f,25):I[p]=[B()for j in range(7)]
        wk.append(I)
        for p in range(f,25):M.AddExactlyOne(I[p])
        for j in range(7):M.Add(sum(I[p][j]for p in range(f,25))==cap[j]-sum(pos[v]==j for v in range(f)))
        if fix:
            x={}
            ex=[j for j in range(g,7)]          # all-mover foursomes; exchanged ones first in twos
            for j in range(0,g):
                for p in range(f,25,2):M.Add(I[p][j]==I[p+1][j])
            prev=None
            for i in range(0,len(ex)-1,2):
                z=B();a,b=ex[i],ex[i+1]
                if prev is not None:M.AddImplication(z,prev)
                prev=z
                for p in range(f,25):
                    M.Add(I[p][a]==I[sg(p)][b]).OnlyEnforceIf(z)
                    for j in(a,b):M.Add(I[p][j]==I[sg(p)][j]).OnlyEnforceIf(z.Not())
            if len(ex)%2:
                for p in range(f,25,2):M.Add(I[p][ex[-1]]==I[p+1][ex[-1]])
        for(a,b)in want:
            o,s=orb(a,b)
            if fix and(a,b)!=o:continue
            for j in range(7):
                v=AND([I[a][j],I[b][j]])
                if v is not Fa:meets.setdefault(o,[]).append((2 if s and not fix else 1)*v)
        for p in range(25):
            for q in((p,)if fix else(p,sg(p))):k2[p].append(I[q][0]);k3[p].append(I[q][1])
    for a,b in want:
        o,s=orb(a,b)
        if o==(a,b):M.Add(sum(meets.get(o,[]))==1+mult[o])
    for p in range(25):M.Add(2*sum(k2[p])+sum(k3[p])==3-deg[p]);M.Add(sum(k2[p])<=1);M.Add(sum(k2[p])+sum(k3[p])<=2)
    # scoring places, on real weeks (both sides of moved orbits)
    def inside(vs,js):
        out=[]
        for w in range(F+O):
            for side in((0,)if w<F else(0,1)):
                for j in js:out.append(((w,side,j),AND([wk[w][sg(v)if side else v][j]for v in vs])))
        return out
    ds=[]
    for S,ab,pa in decomps(E):
        d=B();ds.append(d)
        for e in set(pa):M.AddBoolOr([v for _,v in inside(e,[1])]+[d.Not()])
        c=dict(inside(S,range(2,7)));u=dict(inside(ab,range(2,7)))
        cs={k:B()for k in c};us={k:B()for k in u}
        M.AddBoolOr(list(cs.values())+[d.Not()]);M.AddBoolOr(list(us.values())+[d.Not()])
        for k in c:M.AddImplication(cs[k],c[k]);M.AddImplication(us[k],u[k]);M.AddBoolOr(cs[k].Not(),us[k].Not())
    M.AddBoolOr(ds)
    return M,wk
def run(f,F,E,arr,secs,full=False,workers=2):
    M,wk=build(f,F,E,arr,full);S=cp_model.CpSolver();S.parameters.num_workers=workers;S.parameters.max_time_in_seconds=secs
    st=S.Solve(M);r=None
    if st in(2,4):r=[('F'if w<F else'M',[[p for p in range(25)if S.Value(I[p][g])]for g in range(7)])for w,I in enumerate(wk)]
    return S.StatusName(st),r,S.WallTime()
if __name__=='__main__':
    f,F=int(sys.argv[1]),int(sys.argv[2]);secs=float(sys.argv[3]);full='full'in sys.argv;C=Counter()
    for i,c in enumerate(cases()):
        E=place(f,c)
        if E is None:continue
        for k,arr in enumerate(arrange(f,F,E)):
            st,r,t=run(f,F,E,arr,secs,full);C[st]+=1;print(f,F,i,k,c,st,round(t,1),flush=True)
            if r and'-v'in sys.argv:print(arr,*r,sep='\n')
    print('SUMMARY',f,F,dict(C),flush=True)
