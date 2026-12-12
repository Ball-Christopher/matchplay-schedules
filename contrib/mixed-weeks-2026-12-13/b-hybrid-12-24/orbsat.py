"""Find a regular hybrid round (every couple once, mixed weeks allowed) with a prescribed automorphism.
usage: orbsat.py v a2 a3 a4 "pointcycles" "weekcycles" [time_s] [seed] [solver] [out]
e.g. orbsat.py 18 1 2 4 3,3,3,3,3,3 3,3,1
The generator acts on the points and on the weeks with the given cycle lengths. Variables are orbits of
(group, week). SAT via CaDiCaL; UNSAT = no draw has this automorphism (pair of cycle types)."""
import os, sys, itertools, json, random, time, threading
from math import lcm
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
def perm(cyc):
    p=[];s=0
    for c in cyc: p+= [s+(i+1)%c for i in range(c)]; s+=c
    return p
def solve(v,mix,pc,wc,tl=600,seed=0,solver='cadical153',quiet=False,extra=None):
    g=perm(pc);h=perm(wc);R=sum(mix);assert len(g)==v and len(h)==R,(len(g),len(h))
    n=lcm(*pc,*wc); gp=[list(range(v))];hp=[list(range(R))]
    for i in range(n-1): gp.append([g[x] for x in gp[-1]]);hp.append([h[x] for x in hp[-1]])
    sizes=[s for s,a in zip((2,3,4),mix) if a]
    wrep=sorted({min(hp[i][w] for i in range(n)) for w in range(R)})
    prep={};  # pair orbit reps
    for a,b in itertools.combinations(range(v),2): prep[a,b]=min(tuple(sorted((gp[i][a],gp[i][b]))) for i in range(n))
    pr=[-1]*v
    for p in range(v): pr[p]=min(gp[i][p] for i in range(n))
    orbs=[];cp={};cw={};c2={}
    for w in wrep:
        stab=[i for i in range(n) if hp[i][w]==w]
        seen=set()
        for s in sizes:
            for B in itertools.combinations(range(v),s):
                if B in seen: continue
                ims={tuple(sorted(gp[i][x] for x in B)) for i in stab}; seen|=ims
                used=set();ok=True
                for I in ims:
                    if used&set(I): ok=False;break
                    used|=set(I)
                if not ok: continue
                full={(tuple(sorted(gp[i][x] for x in B)),hp[i][w]) for i in range(n)}
                prs=[q for I,_ in full for q in itertools.combinations(I,2)]
                if len(set(prs))<len(prs): continue
                o=len(orbs)+1; orbs.append(full)
                for q in {prep[q] for q in prs}: cp.setdefault(q,[]).append(o)
                # point-week cells: cells with week rep w, point rep under stab
                for x in used: cw.setdefault((x,w),[]).append(o)
                cnt={}
                for I,_ in full:
                    for x in I: 
                        if x==pr[x]: cnt[x]=cnt.get(x,0)+1
                for x,c in cnt.items(): c2.setdefault((x,s),[]).extend([o]*c)
    # drop duplicate point-week cells under the stabiliser
    for w in wrep:
        stab=[i for i in range(n) if hp[i][w]==w]
        for x in range(v):
            if min(gp[i][x] for i in stab)!=x: cw.pop((x,w),None)
    cons=list(cp.values())+list(cw.values())
    if len(cp)<len(set(prep.values())): return 'UNSAT-trivial',None,len(orbs)
    for w in wrep:
        for x in range(v):
            if (x,w) not in cw and min(gp[i][x] for i in range(n) if hp[i][w]==w)==x: return 'UNSAT-trivial',None,len(orbs)
    if solver=='xc': return xc(orbs,cp,cw,c2,pr,mix,R,tl,seed,quiet)
    top=len(orbs); S=Solver(name=solver); rnd=random.Random(seed)
    def amo(l,top):
        if len(l)<=5: 
            for a,b in itertools.combinations(l,2): S.add_clause([-a,-b])
            return top
        # commander/product-free: sequential in chunks of 4
        t=top+1
        for a,b in itertools.combinations(l[:4]+[t],2): S.add_clause([-a,-b])
        return amo([-t]+l[4:],t)
    for c in cons:
        S.add_clause(c); c=c[:]; top=amo(c,top)
    # mix: fixing a2 (or a3 if a2 absent) fixes all
    for x in sorted(set(pr)):
        for s,a in zip((2,3,4),mix):
            if not a: continue
            # distinct weeks -> use point/week indicator
            l=c2.get((x,s),[])
            # coefficient c = number of appearances of x in size-s groups of that orbit
            if a and not l: return 'UNSAT-trivial',None,len(orbs)
            if s==2 or (s==4 and a<=7):
                from collections import Counter
                C=Counter(l); lits=[]
                for o,c in C.items():
                    if c>a: S.add_clause([-o]);continue
                    lits.append(o)
                    for _ in range(c-1):
                        top+=1; S.add_clause([-o,top]);S.add_clause([o,-top]);lits.append(top)
                if len(lits)<a: return 'UNSAT-trivial',None,len(orbs)
                if a==1: top=amo(lits[:],top); S.add_clause(lits)
                else:
                    e=CardEnc.equals(lits=lits,bound=a,top_id=top,encoding=EncType.seqcounter if a<=4 else EncType.totalizer)
                    top=max(top,e.nv)
                    for cl in e.clauses: S.add_clause(cl)
    if extra: top=extra(S,orbs,top)
    for f in [f for f in os.environ.get('FORCE','').split(';') if f]:   # symmetry breaking: "week:p,p,p" 0-based
        w,B=f.split(':');B=tuple(sorted(map(int,B.split(','))));w=int(w)
        hit=[o+1 for o,fl in enumerate(orbs) if (B,w) in fl]; assert hit,f
        S.add_clause(hit)
    if not quiet: print(f'orbits {len(orbs)} cons {len(cons)}',flush=True)
    if solver.startswith('cadical'): r=S.solve()
    else:
        ti=threading.Timer(tl,S.interrupt);ti.start();r=S.solve_limited(expect_interrupt=True);ti.cancel()
    if not r: return ('UNSAT' if r is False else 'TIMEOUT'),None,len(orbs)
    M=S.get_model(); W=[[] for _ in range(R)]
    for o,f in enumerate(orbs):
        if M[o]>0:
            for B,w in f: W[w].append([x+1 for x in B])
    return 'SAT',[sorted(w,key=lambda b:(-len(b),b)) for w in W],len(orbs)
def xc(orbs,cp,cw,c2,pr,mix,R,tl,seed,quiet):
    import subprocess,collections,tempfile
    n=len(orbs);items=list(cp.values())+list(cw.values());cnts=[];req=[]
    for x in sorted(set(pr)):
        for s,a in zip((2,3,4),mix):
            if not a: continue
            l=c2.get((x,s),[])
            if s==2 and a==1 and len(set(l))==len(l): items.append(l)
            else: cnts.append(collections.Counter(l));req.append(a)
    oi=[[] for _ in range(n+1)];oc=[[] for _ in range(n+1)]
    for i,l in enumerate(items):
        for o in l: oi[o].append(i)
    for i,C in enumerate(cnts):
        for o,k in C.items(): oc[o].append((i,k))
    F=[]
    for f in [f for f in os.environ.get('FORCE','').split(';') if f]:
        w,B=f.split(':');B=tuple(sorted(map(int,B.split(','))));w=int(w)
        hit=[o for o,fl in enumerate(orbs) if (B,w) in fl]; assert hit,f
        F.append(hit[0])
    t=[f'{len(items)} {len(cnts)} {n}',' '.join(map(str,req))]
    for o in range(1,n+1): t.append(f"{len(oi[o])} {' '.join(map(str,oi[o]))} {len(oc[o])} "+' '.join(f'{a} {b}' for a,b in oc[o]))
    t.append(f"{len(F)} "+' '.join(map(str,F)))
    if not quiet: print('orbits',n,'items',len(items),'forced',len(F),flush=True)
    r=subprocess.run([os.environ.get('XC',os.environ['TMPDIR']+'/xc_b'),str(tl),str(seed),os.environ.get('MAXSOL','1')],input='\n'.join(t),capture_output=True,text=True).stdout.split('\n')
    st=[l for l in r if 'nodes' in l]; st=st[0] if st else 'XC-KILLED'
    print(st,flush=True)
    sols=[list(map(int,l.split()[1:])) for l in r if l.startswith('SOL')]
    if not sols: return st.split()[0],None,n
    out=[]
    for so in sols:
        W=[[] for _ in range(R)]
        for o in so:
            for B,w in orbs[o]: W[w].append([x+1 for x in B])
        out.append([sorted(w,key=lambda b:(-len(b),b)) for w in W])
    solve.all=out
    return 'SAT',out[0],n
def check(v,mix,W):
    import collections
    m=collections.Counter();f=collections.defaultdict(collections.Counter)
    for w in W:
        assert sorted(x for b in w for x in b)==list(range(1,v+1))
        for b in w:
            for x in b:f[x][len(b)]+=1
            for q in itertools.combinations(sorted(b),2):m[q]+=1
    assert len(m)==v*(v-1)//2 and set(m.values())=={1}
    assert {tuple(f[x][s] for s in (2,3,4)) for x in f}=={tuple(mix)}
    return True
if __name__=='__main__':
    a=sys.argv; v=int(a[1]);mix=tuple(map(int,a[2:5]));pc=list(map(int,a[5].split(',')));wc=list(map(int,a[6].split(',')))
    tl=float(a[7]) if len(a)>7 else 600; seed=int(a[8]) if len(a)>8 else 0; sv=a[9] if len(a)>9 else 'cadical153'
    t=time.time(); r,W,n=solve(v,mix,pc,wc,tl,seed,sv)
    print(v,mix,a[5],a[6],r,n,f'{time.time()-t:.1f}s',flush=True)
    if W: 
        check(v,mix,W); out=a[10] if len(a)>10 else f'raw/v{v}_{"-".join(map(str,mix))}_{a[5].replace(",",".")}_{a[6].replace(",",".")}.json'
        json.dump({'v':v,'mix':mix,'weeks':W,'aut':[pc,wc]},open(out,'w')); print(W)
