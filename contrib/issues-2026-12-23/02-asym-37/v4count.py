"""Symmetry groups Z2 x Z2 by counting only: a second derivation, sharing nothing with issue 34's actions.py and exact37.cpp.
Bowlers: class 0 fixed by the whole group, class 1-3 fixed by one of the three swaps, class 4 by none. Every kind of scored component
(its own stabiliser K, the classes in it, its graph) is generated; an integer program per layout then asks for whole numbers of them.
Rules: two bowlers who score each other are fixed as a couple only by symmetries that keep their component; a low night's week is kept by
everything that fixes the bowler. usage: uv run -q --with ortools python v4count.py [seconds]
       uv run -q --with ortools --with pynauty python v4count.py control DRAW..."""
import sys,itertools
from collections import Counter,defaultdict
from ortools.sat.python import cp_model
G=(0,1,2,3)                        # xor group; swap i = element i
SUB=[(0,),(0,1),(0,2),(0,3),(0,1,2,3)];ST=[(0,1,2,3),(0,1),(0,2),(0,3),(0,)]   # stabiliser of a bowler of each class
T2=[(3,3),(5,3),(5,5),(7,5)]
PT=[(12,5,10,'SD'),(12,6,9,'PD'),(13,1,12,'SSS'),(13,2,11,'SSP'),(13,3,10,'S4D'),(13,4,9,'SCD'),(13,3,10,'SPP'),(13,4,9,'4PD'),(13,5,8,'CPD'),(13,4,9,'PPP'),(13,4,9,'SDDD'),(13,5,8,'PDDD'),(15,2,11,'SD'),(15,3,10,'PD')]
def kind(n,g):
    d=sorted(Counter(x for e in g for x in e).values())
    if n==2:return'p'
    if n==3:return't'if len(g)==3 else'h'
    return{6:'F',5:'D',4:'P'if d[0]==1 else'C',3:'S'if d[-1]==3 else'4'}[len(g)]
def comps(K):
    out=set()
    def orbs(left,lo):
        yield[]
        for c in range(lo,5):
            k=len(K)//len([x for x in K if x in ST[c]])
            if k<=left:
                for r in orbs(left-k,c):yield[c]+r
    for cs in orbs(4,0):
        V=[]
        for o,c in enumerate(cs):
            seen=set()
            for k in K:
                co=frozenset(k^s for s in ST[c]if 1)   # coset names the bowler inside its group orbit
                if co not in seen:seen.add(co);V.append((o,c,co))
        n=len(V)
        if n<2:continue
        act=lambda v,k:(v[0],v[1],frozenset(x^k for x in v[2]));al=list(itertools.combinations(range(n),2));ix={v:i for i,v in enumerate(V)}
        for m in range(1,1<<len(al)):
            g=[e for i,e in enumerate(al)if m>>i&1];r={0}
            for _ in range(3):r|={x for e in g if set(e)&r for x in e}
            if len(r)<n:continue
            gs={frozenset(e)for e in g}
            if any({frozenset(ix[act(V[x],k)]for x in e)for e in gs}!=gs for k in K):continue
            ok=True;pr=Counter()
            for a,b in g:
                x,y=V[a],V[b]
                if x[0]==y[0]:
                    c=x[1]
                    if c==4:pr['own4',min(x[2])^min(y[2])]+=1
                    else:pr['own',c]+=1
                    S=set(ST[c])|{u^v for u in x[2]for v in y[2]}     # what keeps the couple
                else:S=set(ST[x[1]])&set(ST[y[1]]);pr['x',x[1],y[1]]+=1
                if not S<=set(K):ok=False;break
            if not ok:continue
            d=Counter(x for e in g for x in e);low=Counter((V[i][1],d[i])for i in range(n)if d[i]<3)
            out.add((n,kind(n,g),tuple(sorted(Counter(v[1]for v in V).items())),tuple(sorted(pr.items(),key=str)),tuple(sorted(low.items()))))
    return out
CO={K:comps(K)for K in SUB}
def solve(num,wk,mix,odd,secs,given=None,drop=()):
    """num: bowlers of each class; wk: (stabiliser, {2:pairs,3:trios,4:fours}) of one week from each orbit; mix: nights of 1 and of 2;
    odd: 0-2 for 37 bowlers (season patterns on), None for the controls; given: the component counts of a real draw, week by week"""
    f0=num[0];g=[x//2 for x in num[1:4]];m4=num[4]//4;M=cp_model.CpModel();P=defaultdict(list);L=defaultdict(list);K_=defaultdict(list)
    for w,(H,want)in enumerate(wk):
        sz=defaultdict(list);cl=defaultdict(list);wi=4//len(H);seen=0
        for K in SUB:
            if not set(K)<=set(H):continue
            r=len(H)//len(K)
            for n,k,cs,pr,low in CO[K]:
                if any('rule'not in drop and mix[d-1]==1 and not set(ST[c])<=set(H)for(c,d),_ in low)or any(x>num[c]for c,x in cs):continue
                v=M.new_int_var(0,9//r,'');sz[n].append(r*v);K_[k].append(r*wi*v)
                if given is not None:q=given[w].get((K,(n,k,cs,pr,low)),0);M.add(v==q);seen+=q
                for c,x in cs:cl[c].append(r*x*v)
                for p,x in pr:P[p].append(r*wi*x*v)
                for p,x in low:L[p].append(r*wi*x*v)
        if given is not None and seen!=sum(given[w].values()):return'a component of the draw is missing from the list'
        for n in(2,3,4):M.add(sum(sz[n])==want.get(n,0))
        for c in range(5):M.add(sum(cl[c])==num[c])
    tot={('own',i+1):g[i]for i in range(3)};tot.update({('own4',i):2*m4 for i in(1,2,3)})
    for a in range(5):
        for b in range(a,5):
            q=f0 if a==0 else g[a-1]if a<4 else m4;s=[1,2,2,2,4]
            tot['x',a,b]=(s[a]*s[a]*(q*(q-1)//2))if a==b else num[a]*num[b]
    for p,t in tot.items():
        if not(p[0][:3]=='own'and'own'in drop)and p not in drop:M.add(sum(P[p])==t)
    assert set(P)<=set(tot),set(P)-set(tot)
    if'low'not in drop:
        for c in range(5):
            for d in(1,2):M.add(sum(L[c,d])==num[c]*mix[d-1])
    if odd is not None:
        pt=[M.new_bool_var('')for _ in PT];M.add_exactly_one(pt)
        for i,(a,_,_,_)in enumerate(PT):
            if(1 if a==12 else 2 if a==15 else 0)!=odd:M.add(pt[i]==0)
        for k in'S4CPD':M.add(sum(K_[k])==sum(pt[i]*PT[i][3].count(k)for i in range(14)))
        M.add(sum(K_['h'])==sum(pt[i]*PT[i][1]for i in range(14)))
    s=cp_model.CpSolver();s.parameters.num_workers=2;s.parameters.max_time_in_seconds=secs;return s.status_name(s.solve(M))
def layout37(f0,g,F0,h,odd):
    num=[f0]+[2*x for x in g];num.append(37-sum(num));W={0:{2:1,3:1,4:8},1:{3:3,4:7},2:{2:3,3:1,4:7}}
    wk=[(0,1,2,3)]*F0+[(0,i+1)for i in range(3)for _ in range(h[i])]+[(0,)]*((13-F0-2*sum(h))//4)
    return num,[(H,W[odd if w==0 else 0])for w,H in enumerate(wk)]
def control(path,cap=40):
    """real draws with a Z2 x Z2: every component must be in the list and every count must hold"""
    from autos2 import read,group,elements
    n,W=read(path);r,b,V=group(n,W);S=elements([tuple(z)for z in r[0]],V);I=tuple(range(V));inv=sorted(s for s in S if s!=I and all(s[s[i]]==i for i in range(V)));done=Counter()
    comp=[]
    for w in W:
        c=[]
        for grp in w:
            left=set(grp)
            while left:
                q={left.pop()};ch=True
                while ch:
                    ad={e for e in left if any(e&x for x in q)};ch=bool(ad);q|=ad;left-=ad
                c.append(frozenset(q))
        comp.append(c)
    deg=lambda x,q:sum(x in e for e in q);mix=Counter(deg(0,q)for w in comp for q in w if deg(0,q))
    for x,y in itertools.combinations(inv,2):
        z=tuple(x[i]for i in y)
        if z!=tuple(y[i]for i in x)or z<y or y<x:continue
        el=[I,x,y,z];st=lambda i:tuple(k for k in G if el[k][i]==i);cls=[ST.index(st(i))for i in range(n)];num=[cls.count(c)for c in range(5)];key=(tuple(num),tuple(sorted(st(b+i)for i in range(len(W)))))
        if done[key]or sum(done.values())>=cap:continue
        done[key]+=1;wk=[];given=[]
        for i in range(len(W)):
            if min(e[b+i]for e in el)<b+i:continue
            H=st(b+i);gv=Counter();wk.append((H,Counter(len({v for e in q for v in e})for q in comp[i])))
            for q in comp[i]:
                im=lambda k:frozenset(frozenset(el[k][v]for v in e)for e in q);K=tuple(k for k in H if im(k)==q);vs=sorted({v for e in q for v in e})
                if K not in SUB:return'subgroup'
                gr=[tuple(vs.index(v)for v in e)for e in q];pr=Counter();low=Counter((cls[v],deg(v,q))for v in vs if deg(v,q)<3)
                for e in q:
                    u,v=sorted(e,key=lambda t:cls[t]);sw=[k for k in(1,2,3)if el[k][u]==v]
                    if sw and cls[u]==4:pr['own4',sw[0]]+=1
                    elif sw:pr['own',cls[u]]+=1
                    else:pr['x',cls[u],cls[v]]+=1
                gv[K,(len(vs),kind(len(vs),gr),tuple(sorted(Counter(cls[v]for v in vs).items())),tuple(sorted(pr.items(),key=str)),tuple(sorted(low.items())))]+=1
            for k in list(gv):
                o=len(H)//len(k[0]);assert gv[k]%o==0;gv[k]//=o
            given.append(gv)
        yield num,[H for H,_ in wk],solve(num,wk,(mix[1],mix[2]),None,30,given)
if __name__=='__main__':
    if sys.argv[1:2]==['control']:
        for p in sys.argv[2:]:
            c=Counter(r for _,_,r in control(p));print(p.split('/')[-1],'different layouts, real component counts put in:',dict(c),flush=True)
        sys.exit()
    secs=float(sys.argv[1])if len(sys.argv)>1 else 30;print('component kinds',{K:len(v)for K,v in CO.items()});C=Counter();left=[]
    for f0 in(1,3,5,7):
        for F0 in(1,3,5):
            for t in itertools.combinations_with_replacement(T2,3):
                g=[(a-f0)//2 for a,_ in t];h=[(b-F0)//2 for _,b in t]
                if min(g)<0 or min(h)<0 or(37-f0-2*sum(g))%4 or(13-F0-2*sum(h))%4 or 13-F0-2*sum(h)<0:continue
                r=[solve(*layout37(f0,g,F0,h,o),(1,1),o,secs)for o in(0,1,2)];C[tuple(r)]+=1;print('fixed by all: bowlers',f0,'weeks',F0,' swaps (f,F)',t,r,flush=True)
                if any(x!='INFEASIBLE'for x in r):left.append((f0,F0,t))
    if len(sys.argv)>2:sys.exit()
    for drop in[('low',),('rule',),('own',),('low','rule'),('low','rule','own')]:   # which rule does the work? these must be feasible sooner or later
        c=Counter()
        for f0 in(3,5):
            for F0 in(3,5):
                for t in itertools.combinations_with_replacement(T2,3):
                    g=[(a-f0)//2 for a,_ in t];h=[(b-F0)//2 for _,b in t]
                    if min(g)<0 or min(h)<0 or(37-f0-2*sum(g))%4 or(13-F0-2*sum(h))%4 or 13-F0-2*sum(h)<0:continue
                    c[solve(*layout37(f0,g,F0,h,0),(1,1),0,secs,None,drop)]+=1
        print('without',drop,dict(c),flush=True)
    print('layouts',sum(C.values()),'left after counting',len(left),left)
