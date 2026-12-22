"""Turn a LEAF of a control job (no surplus couples) back into a draw and check every couple meets once.
lift.py job.txt leaves.out n_deleted"""
import sys,itertools
from collections import Counter
job=open(sys.argv[1]).read().split('\n');h=job[0].split();f,F,N=map(int,h[2:5]);wk=[];b0=0
for l in job[1:1+int(h[6])]:
    a=list(map(int,l.split()));wk.append((a[0],[(b0+i,*a[2+4*i:6+4*i])for i in range(a[1])]));b0+=a[1]
ok=0;leaves=[l for l in open(sys.argv[2])if l.startswith('LEAF')]
for leaf in leaves:
    R=[list(map(int,x.split()))for x in leaf.split('|')[1:]]
    # signs by propagation over GF(2): brute elimination
    var={};eq=[]
    info={b:(t,cap,mt,fx)for t,bs in wk for b,cap,mt,fx,ty in bs};week={b:i for i,(t,bs)in enumerate(wk)for b,*_ in bs}
    for i,r in enumerate(R):
        for b in r:
            if info[b][2]==1:var[i,b]=len(var)
        for x,y in itertools.combinations(r,2):
            if week[x]==week[y]:eq.append((1<<var[i,x]|1<<var[i,y],1))
    for i,j in itertools.combinations(range(N),2):
        c=[b for b in R[i]if b in R[j]and info[b][2]==1]
        if len(c)==2:m=0;[m:=m^(1<<var[i,b])^(1<<var[j,b])for b in c];eq.append((m,1))
    piv={}
    for m,r in eq:
        while m:
            p=m.bit_length()-1
            if p not in piv:piv[p]=(m,r);break
            m^=piv[p][0];r^=piv[p][1]
        else:assert r==0
    val={}
    for p in range(len(var)):
        if p in piv:
            m,r=piv[p]
            for q in range(p):
                if m>>q&1:r^=val[q]
            val[p]=r
        else:val[p]=0
    draw=[]
    for t,bs in wk:
        A=[];C=[]
        for b,cap,mt,fx,ty in bs:
            g=[('F',x)for x in range(f)if fx>>x&1];g2=g[:]
            for i in range(N):
                if b in R[i]:
                    if mt==2:g+=[(i,0),(i,1)]
                    else:s=val[var[i,b]];g.append((i,s));g2.append((i,1-s))
            A.append(g)
            if mt==1:(A if t else C).append(g2)
            else:C.append(g)
        draw+=[A]if t else[A,C]
    cnt=Counter(frozenset(p)for w in draw for g in w for p in itertools.combinations(g,2))
    every=[('F',x)for x in range(f)]+[(i,s)for i in range(N)for s in(0,1)]
    for w in draw:
        seen=[v for g in w for v in g];assert len(seen)==len(set(seen))
    miss=[p for p in itertools.combinations(every,2)if cnt[frozenset(p)]!=1 and not(p[0][0]=='F'and p[1][0]=='F')]
    assert not miss,miss[:3];ok+=1
print(len(leaves),'leaves,',ok,'are complete draws: every couple shares a group once (couples of two fixed bowlers sit in the omitted all-fixed group)')
