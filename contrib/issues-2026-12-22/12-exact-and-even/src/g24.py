"""24 bowlers, four patterns, groups AND lanes together, every pattern kept by a group G acting on bowlers and lane pairs.
CP-SAT: every couple 3 times and at most once a pattern, season lanes exact, total visits off within patterns <= CAP.
usage: g24.py GROUP LENGTHS CAP SECONDS_PER_CASE TOTAL_SECONDS SEED    e.g. g24.py A4 7,7,5,4 60 60 600 1"""
import sys,time,random
from itertools import combinations,permutations,product
from collections import Counter
from ortools.sat.python import cp_model
name,lens,cap,per,tot,seed=sys.argv[1],[int(x) for x in sys.argv[2].split(',')],int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6])
random.seed(seed); L=6
mul=lambda a,b:tuple(a[x] for x in b)
def gen(gs,n):
    e=tuple(range(n)); H={e}; fr=[e]
    while fr:
        m=[]
        for h in fr:
            for g in gs:
                x=mul(g,h)
                if x not in H:H.add(x);m.append(x)
        fr=m
    return sorted(H)
# abstract group as permutations, lanes = action, bowlers = copies of coset actions
def coset_action(E,K):
    cs=[];idx={}
    for g in E:
        c=frozenset(mul(g,k) for k in K)
        if c not in idx: idx[c]=len(cs);cs.append(c)
    return {g:tuple(idx[frozenset(mul(g,x) for x in c)] for c in cs) for g in E}
if name[:2] in('A4','S4'):
    E=gen([(1,2,0,3),(1,0,3,2)] if name[:2]=='A4' else [(1,2,3,0),(1,0,2,3)],4)
    if name[:2]=='A4': LK=[[(0,1,2,3),(1,0,3,2)]]
    else: LK=[gen([(1,0,2,3),(0,1,3,2)],4)]
elif name[:2]=='V4':
    E=gen([(1,0,3,2),(2,3,0,1)],4); LK=[[E[0],g] for g in E if g!=E[0]]
elif name[:2]=='S3':
    E=gen([(1,2,0),(1,0,2)],3); t=(1,0,2); LK=[[E[0],t],[E[0],t]]
elif name[:2]=='C3':
    E=gen([(1,2,0)],3); LK=[[E[0]],[E[0]]]
elif name[:2]=='C2':
    E=gen([(1,0)],2); f=int(name[2:] or 2); LK=[E]*f+[[E[0]]]*((6-f)//2)
e=E[0]; n=len(E); e=tuple(range(len(E[0])))
la=[coset_action(E,K) for K in LK]; sz=[len(a[e]) for a in la]; assert sum(sz)==L
lane={g:tuple(sum(sz[:i])+x for i,a in enumerate(la) for x in a[g]) for g in E}
reg=coset_action(E,[e]); copies=24//n; pt={g:tuple(n*i+x for i in range(copies) for x in reg[g]) for g in E}
inv={g:next(h for h in E if mul(g,h)==e) for g in E}
fq=lambda g,q:tuple(sorted(pt[g][x] for x in q))
subs={tuple(gen([g],len(e))) for g in E}|{tuple(sorted(E))}
for a,b in combinations(E,2): subs.add(tuple(gen([a,b],len(e))))
Kc=[]
for K in sorted(subs,key=lambda k:(-len(k),k)):
    if not any(sorted(mul(mul(g,h),inv[g]) for h in K)==sorted(M) for M in Kc if len(M)==len(K) for g in E): Kc.append(K)
quads=list(combinations(range(24),4)); pairs=list(combinations(range(24),2)); pid={};po=[]
for p in pairs:
    if p not in pid:
        o={fq(g,p) for g in E}
        for x in o: pid[x]=len(po)
        po.append(len(o))
reps=[n*i for i in range(copies)]
units={}
def unitlist(K):
    if K in units:return units[K]
    cosr=[];seen=set()
    for h in E:
        c=frozenset(mul(h,k) for k in K)
        if c not in seen: seen.add(c);cosr.append(h)
    U=[];ls=[];s=set()
    for l in range(L):
        if l not in s: s|={lane[k][l] for k in K};ls.append(l)
    for l in ls:
        st=[k for k in K if lane[k][l]==l]
        for q in quads:
            if any(fq(k,q)!=q for k in st):continue
            cells={(lane[k][l],fq(k,q)) for k in K}; pts=[x for c in cells for x in c[1]]
            if len(set(pts))<len(pts):continue
            allc=[(lane[h][a],fq(h,b)) for h in cosr for a,b in cells]
            pc=Counter(pid[p] for a,b in allc for p in combinations(b,2))
            if any(v>po[p] for p,v in pc.items()):continue
            assert all(v%po[p]==0 for p,v in pc.items())
            cnt=Counter((r,a) for a,b in allc for r in reps if r in b)
            U.append((l,cells,[c[0] for c in cells],pts,list(pc),cnt))
    units[K]=(U,cosr);return units[K]
sizes=[n//len(K) for K in Kc]
def parts(m,mx=0):
    if m==0: yield []
    for i in range(mx,len(sizes)):
        if sizes[i]<=m:
            for r in parts(m-sizes[i],i): yield [i]+r
print(name,'order',n,'lane orbits',sz,'week stabilisers',[len(K) for K in Kc],'pair classes',len(po),'options',[len(unitlist(K)[0]) for K in Kc],flush=True)
def solve(case,tl):
    m=cp_model.CpModel(); tcov=[[] for _ in po]; tcnt={(r,l):[] for r in reps for l in range(L)}; ex=[]; X=[]
    for b,ks in zip(lens,case):
        cov=[[] for _ in po]; cnt={k:[] for k in tcnt}; xs=[]
        for k in ks:
            U,cosr=unitlist(Kc[k]); at=[[] for _ in range(24)]; al=[[] for _ in range(L)]; v=[m.NewBoolVar('') for _ in U]
            for x,(l,cells,ln,pts,ps,c) in zip(v,U):
                for p in pts: at[p].append(x)
                for a in ln: al[a].append(x)
                for p in ps: cov[p].append(x)
                for q,z in c.items(): cnt[q].append((x,z))
            if any(not a for a in at+al): return None,None
            for a in at+al: m.AddExactlyOne(a)
            xs.append((k,v))
        X.append(xs)
        for i,c in enumerate(cov):
            if c: m.AddAtMostOne(c)
            tcov[i]+=c
        lo,hi=b//L,-(-b//L)
        for q,c in cnt.items():
            t=sum(z*x for x,z in c); s=m.NewIntVar(0,4,''); m.Add(t<=hi+s); m.Add(t>=lo-s); ex.append(s); tcnt[q].append(t)
    for c in tcov: m.Add(sum(c)==3)
    for q,c in tcnt.items(): m.Add(sum(c)>=3); m.Add(sum(c)<=4)
    m.Add(n*sum(ex)<=cap); 
    s=cp_model.CpSolver(); s.parameters.num_workers=1; s.parameters.max_time_in_seconds=tl; s.parameters.random_seed=seed
    r=s.Solve(m)
    if r in(cp_model.OPTIMAL,cp_model.FEASIBLE):
        W=[]
        for xs in X:
            for k,v in xs:
                U,cosr=unitlist(Kc[k]); base=[None]*L
                for x,u in zip(v,U):
                    if s.Value(x):
                        for a,b in u[1]: base[a]=b
                for h in cosr:
                    w=[None]*L
                    for a in range(L): w[lane[h][a]]=fq(h,base[a])
                    W.append([x+1 for g in w for x in g])
        return 'FOUND',(n*sum(s.Value(z) for z in ex),W)
    return ('none' if r==cp_model.INFEASIBLE else 'time'),None
P=[list(parts(b)) for b in lens]; cases=[]
for c in product(*P):
    if all(lens[i]!=lens[i+1] or c[i]<=c[i+1] for i in range(len(lens)-1)): cases.append(c)
    if len(cases)>200000:break
random.shuffle(cases); print('cases',len(cases),flush=True); C=Counter(); t0=time.time(); slow=[]
for i,c in enumerate(cases):
    if time.time()-t0>tot: break
    r,o=solve(c,per); C[r]+=1
    if r=='time': slow.append([[sizes[k] for k in x] for x in c])
    if r=='FOUND':
        print('FOUND off',o[0],[[sizes[k] for k in x] for x in c],flush=True); open(f'g24_{name}_{o[0]}_{seed}_{i}.txt','w').write('\n'.join(' '.join(map(str,w)) for w in o[1])+'\n'+'# '+sys.argv[2]+'\n')
print('done',sum(C.values()),'of',len(cases),dict(C)); print('undecided',slow[:12])
