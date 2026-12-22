"""Which (fixed bowlers f, fixed weeks F) can a symmetry of order two have? Derived again, without using issue 34.
All connected scored graphs on 2-4 bowlers and all their symmetries of order one or two are generated here; the rest is
counting, as an integer program per (f, F). A swapped couple is one unit. usage: uv run -q --with ortools python cases.py"""
import itertools
from collections import Counter
from ortools.sat.python import cp_model
def graphs(n):
    al=list(itertools.combinations(range(n),2))
    for m in range(1<<len(al)):
        g=[e for i,e in enumerate(al) if m>>i&1];r={0}
        for _ in range(3):r|={x for e in g if set(e)&r for x in e}
        if len(r)==n:yield g
KIND={(2,1):'pair',(3,2):'path3',(3,3):'tri',(4,6):'full',(4,5):'diamond'}
def kind(n,g):
    d=sorted(Counter(x for e in g for x in e).values())
    return KIND.get((n,len(g))) or {(1,1,1,3):'star',(1,1,2,2):'path4',(2,2,2,2):'cycle',(1,2,2,3):'paw'}[tuple(d)]
types=set()   # invariant components: size, kind, fixed bowlers, their low nights, couples, inner edges, fixed-fixed edges, fixed-couple meetings, couples' low nights
moved=set()   # components in a moved week: size, kind, does a fixed bowler sit in it
for n in(2,3,4):
    for g in graphs(n):
        gs={frozenset(e)for e in g};dg=Counter(x for e in g for x in e)
        for p in itertools.permutations(range(n)):
            if any(p[p[i]]!=i for i in range(n)) or {frozenset(p[x]for x in e)for e in gs}!=gs:continue
            fx=[i for i in range(n)if p[i]==i];mv=[i for i in range(n)if p[i]>i]
            types.add((n,kind(n,g),len(fx),sum(dg[v]==1 for v in fx),sum(dg[v]==2 for v in fx),len(mv),sum(frozenset((i,p[i]))in gs for i in mv),
              sum(1 for e in g if all(p[x]==x for x in e)),sum(1 for v in fx for c in mv if frozenset((v,c))in gs),sum(dg[c]==1 for c in mv),sum(dg[c]==2 for c in mv)))
        for v in[None]+[x for x in range(n) if dg[x]==3]:moved.add((n,kind(n,g),v is not None,sum(dg[x]==1 for x in range(n)),sum(dg[x]==2 for x in range(n))))
types=sorted(types);moved=sorted(moved)
print(len(types),'kinds of component that a symmetry can keep')
def feasible(f,F,skip=()):
    m=cp_model.CpModel();s=(37-f)//2;O=(13-F)//2;K=['path3','tri','star','path4','cycle','paw','diamond','full','pair'];tot={k:[]for k in K}
    A=[m.new_bool_var('')for _ in range(F)];B=[m.new_bool_var('')for _ in range(F)];m.add(sum(A)+sum(B)<=1)     # the odd week: (0,3,7) or (3,1,7); a moved one would come twice
    I=[[m.new_int_var(0,9,'')for _ in types]for _ in range(F)];one=[];two=[]
    for w in range(F):
        tw={(n,k,a,b):m.new_int_var(0,4,'')for n,k,v,a,b in moved if not v}                    # swapped components: movers only
        for n in(2,3,4):
            want={2:1-A[w]+2*B[w],3:1+2*A[w],4:8-A[w]-B[w]}[n]
            m.add(sum(I[w][i]for i,t in enumerate(types)if t[0]==n)+2*sum(x for y,x in tw.items()if y[0]==n)==want)
        m.add(sum(t[2]*I[w][i]for i,t in enumerate(types))==f)
        m.add(sum(t[5]*I[w][i]for i,t in enumerate(types))+sum(y[0]*x for y,x in tw.items())==s)
        for i,t in enumerate(types):tot[t[1]].append(I[w][i])
        for y,x in tw.items():tot[y[1]].append(2*x);one.append(y[2]*x);two.append(y[3]*x)
    S=lambda j:sum(t[j]*I[w][i]for w in range(F)for i,t in enumerate(types))
    if'own'not in skip or 1:
        m.add(S(3)==f);m.add(S(4)==f)              # low nights of fixed bowlers are in fixed weeks, one of each
    m.add(S(6)==s)                                 # every couple plays its own match once, in a fixed week
    m.add(S(7)==f*(f-1)//2)                        # fixed bowlers meet in fixed weeks
    m.add(S(8)+3*O*f==f*s)                          # fixed bowler x couple: once, in a kept component or with one mate in a moved week
    for w in range(O):
        q={y:m.new_int_var(0,9,'')for y in moved}
        for n,k in((2,1),(3,1),(4,8)):m.add(sum(x for y,x in q.items()if y[0]==n)==k)
        m.add(sum(x for y,x in q.items()if y[2])==f)
        for y,x in q.items():tot[y[1]].append(2*x);one.append(y[3]*x);two.append(y[4]*x)
    m.add(S(9)+sum(one)==s);m.add(S(10)+sum(two)==s)
    o=cp_model.CpSolver();o.parameters.num_workers=2;o.parameters.max_time_in_seconds=60
    return o.status_name(o.solve(m))
if __name__=='__main__':
    keep=[];und=[]
    for f in range(0,37):
        for F in range(0,14):
            if(37-f)%2 or(13-F)%2:continue
            r=feasible(f,F)
            if r not in('INFEASIBLE',):keep.append((f,F));print(f,F,r,flush=True)
    print('left by counting:',keep)
