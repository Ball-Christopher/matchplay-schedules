"""Turn route.cpp's LEAF lines back into whole seasons and check them from the bowlers up, sharing no code with the search.
usage: lift.py JOBFILE OUTPUT  (job file with one job). Checks: everybody sits once a week; every couple scores exactly once, except
couples of fixed bowlers, who meet in blocks the job leaves out; with nights of 1 and 2 in the job, one of each per swapped bowler."""
import sys,itertools
from collections import Counter
t=open(sys.argv[1]).read().split();it=iter(t);nx=lambda:int(next(it));assert next(it)=='JOB';next(it);f,s,nw=nx(),nx(),nx();place=[];M={};fix=[]
for w in range(nw):
    fix.append(nx());b0=nx()
    for b in range(b0):
        inv,np=nx(),nx();o=len(place)
        for _ in range(np):cap,own,d1,d2,fx=(nx()for _ in range(5));place.append((w,(w,b),inv,cap,own,d1,d2,fx))
        for _ in range(nx()):a,c,m=nx(),nx(),nx();M[o+a,o+c]=M[o+c,o+a]=m
low=any(p[5]or p[6]for p in place);good=0;L=[l for l in open(sys.argv[2])if l.startswith('LEAF')]
for l in L:
    R=[list(map(int,x.split()))for x in l.split('|')[1:]];assert len(R)==s
    # seats: (couple, slot) -> place, slot of a swapped week is 0 or 1; unknown bit z[c,w]: which mate takes slot 0
    eq=[];sl=[]
    for r in R:
        d=[];i=0
        for w in range(nw):
            for k in range(1 if fix[w]else 2):assert place[r[i]][0]==w;d.append((w,k,r[i]));i+=1
        sl.append(d)
    for i,j in itertools.combinations(range(s),2):
        g=[(w,k^k2)for w,k,p in sl[i]for w2,k2,q in sl[j]if w==w2 and M.get((p,q),0)==1];two=sum(M.get((p,q),0)==2 for w,k,p in sl[i]for w2,_,q in sl[j]if w==w2)
        assert len(g)+2*two==2,'meetings'
        if g:
            m=0
            for w,_ in g:m^=1<<(i*nw+w)|0;m^=1<<(j*nw+w)
            eq.append((m,1^g[0][1]^g[1][1]))
    piv={}
    for m,r in eq:
        while m:
            p=m.bit_length()-1
            if p not in piv:piv[p]=(m,r);break
            m^=piv[p][0];r^=piv[p][1]
        else:assert r==0,'equations'
    z=[0]*(s*nw)
    for p in sorted(piv):m,r=piv[p];z[p]=r^(sum(z[q]for q in range(p)if m>>q&1)&1)
    sc=Counter();nights=Counter()
    for w in range(nw):
        for im in((0,)if fix[w]else(0,1)):                      # a kept week, or a week and its image
            sit=[];seen=Counter()
            for i in range(s):
                for w2,k,p in sl[i]:
                    if w2!=w:continue
                    x=z[i*nw+w]^k^im
                    if place[p][2]:sit+=[((i,0),p,0),((i,1),p,0)]
                    elif fix[w]:sit+=[((i,x),p,0),((i,1-x),p,1)]        # a block and its image
                    else:sit.append(((i,x),p,0))
            for v,_,_ in sit:seen[v]+=1
            assert len(seen)==2*s and max(seen.values())==1,'seats'
            deg=Counter()
            def score(a,b):sc[frozenset((a,b))]+=1;deg[a]+=1;deg[b]+=1
            for(a,p,h),(b,q,h2)in itertools.combinations(sit,2):
                if place[p][1]!=place[q][1]or h!=h2:continue
                if a[0]==b[0]:
                    if place[p][2]and place[p][4]:score(a,b)
                elif place[p][2]:
                    m=M.get((p,q),0)
                    if m==2 or m==1 and(a[1]^z[a[0]*nw+w])==(b[1]^z[b[0]*nw+w]):score(a,b)
                elif M.get((p,q),0):score(a,b)
            for v,p,_ in sit:
                for x in range(f):
                    if place[p][7]>>x&1:score(v,('F',x))
            for v in seen:nights[v,deg[v]]+=1
    ev=[('F',x)for x in range(f)]+[(i,k)for i in range(s)for k in(0,1)]
    bad=[p for p in itertools.combinations(ev,2)if sc[frozenset(p)]!=1 and not(p[0][0]=='F'and p[1][0]=='F')];assert not bad,bad[:4]
    if low:assert all(nights[v,1]==1==nights[v,2]for v in ev[f:])
    good+=1
print(len(L),'solutions,',good,'are whole seasons in which every couple scores exactly once')
