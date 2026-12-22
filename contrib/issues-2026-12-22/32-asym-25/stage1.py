"""Every arrangement of the fixed bowlers over the fixed weeks and the moved week orbits, for a given
surplus graph E. Exact counting; movers anonymous. Up to order of weeks and symmetries fixing E.
stage1.py f F  -> counts per case"""
import sys,itertools
from collections import Counter
from surplus import cases
from surplus import place
def fixed_opts(f):
    """(pair or (), trio (3 or 1), foursome parts of size 4 or 2)"""
    X=range(f);out=[]
    def fours(rem):
        if not rem:yield();return
        a=rem[0]
        for k in(1,3):
            for c in itertools.combinations(rem[1:],k):
                r=[v for v in rem[1:]if v not in c]
                for z in fours(r):yield((a,)+c,)+z
    for p in[()]+list(itertools.combinations(X,2)):
        r1=[x for x in X if x not in p]
        for k in(1,3):
            for t in itertools.combinations(r1,k):
                r2=[x for x in r1 if x not in t]
                for q in fours(r2):
                    if len(q)>5:continue
                    rc=(25-f)//2-(not p)-(k==1)-sum((4-len(g))//2 for g in q)
                    # remaining foursomes: 5-len(q), all movers -> 2 couples each
                    if rc==2*(5-len(q)):out.append((p,t,q))
    return out
def moved_opts(f,edges,dg):
    """partitions of fixed bowlers in a moved week: list of (trio part or (), foursome parts of size>=2) using surplus couples"""
    X=range(f);Es=set(edges);out=[]
    cl=[c for k in(2,3)for c in itertools.combinations(X,k)if all(e in Es for e in itertools.combinations(c,2))]
    def rec(i,used,sel):
        yield tuple(sel)
        for j in range(i,len(cl)):
            if not used&set(cl[j]):yield from rec(j+1,used|set(cl[j]),sel+[cl[j]])
    for s in rec(0,set(),[]):
        for t in[None]+[c for c in s if len(c)==2 and dg[c[0]]==dg[c[1]]==1]:
            q=tuple(c for c in s if c!=t);n=f-sum(map(len,s))+len(q)
            if n<=5:out.append((t or(),q))
    return out
def arrange(f,F,E):
    O=(9-F)//2;c=Counter(E);dg=[sum(v in e for e in E)for v in range(25)]
    ffE=[e for e in c if e[1]<f];efm=[sum(1 for e in E if v==e[0] and e[1]>=f)for v in range(f)]
    need={e:1+c.get(e,0)for e in itertools.combinations(range(f),2)}
    mo=moved_opts(f,ffE,dg);fo=fixed_opts(f)
    fv=[]
    for p,t,q in fo:
        cnt=[e for g in(p,t)+q for e in itertools.combinations(g,2)]
        mv=[0]*f
        if len(t)==1:mv[t[0]]=2
        for g in q:
            if len(g)==2:mv[g[0]]=mv[g[1]]=2
        fv.append((cnt,mv,p,t))
    au=[s for s in itertools.permutations(range(f))if Counter(tuple(sorted((s[a]if a<f else a,s[b]if b<f else b)))for a,b in E)==c]if f<=7 else[tuple(range(f))]
    res=set();
    for ms in itertools.combinations_with_replacement(mo,O):
        left=dict(need);ok=True;mvr=[0]*f;C=[0]*f
        for t,q in ms:
            comp=[1]*f
            for g in((t,)if t else())+q:
                for e in itertools.combinations(g,2):left[e]-=2
                for v in g:comp[v]=len(g)
            for v in range(f):mvr[v]+=2*((3 if v in t else 4)-comp[v])
            for v in t:C[v]+=2
        if min(left.values(),default=0)<0:continue
        def rec(i,k,left,mv,A,C,sel):
            if k==F:
                if any(left.values()):return
                if all(mv[v]==25-f+efm[v]and 2*A[v]+C[v]==3-dg[v]and A[v]<=1 for v in range(f)):
                    best=min((tuple(sorted((tuple(sorted(s[v]for v in p)),tuple(sorted(s[v]for v in t)),tuple(sorted(tuple(sorted(s[v]for v in g))for g in q)))for p,t,q in sel)),
                      tuple(sorted((tuple(sorted(s[v]for v in t)),tuple(sorted(tuple(sorted(s[v]for v in g))for g in q)))for t,q in ms)))for s in au)
                    res.add(best)
                return
            for j in range(i,len(fv)):
                cnt,m,p,t=fv[j]
                if any(left[e]<1 for e in cnt):continue
                l=dict(left)
                for e in cnt:l[e]-=1
                A2=A[:];C2=C[:]
                for v in p:A2[v]+=1
                for v in t:C2[v]+=1
                if any(2*A2[v]+C2[v]>3-dg[v]for v in range(f)):continue
                m2=[mv[v]+m[v]for v in range(f)]
                if any(m2[v]>25-f+efm[v]for v in range(f)):continue
                rec(j,k+1,l,m2,A2,C2,sel+[fo[j]])
        rec(0,0,left,mvr,[0]*f,C,[])
    return sorted(res)
if __name__=='__main__':
    todo=[(int(sys.argv[1]),int(sys.argv[2]))]if len(sys.argv)>2 else[(f,F)for f in range(1,14,2)for F in(1,3,5,7,9)]
    cs=cases()
    for f,F in todo:
        n=0;k=0
        for i,c in enumerate(cs):
            E=place(f,c)
            if E is None:continue
            r=arrange(f,F,E);n+=len(r);k+=bool(r)
            if r and '-v'in sys.argv:print(i,c,len(r),r[:2])
        print(f,F,'surplus cases alive',k,'arrangements',n,flush=True)
