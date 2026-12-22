"""24 bowlers, patterns 7+7+5+4: pattern 1 is the seven-week packing with perfect lanes; the other three are unknown, all kept by
a subgroup S of its automorphisms. SAT (cadical). usage: sat24.py SUBGROUP_INDEX seconds [list]"""
import sys,json,time,itertools,random
from itertools import combinations
sys.path.insert(0,'src'); from aut7 import auts,D
d=D[2]; W=[[tuple(sorted(x-1 for x in g)) for g in w] for w in d['fours']]
R,wk,B=auts(d['fours'])
def weekmap(a):
    m=[]
    for w in W:
        s={wk[frozenset(a[x] for x in g)] for g in w}
        if len(s)>1:return None
        m.append(s.pop())
    return tuple(m)
G=[tuple(a) for a in R if weekmap(a)]; mul=lambda a,b:tuple(a[x] for x in b)
def gen(gs):
    e=tuple(range(24)); H={e}; fr=[e]
    while fr:
        n=[]
        for h in fr:
            for g in gs:
                x=mul(g,h)
                if x not in H:H.add(x);n.append(x)
        fr=n
    return frozenset(H)
subs=set()
for a in G: subs.add(gen([a]))
random.seed(1)
for _ in range(1500): subs.add(gen(random.sample(G,2)))
inv=lambda a:tuple(sorted(range(24),key=lambda i:a[i]))
cls=[]
for H in sorted(subs,key=lambda h:(len(h),sorted(h))):
    if any(frozenset(mul(mul(g,h),inv(g)) for h in H)==K for K in cls if len(K)==len(H) for g in G): continue
    cls.append(H)
def orbs(H,S,f):
    s=set();o=[]
    for x in S:
        if x not in s:
            q={f(h,x) for h in H}; s|=q;o.append(sorted(q))
    return o
fp=lambda h,x:h[x]; fq=lambda h,q:tuple(sorted(h[x] for x in q))
if len(sys.argv)>3 or __name__!='__main__':
    print('automorphisms',len(G))
    for i,H in enumerate(cls):
        print(i,'order',len(H),'point orbits',[len(o) for o in orbs(H,range(24),fp)],'weeks of the packing',[len(o) for o in orbs(H,range(7),lambda h,w:weekmap(h)[w])])
    sys.exit()
from pysat.solvers import Cadical153
from pysat.card import CardEnc,EncType
H=cls[int(sys.argv[1])]; sec=float(sys.argv[2]); HL=sorted(H)
# possible week orbits: stabiliser K (up to conjugacy in H) ; the week is a union of K-orbits of foursomes
sub={K for K in (gen([a]) for a in H)}|{H}
for a,b in combinations(HL,2): sub.add(gen([a,b]))
Kc=[]
for K in sorted(sub,key=lambda k:-len(k)):
    if not any(frozenset(mul(mul(g,h),inv(g)) for h in K)==L for L in Kc if len(L)==len(K) for g in H): Kc.append(K)
sizes=[len(H)//len(K) for K in Kc]
quads=list(combinations(range(24),4)); pairs=list(combinations(range(24),2))
po=orbs(H,pairs,fq); pid={p:i for i,o in enumerate(po) for p in o}
Acov=set(pid[p] for w in W for g in w for p in combinations(g,2))
units={}
def unitlist(k):
    K=Kc[k]
    if k in units:return units[k]
    cosr=[];seen=set()
    for h in HL:
        c=frozenset(mul(h,x) for x in K)
        if c not in seen: seen.add(c);cosr.append(h)
    U=[]
    for o in orbs(K,quads,fq):
        pts=[x for q in o for x in q]
        if len(pts)!=len(set(pts)):continue
        # all pairs over all images must be distinct
        ps=[fq(h,p) for h in cosr for q in o for p in combinations(q,2)]
        if len(ps)!=len(set(ps)):continue
        U.append((o,sorted({pid[p] for p in ps}),pts))
    units[k]=U; return U
def parts(n,mx=0):
    if n==0: yield []
    for i in range(mx,len(sizes)):
        if sizes[i]<=n:
            for r in parts(n-sizes[i],i): yield [i]+r
from itertools import product
def solve(st,tl):
    nv=[0]; cl=[]
    def new(): nv[0]+=1; return nv[0]
    def exactly(l,one=True):
        if one: cl.append(l)
        if len(l)>1:
            e=CardEnc.atmost(l,1,top_id=nv[0],encoding=EncType.seqcounter if len(l)>6 else EncType.pairwise); nv[0]=max(nv[0],e.nv); cl.extend(e.clauses)
    Y=[];X=[]
    for ks in st:
        cov=[[] for _ in po]; xs=[]
        for k in ks:
            at=[[] for _ in range(24)]; x=[]
            for o,ps,pts in unitlist(k):
                v=new(); x.append((v,o))
                for p in ps: cov[p].append(v)
                for p in pts: at[p].append(v)
            for p in range(24):
                if not at[p]:return None
                exactly(at[p])
            xs.append((k,x))
        y=[]
        for i in range(len(po)):
            v=new(); y.append(v); exactly([-v]+cov[i]) if cov[i] else cl.append([-v])
            for c in cov[i]: cl.append([-c,v])
        Y.append(y); X.append(xs)
    for i in range(len(po)):
        a,b,c=(y[i] for y in Y)
        if i in Acov: cl+= [[a,b],[a,c],[b,c],[-a,-b,-c]]
        else: cl+=[[a],[b],[c]]
    import multiprocessing as mp; cx=mp.get_context("fork"); Process,Queue=cx.Process,cx.Queue
    def run(q):
        s=Cadical153(bootstrap_with=cl); r=s.solve(); q.put((r,s.get_model() if r else None))
    q=Queue();p=Process(target=run,args=(q,));p.start()
    try: r,m=q.get(timeout=tl)
    except Exception: p.terminate();p.join();return 'time',len(cl)
    p.join()
    if not r:return 'none',len(cl)
    m=set(x for x in m if x>0); out=[]
    for xs in X:
        pat=[]
        for k,x in xs:
            w=[q for v,o in x if v in m for q in o]; K=Kc[k]; seen=set()
            for h in HL:
                im=tuple(sorted(fq(h,q) for q in w))
                if im not in seen: seen.add(im);pat.append(im)
        out.append(pat)
    return 'FOUND',out
print('group',sys.argv[1],'order',len(H),'week stabiliser orders',[len(k) for k in Kc],flush=True)
cases=[(a,b,c) for a in parts(4) for b in parts(5) for c in parts(7)]
print('cases',len(cases),flush=True); t0=time.time()
from collections import Counter
C=Counter()
for n,(p4,p5,p7) in enumerate(cases):
    if time.time()-t0>sec: print('stopped after',n,'cases');break
    r=solve((p7,p5,p4),sec/ max(1,min(len(cases),12)))
    C[r[0] if r else 'none']+=1
    if r and r[0]!='none': print([len(H)//len(Kc[k]) for k in p7],[len(H)//len(Kc[k]) for k in p5],[len(H)//len(Kc[k]) for k in p4],r[0],flush=True)
    if r and r[0]=='FOUND': open(f'v24_7754_g{sys.argv[1]}_{n}.txt','w').write(repr([[list(map(list,w)) for w in W]]+r[1]))
print(dict(C))
