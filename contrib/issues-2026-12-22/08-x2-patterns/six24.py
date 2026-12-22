"""Can the couples outside H be split into 6 weeks of six foursomes?  One SAT call per type of H.
   six24.py SECONDS [type...]    (type 'c0','c1',.. = controls: H left by the 6-week blocks of v24_oil / v24_x2)"""
import sys,json,itertools,time,threading
from pysat.solvers import Cadical195,Glucose4
from pysat.card import CardEnc
from blocks import load,cuts,pr
R='/Users/chris/Documents/projects/League/schedules/'
SOL=Glucose4
K=set(itertools.combinations(range(1,25),2))
def solve(H,secs,NW=6,sym=None,fix=()):
    """sym=(perm of 1..24 as dict, perm of weeks): demand that symmetry.  fix: weeks given in advance (control)."""
    H=set(map(tuple,H)); ok=K-H
    Q=[g for g in itertools.combinations(range(1,25),4) if all(e in ok for e in itertools.combinations(g,2))]
    n=0; X={}; cl=[]
    def amo(L):
        for a,b in itertools.combinations(L,2): cl.append([-a,-b])
    for q in range(len(Q)):
        for c in range(NW): n+=1; X[q,c]=n
    # edge-class variables: M[e,c] couple e meets in week c
    M={}
    for e in ok:
        for c in range(NW): n+=1; M[e,c]=n
        cl.append([M[e,c] for c in range(NW)]); amo([M[e,c] for c in range(NW)])
    thr={}
    for q,g in enumerate(Q):
        for t in itertools.combinations(g,2): thr.setdefault(t,[]).append(q)
    for q,g in enumerate(Q):
        for c in range(NW):
            for e in itertools.combinations(g,2): cl.append([-X[q,c],M[e,c]])
            a,b,x,y=g; cl.append([X[q,c],-M[(a,b),c],-M[(a,x),c],-M[(a,y),c]])
    for e in ok:
        for c in range(NW): cl.append([-M[e,c]]+[X[q,c] for q in thr.get(e,[])])
    E=lambda a,b:(a,b) if a<b else (b,a)
    for t in itertools.combinations(range(1,25),3):
        es=[E(t[0],t[1]),E(t[0],t[2]),E(t[1],t[2])]
        for c in range(NW):
            for i in range(3):
                o=[es[j] for j in range(3) if j!=i]
                if o[0] in ok and o[1] in ok: cl.append([-M[o[0],c],-M[o[1],c]]+([M[es[i],c]] if es[i] in ok else []))
    for v in range(1,25):
        nb=[E(v,u) for u in range(1,25) if u!=v and E(v,u) in ok]; assert len(nb)==3*NW
        for c in range(NW):
            cl+=CardEnc.equals([M[e,c] for e in nb],3,top_id=n,encoding=1).clauses
            n=max(n,max(abs(l) for x in cl[-200:] for l in x))
    # symmetry: name the weeks by a triangle-free start: bowler 1's quads fixed in week order of smallest partner
    nb=[u for u in range(2,25) if E(1,u) in ok]
    for c,w in enumerate(fix):
        for e in pr(w): cl.append([M[e,c]])
    if sym:
        p,w=sym
        for e in ok:
            f=E(p[e[0]],p[e[1]])
            for c in range(NW): cl.append([-M[e,c],M[f,w[c]]])
    if not sym and not fix: cl.append([M[E(1,nb[0]),0]])
    for i,u in enumerate(nb if not sym and not fix else []):
        for c in range(1,NW): cl.append([-M[E(1,u),c]]+[M[E(1,w),c-1] for w in nb[:i]])
    s=SOL(bootstrap_with=cl); tm=threading.Timer(secs,s.interrupt); tm.start(); t=time.time()
    r=s.solve_limited(expect_interrupt=True); tm.cancel(); st=s.accum_stats()
    sol=None
    if r:
        m=set(x for x in s.get_model() if x>0); sol=[[list(Q[q]) for q in range(len(Q)) if X[q,c] in m] for c in range(NW)]
        assert set().union(*map(pr,sol))==ok and sum(len(pr(w)) for w in sol)==len(ok) and all(sorted(x for g in w for x in g)==list(range(1,25)) for w in sol)
    s.delete(); return len(Q),{True:'SOLVED',False:'IMPOSSIBLE',None:'undecided'}[r],st['conflicts'],round(time.time()-t),sol
if __name__=='__main__':
    secs=float(sys.argv[1]); C=json.load(open('cases24.json')); T=json.load(open('types24.json'))
    ctl=[]
    for f in ['4way/v24_oil.json','4way/v24_x2.json']:
        W=load(R+f,4); a=0
        for b in cuts(W):
            if b==6: ctl.append(sorted(K-set().union(*map(pr,W[a:a+6]))))
            a+=b
    for t in sys.argv[2:] or [f'c{i}' for i in range(len(ctl))]+[str(i) for i in range(len(T))]:
        H=ctl[int(t[1:])] if t[0]=='c' else C[T[int(t)]]['H']
        q,r,conf,sec,sol=solve(H,secs); print(t,'quads',q,r,'conflicts',conf,sec,'s',flush=True)
        if sol and t[0]!='c': json.dump(dict(case=T[int(t)],weeks=sol),open(f'six24_{t}.json','w'))
