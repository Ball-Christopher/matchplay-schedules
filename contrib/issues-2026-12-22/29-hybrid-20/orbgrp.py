"""General group version. Group given by generators (point perm, week perm); same root-branch exact cover as rscan.
run_group(v,mix,gens,tl,seed,log) -> (status, weeks). Normaliser moves are found among candidate relabellings."""
import itertools, os, subprocess, collections, math, json, random
def closure(gens):
    e=(tuple(range(len(gens[0][0]))),tuple(range(len(gens[0][1]))));S={e};fr=[e]
    while fr:
        nf=[]
        for p,w in fr:
            for a,b in gens:
                n=(tuple(a[x] for x in p),tuple(b[x] for x in w))
                if n not in S:S.add(n);nf.append(n)
        fr=nf
    return sorted(S)
def model(v,mix,G):
    R=sum(mix);sizes=[s for s,a in zip((2,3,4),mix) if a]
    wrep=sorted({min(h[w] for _,h in G) for w in range(R)});pr=[min(g[x] for g,_ in G) for x in range(v)]
    prep={q:min(tuple(sorted((g[q[0]],g[q[1]]))) for g,_ in G) for q in itertools.combinations(range(v),2)}
    orbs=[];cp=collections.defaultdict(list);cw=collections.defaultdict(list);c2=collections.defaultdict(list)
    for w in wrep:
        st=[g for g,h in G if h[w]==w];seen=set()
        for s in sizes:
            for B in itertools.combinations(range(v),s):
                if B in seen: continue
                ims={tuple(sorted(g[x] for x in B)) for g in st};seen|=ims
                if sum(map(len,ims))>len({x for I in ims for x in I}): continue
                full={(tuple(sorted(g[x] for x in B)),h[w]) for g,h in G}
                prs=[q for I,_ in full for q in itertools.combinations(I,2)]
                if len(set(prs))<len(prs): continue
                orbs.append(full);o=len(orbs)
                for q in {prep[q] for q in prs}: cp[q].append(o)
                for x in {min(g[x] for g in st) for I in ims for x in I}: cw[x,w].append(o)
                for I,_ in full:
                    for x in I:
                        if x==pr[x]: c2[x,s].append(o)
    need={(min(g[x] for g,h in G if h[w]==w),w) for w in wrep for x in range(v)}
    if set(cp)!=set(prep.values()) or set(cw)!=need: return None
    items=list(cp.values())+list(cw.values());cnts=[];req=[];bad=set()
    for x in sorted(set(pr)):
        for s,a in zip((2,3,4),mix):
            if not a: continue
            l=c2.get((x,s),[])
            if not l: return None
            if a==1 and s==2:   # exactly one double: drop orbits that give this bowler two
                C=collections.Counter(l);bad|={o-1 for o in C if C[o]>1};items.append([o for o in C if C[o]==1])
            else: cnts.append(collections.Counter(l));req.append(a)
    return orbs,items,cnts,req,bad
def normaliser(G,cands):
    S=set(G);out=[]
    for p,q in cands:
        pi=[0]*len(p);qi=[0]*len(q)
        for i,x in enumerate(p):pi[x]=i
        for i,x in enumerate(q):qi[x]=i
        if all((tuple(p[g[pi[x]]] for x in range(len(p))),tuple(q[h[qi[x]]] for x in range(len(q)))) in S for g,h in G): out.append((p,q))
    return out
def run_group(v,mix,G,tl,seed,log=print,cands=(),maxb=10**9,bmin=0):
    M=model(v,mix,G);R=sum(mix)
    if not M: return 'UNSAT-trivial',None
    orbs,items,cnts,req,bad=M;n=len(orbs);idx={e:o for o,f in enumerate(orbs) for e in f}
    N=normaliser(G,cands);par=list(range(n))
    def find(x):
        while par[x]!=x:par[x]=par[par[x]];x=par[x]
        return x
    for p,q in N:
        for o in range(n):
            B,w=next(iter(orbs[o]));a,b=find(o),find(idx[tuple(sorted(p[x] for x in B)),q[w]])
            if a!=b:par[a]=b
    cl=collections.defaultdict(list)
    for o in range(n):cl[find(o)].append(o)
    best=min(items,key=lambda l:(len({find(o-1) for o in l}),len(l)));bs=set(best)
    T=sorted({find(o-1) for o in best},key=lambda t:(-len(next(iter(orbs[t]))[0]),len(cl[t])))
    log(f'  |G| {len(G)} options {n} items {len(items)} norm {len(N)} classes {len(cl)} root {len(T)}')
    oi=[[] for _ in range(n+1)];oc=[[] for _ in range(n+1)]
    for i,l in enumerate(items):
        for o in l:oi[o].append(i)
    for i,C in enumerate(cnts):
        for o,k in C.items():oc[o].append((i,k))
    dead=set(bad);res='UNSAT'
    for bi,t in enumerate(T[:maxb]):
        if bi>=bmin and any(o+1 in bs and o not in bad for o in cl[t]):
            rep=next(o for o in cl[t] if o+1 in bs and o not in bad);keep=[o for o in range(n) if o not in dead];pos={o:i for i,o in enumerate(keep)}
            tx=[f'{len(items)} {len(cnts)} {len(keep)}',' '.join(map(str,req))]+[f"{len(oi[o+1])} {' '.join(map(str,oi[o+1]))} {len(oc[o+1])} "+' '.join(f'{a} {b}' for a,b in oc[o+1]) for o in keep]+[f'1 {pos[rep]}']
            fast=os.environ.get('FAST') and mix[0]==1 and len(items)<=192   # one double each: the 3- and 4-way counts follow
            if fast:
                cov=set(oi[rep+1]);mp=[y for y in range(len(items)) if y not in cov];random.Random(seed).shuffle(mp);mp={y:k for k,y in enumerate(mp)}
                kp=[o for o in keep if not cov&set(oi[o+1])];random.Random(seed).shuffle(kp)
                r=subprocess.run([os.environ['TMPDIR']+'/fx2_b',str(tl),'1'],input=f'{len(mp)} {len(kp)}\n'+'\n'.join(f"{len(oi[o+1])} {' '.join(str(mp[y]) for y in oi[o+1])}" for o in kp),capture_output=True,text=True).stdout.split('\n')
                out=[('SOL '+str(pos[rep])+' '+' '.join(str(pos[kp[int(k)]]) for k in l.split()[1:])) if l.startswith('SOL') else l.replace('COMPLETE','UNSAT') for l in r]
            else: out=subprocess.run([os.environ['TMPDIR']+'/xc_b',str(tl),str(seed),'1'],input='\n'.join(tx),capture_output=True,text=True).stdout.split('\n')
            st=next((l for l in out if 'nodes' in l),'KILLED');log(f'  branch {bi+1}/{len(T)} {sorted(orbs[rep])[0]}: {st}')
            for l in out:
                if l.startswith('SOL'):
                    W=[[] for _ in range(R)]
                    for o in map(int,l.split()[1:]):
                        for B,w in orbs[keep[o]]:W[w].append([x+1 for x in B])
                    return 'SAT',[sorted(w,key=lambda b:(-len(b),b)) for w in W]
            if not st.startswith('UNSAT'):res='OPEN'
        dead|=set(cl[t])
    return (res if maxb>=len(T) else 'OPEN'),None
