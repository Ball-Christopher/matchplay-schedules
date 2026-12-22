"""Second count of the seatings from the definition: labelled bowlers, every scored graph the symmetry keeps, a
direct count. Compares the number of labelled seatings with the orbits listed by seat.cpp. usage: seat_check.py f listfile [F]"""
import sys,itertools
from collections import Counter,defaultdict
from jobs import parse,PT
f=int(sys.argv[1]);np=f*(f-1)//2;pi={e:i for i,e in enumerate(itertools.combinations(range(f),2))}
def comps(fx,k):
    """scored graphs on the fixed bowlers fx and k swapped couples that the swap keeps: (couples of fixed bowlers scored, degrees, name)"""
    V=[('f',x)for x in fx]+[(c,s)for c in range(k)for s in(0,1)];sw=lambda v:v if v[0]=='f'else(v[0],1-v[1]);al=[frozenset(e)for e in itertools.combinations(V,2)];out={}
    for m in range(1,1<<len(al)):
        g={e for i,e in enumerate(al)if m>>i&1}
        if {frozenset(map(sw,e))for e in g}!=g:continue
        r={V[0]}
        for _ in V:r|={x for e in g if e&r for x in e}
        if len(r)<len(V):continue
        d=Counter(x for e in g for x in e);dd=tuple(sorted(d.values()));n=len(V)
        nm={2:'p',3:'t'if len(g)==3 else'h'}.get(n)or{3:'S'if dd[-1]==3 else'4',4:'P'if dd[0]==1 else'C',5:'D',6:'full'}[len(g)]
        em=sum(1<<pi[tuple(sorted(x[1]for x in e))]for e in g if all(x[0]=='f'for x in e))
        out[em,tuple(d['f',x]for x in fx),nm,tuple(sorted((x[1],tuple(sorted(y[1]for y in e-{x})))for e in g for x in e if x[0]=='f'and any(y[0]!='f'for y in e)))]=1
    return list(out)
C={(n,k):[] for n in range(5)for k in(0,1)}
def parts(left):
    if not left:yield[];return
    a,rest=left[0],left[1:]
    for n in range(0,4):
        for c in itertools.combinations(rest,n):
            b=(a,)+c;k=[0]if n==3 or n==2 else[0,1]
            for kk in k:
                if len(b)+2*kk<2:continue
                for p in parts([x for x in rest if x not in c]):yield[(b,kk)]+p
memo={};weeks=[]
def cm(b,k):
    if(b,k)not in memo:memo[b,k]=comps(b,k)
    return memo[b,k]
for p in parts(list(range(f))):
    for c in itertools.product(*[cm(b,k)for b,k in p]):
        n=Counter();em=0;lo=[0]*f
        for(b,k),(e,d,nm,_)in zip(p,c):
            em|=e;n[{'p':2,'t':3,'h':3}.get(nm,4)]+=1;n[nm]+=1
            for x,y in zip(b,d):lo[x]=y
        l1=sum(1<<i for i in range(f)if lo[i]==1);l2=sum(1<<i for i in range(f)if lo[i]==2)
        if n[3]%2==0 or n[3]>3:continue
        for sh,(P,T,Q)in enumerate([(1,1,8),(0,3,7),(3,1,7)]):
            if n[2]<=P and n[3]<=T and n[4]<=Q:weeks.append((em|l1<<np|l2<<(np+f),tuple(n[x]for x in'S4CPDpht'),sh))
def fit(n,odd):
    return any((1 if a==12 else 2 if a==15 else 0)==odd and all(n[i]<=x for i,x in enumerate([Counter(pp)[z]for z in'S4CPD']+[a,b,c]))for a,b,c,pp in PT)
by=defaultdict(Counter)
for q,n,sh in weeks:by[q][n,sh]+=1
full=(1<<np+2*f)-1;tot=0;F=int(sys.argv[3])if len(sys.argv)>3 else 3
if F==3:
    ks=sorted(by)
    for a in ks:
        for b in ks:
            if b<=a or a&b:continue
            c=full^a^b
            if c<=b or c not in by:continue
            for((n1,s1),x),((n2,s2),y),((n3,s3),z)in itertools.product(by[a].items(),by[b].items(),by[c].items()):
                o=[s for s in(s1,s2,s3)if s]
                if len(o)<2 and fit([i+j+k for i,j,k in zip(n1,n2,n3)],o[0]if o else 0):tot+=x*y*z
else:  # more weeks: count sets of weeks that share nothing and use up everything, lowest open item first
    low=defaultdict(list)
    for q in by:low[q&-q].append(q)
    lists={}
    def rec(left,k,n,odd):
        if not left:return int(k==0)
        if not k:return 0
        t=0
        for q in low[left&-left]:
            if q&~left:continue
            for(m,sh),x in by[q].items():
                if sh and odd:continue
                n2=[i+j for i,j in zip(n,m)]
                if fit(n2,sh or odd):t+=x*rec(left^q,k-1,n2,sh or odd)
        return t
    tot=rec(full,F,[0]*8,0)
lab=set()
ED=[(0,1),(0,2),(1,2),(0,3),(1,3),(2,3)]
def norm(wk,p):
    r=[]
    for sh,cs in wk:
        q=[]
        for t,v,g in cs:
            w=[p[x]for x in v]
            if t=='Q':q.append((t,tuple(sorted(w)),tuple(sorted(tuple(sorted((w[a],w[b])))for i,(a,b)in enumerate(ED)if g>>i&1))))
            elif t=='T':q.append((t,tuple(sorted(w)),w[g]if g>=0 else-1))
            elif t=='R'and 3<=g<=6:q.append((t,tuple(w),(g-3)//2) if (g-3)%2==0 else(t,tuple(w[::-1]),(g-3)//2))
            elif t=='R':q.append((t,tuple(sorted(w)),10+g))
            else:q.append((t,tuple(sorted(w)),g))
        r.append((sh,tuple(sorted(q))))
    return tuple(sorted(r))
for l in open(sys.argv[2]):
    wk=parse(l.strip())
    for p in itertools.permutations(range(f)):lab.add(norm(wk,p))
print(f,'fixed bowlers, '+str(F)+' fixed weeks: labelled seatings counted directly',tot,', from the list of',sum(1 for _ in open(sys.argv[2])),'orbits',len(lab))
