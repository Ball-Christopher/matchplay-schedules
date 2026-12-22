"""Scan actions of a small group. usage: gscan.py v a2 a3 a4 GROUP cpu maxshort [seed] [minweekorbit]
maxshort = most bowlers allowed in non-regular orbits."""
import sys, itertools, json, time
from orbgrp import run_group
def check(*a): pass
def cyc(n,*cs):
    p=list(range(n))
    for c in cs:
        for i in range(len(c)):p[c[i]]=c[(i+1)%len(c)]
    return tuple(p)
GR={'Z2^2':[cyc(4,(0,1)),cyc(4,(2,3))],'Z4':[cyc(4,(0,1,2,3))],'S3':[cyc(3,(0,1,2)),cyc(3,(0,1))],'Z6':[cyc(5,(0,1,2)),cyc(5,(3,4))],
'D4':[cyc(4,(0,1,2,3)),cyc(4,(0,2))],'Z2^3':[cyc(6,(0,1)),cyc(6,(2,3)),cyc(6,(4,5))],'Z4xZ2':[cyc(6,(0,1,2,3)),cyc(6,(4,5))],'Z8':[cyc(8,tuple(range(8)))],
'Q8':[cyc(8,(0,1,2,3),(4,5,6,7)),cyc(8,(0,4,2,6),(1,7,3,5))],'Z3^2':[cyc(6,(0,1,2)),cyc(6,(3,4,5))],'A4':[cyc(4,(0,1,2)),cyc(4,(0,1),(2,3))],
'D6':[cyc(5,(0,1,2)),cyc(5,(0,1)),cyc(5,(3,4))],'Z12':[cyc(7,(0,1,2),(3,4,5,6))],'Dic3':[cyc(7,(0,1,2)),cyc(7,(0,1),(3,4,5,6))],'Z6xZ2':[cyc(7,(0,1,2)),cyc(7,(3,4)),cyc(7,(5,6))],
'S3xZ3':[cyc(6,(0,1,2)),cyc(6,(0,1)),cyc(6,(3,4,5))],'3^2:2':[cyc(6,(0,1,2)),cyc(6,(3,4,5)),cyc(6,(0,1),(3,4))],'D5':[cyc(5,(0,1,2,3,4)),cyc(5,(1,4),(2,3))],'Z5:4':[cyc(5,(0,1,2,3,4)),cyc(5,(1,2,4,3))],
'7:3':[cyc(7,tuple(range(7))),cyc(7,(1,2,4),(3,6,5))],'D7':[cyc(7,tuple(range(7))),cyc(7,(1,6),(2,5),(3,4))],'Z10':[cyc(7,(0,1,2,3,4),(5,6))],'Z5':[cyc(5,(0,1,2,3,4))],'Z7':[cyc(7,tuple(range(7)))],'Z3':[cyc(3,(0,1,2))],'Z2':[cyc(2,(0,1))]}
def mul(a,b): return tuple(a[x] for x in b)
def gen(gs,n):
    e=tuple(range(n));S={e};f=[e]
    while f:
        g=[]
        for x in f:
            for a in gs:
                y=mul(a,x)
                if y not in S:S.add(y);g.append(y)
        f=g
    return frozenset(S)
def inv(a):
    r=[0]*len(a)
    for i,x in enumerate(a):r[x]=i
    return tuple(r)
def setup(name):
    gs=GR[name];n=len(gs[0]);G=sorted(gen(gs,n));subs={gen([],n)}
    for k in (1,2,3):
        if k==3 and len(G)>18: break
        for c in itertools.combinations(G,k):subs.add(gen(c,n))
    cl=[];done=set()
    for H in sorted(subs,key=lambda h:(len(h),sorted(h))):
        if H in done: continue
        cl.append(H)
        for g in G:done.add(frozenset(mul(mul(g,h),inv(g)) for h in H))
    acts=[]
    for H in cl:
        cos=[];ix={}
        for g in G:
            if g not in ix:
                for h in H:ix[mul(g,h)]=len(cos)
                cos.append(g)
        act={g:[ix[mul(g,c)] for c in cos] for g in G}
        nz=[[ix[mul(c,x)] for c in cos] for x in G if all(mul(mul(inv(x),h),x) in H for h in H)]
        acts.append((len(cos),act,nz,len(H)))
    return G,acts
def comb(acts,total,ms,mx,start=0):
    if total==0: yield (); return
    for i in range(start,len(acts)):
        s=acts[i][0]
        if s>total: continue
        c=s if i>0 else 0
        if c>ms: continue
        for r in comb(acts,total-s,ms-c,mx,i): yield (i,)+r
def build(G,acts,cb):
    out={g:[] for g in G};off=0;offs=[]
    for i in cb:
        offs.append(off)
        for g in G: out[g]+= [off+x for x in acts[i][1][g]]
        off+=acts[i][0]
    c=[]
    for k,i in enumerate(cb):
        for z in acts[i][2]:
            p=list(range(off))
            for j,x in enumerate(z):p[offs[k]+j]=offs[k]+x
            c.append(tuple(p))
        if k+1<len(cb) and cb[k+1]==i:
            p=list(range(off))
            for j in range(acts[i][0]):p[offs[k]+j]=offs[k+1]+j;p[offs[k+1]+j]=offs[k]+j
            c.append(tuple(p))
    return out,c
def main():
    v=int(sys.argv[1]);mix=tuple(map(int,sys.argv[2:5]));name=sys.argv[5];tl=float(sys.argv[6]);ms=int(sys.argv[7]);seed=int(sys.argv[8]) if len(sys.argv)>8 else 0;mw=int(sys.argv[9]) if len(sys.argv)>9 else 1
    R=sum(mix);G,acts=setup(name)
    for pcb in comb(acts,v,ms,0):
        P,pc=build(G,acts,pcb)
        if len({tuple(x) for x in P.values()})<len(G): continue
        for wcb in comb(acts,R,10**9,0):
            if max(acts[i][0] for i in wcb)<mw: continue
            Wk,wc=build(G,acts,wcb);L=[];t=time.time()
            c=[(p,tuple(range(R))) for p in pc]+[(tuple(range(v)),w) for w in wc]
            r,W=run_group(v,mix,[(tuple(P[g]),tuple(Wk[g])) for g in G],tl,seed,L.append,c)
            ps=[acts[i][0] for i in pcb];ws=[acts[i][0] for i in wcb]
            if r!='UNSAT-trivial':print(v,mix,name,ps,pcb,ws,wcb,r,sum('TIMEOUT' in l for l in L),'open of',L[0].split()[-1],f'{time.time()-t:.0f}s',flush=True)
            if W:
                check(v,mix,W);fn=f"raw/v{v}_{'-'.join(map(str,mix))}_{name}_{'.'.join(map(str,pcb))}_{'.'.join(map(str,wcb))}_s{seed}.json"
                json.dump({'v':v,'mix':mix,'weeks':W,'group':name},open(fn,'w'));print('FOUND',fn,flush=True)
    print('GSCAN DONE',*sys.argv[1:],flush=True)
if __name__=='__main__': main()
