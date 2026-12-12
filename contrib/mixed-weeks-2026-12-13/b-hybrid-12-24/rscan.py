"""Exhaustive search for a given automorphism type with normaliser symmetry breaking at the root.
usage: rscan.py v a2 a3 a4 pointcycles weekcycles cpu_per_branch seed [maxbranches]
Root: one exact-cover item; its options fall into classes under the normaliser (rotating single cycles, swapping
equal cycles, multipliers, the same on weeks). Branch k fixes a representative of class k and forbids classes < k."""
import sys, os, json, subprocess, collections, math, time, random
import orbsat
from orbsat import perm, check
def run(v,mix,pc,wc,tl,seed,log=print,maxb=10**9,order='small'):
    cap={}
    def grab(orbs,cp,cw,c2,pr,mix_,R,tl_,seed_,q): cap.update(orbs=orbs,cp=cp,cw=cw,c2=c2,pr=pr);return 'X',None,len(orbs)
    old=orbsat.xc; orbsat.xc=grab; r=orbsat.solve(v,mix,pc,wc,tl,seed,'xc',True); orbsat.xc=old
    if r[0]!='X': return r[0],None
    orbs=cap['orbs'];n=len(orbs);R=sum(mix);c2=cap['c2'];pr=cap['pr']
    items=list(cap['cp'].values())+list(cap['cw'].values());cnts=[];req=[]
    for x in sorted(set(pr)):
        for s,a in zip((2,3,4),mix):
            if not a: continue
            l=c2.get((x,s),[])
            if s==2 and a==1 and len(set(l))==len(l): items.append(l)
            else: cnts.append(collections.Counter(l));req.append(a)
    idx={}
    for o,fl in enumerate(orbs):
        for e in fl: idx[e]=o
    def cyc(c):
        out=[];s=0
        for k in c: out.append(list(range(s,s+k)));s+=k
        return out
    P=cyc(pc);Wk=cyc(wc);gens=[];I=list(range(v));J=list(range(R))
    for C in P:
        if len(C)>1: p=I[:];[p.__setitem__(C[i],C[(i+1)%len(C)]) for i in range(len(C))];gens.append((p,J))
    for A,B in zip(P,P[1:]):
        if len(A)==len(B): p=I[:];[(p.__setitem__(a,b),p.__setitem__(b,a)) for a,b in zip(A,B)];gens.append((p,J))
    for C in Wk:
        if len(C)>1: p=J[:];[p.__setitem__(C[i],C[(i+1)%len(C)]) for i in range(len(C))];gens.append((I,p))
    for A,B in zip(Wk,Wk[1:]):
        if len(A)==len(B): p=J[:];[(p.__setitem__(a,b),p.__setitem__(b,a)) for a,b in zip(A,B)];gens.append((I,p))
    m=math.lcm(*pc,*wc)
    for u in range(2,m):
        if math.gcd(u,m)==1:
            p=I[:];q=J[:]
            for C in P: [p.__setitem__(C[i],C[i*u%len(C)]) for i in range(len(C))]
            for C in Wk: [q.__setitem__(C[i],C[i*u%len(C)]) for i in range(len(C))]
            gens.append((p,q))
    par=list(range(n))
    def find(x):
        while par[x]!=x: par[x]=par[par[x]];x=par[x]
        return x
    for p,q in gens:
        for o in range(n):
            B,w=next(iter(orbs[o])); o2=idx[tuple(sorted(p[x] for x in B)),q[w]]
            a,b=find(o),find(o2)
            if a!=b: par[a]=b
    cl=collections.defaultdict(list)
    for o in range(n): cl[find(o)].append(o)
    best=min(items,key=lambda l:(len({find(o-1) for o in l}),len(l)))
    T=collections.Counter(find(o-1) for o in best); T=sorted(T,key=lambda t:(-len(next(iter(orbs[t]))[0]),len(cl[t])) )
    log(f'  options {n} items {len(items)} gens {len(gens)} classes {len(cl)} root branches {len(T)}')
    oi=[[] for _ in range(n+1)];oc=[[] for _ in range(n+1)]
    for i,l in enumerate(items):
        for o in l: oi[o].append(i)
    for i,C in enumerate(cnts):
        for o,k in C.items(): oc[o].append((i,k))
    dead=set();res='UNSAT'
    for bi,t in enumerate(T[:maxb]):
        rep=next(o for o in cl[t] if o+1 in set(best)); keep=[o for o in range(n) if o not in dead]; pos={o:i for i,o in enumerate(keep)}
        tx=[f'{len(items)} {len(cnts)} {len(keep)}',' '.join(map(str,req))]
        for o in keep: o+=1; tx.append(f"{len(oi[o])} {' '.join(map(str,oi[o]))} {len(oc[o])} "+' '.join(f'{a} {b}' for a,b in oc[o]))
        tx.append(f"1 {pos[rep]}")
        out=subprocess.run([os.environ['TMPDIR']+'/xc_b',str(tl),str(seed),os.environ.get('MAXSOL','1')],input='\n'.join(tx),capture_output=True,text=True).stdout.split('\n')
        st=[l for l in out if 'nodes' in l]; st=st[0] if st else 'KILLED'
        log(f'  branch {bi+1}/{len(T)} {sorted(orbs[rep])[0]} x{len(orbs[rep])}: {st}')
        for l in out:
            if l.startswith('SOL'):
                W=[[] for _ in range(R)]
                for o in map(int,l.split()[1:]):
                    for B,w in orbs[keep[o]]: W[w].append([x+1 for x in B])
                return 'SAT',[sorted(w,key=lambda b:(-len(b),b)) for w in W]
        if not st.startswith('UNSAT'): res='OPEN'
        dead|=set(cl[t])
    return (res if maxb>=len(T) else 'OPEN'),None
if __name__=='__main__':
    a=sys.argv;v=int(a[1]);mix=tuple(map(int,a[2:5]));pc=list(map(int,a[5].split(',')));wc=list(map(int,a[6].split(',')))
    t=time.time();r,W=run(v,mix,pc,wc,float(a[7]),int(a[8]),lambda s:print(s,flush=True),int(a[9]) if len(a)>9 else 10**9)
    print('RESULT',v,mix,a[5],a[6],r,f'{time.time()-t:.0f}s',flush=True)
    if W:
        check(v,mix,W);fn=f"raw/v{v}_{'-'.join(map(str,mix))}_{a[5].replace(',','.')}_{a[6].replace(',','.')}_s{a[8]}.json"
        json.dump({'v':v,'mix':mix,'weeks':W,'aut':[pc,wc]},open(fn,'w'));print('FOUND',fn,flush=True)
