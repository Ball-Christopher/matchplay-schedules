"""Input for routes.cpp for any (f,F) with stage1 arrangements: blocks of the representative weeks and
the special axes. mkroutes.py f F case -> one job per split of the all-mover foursomes in fixed weeks."""
import sys,itertools
from collections import Counter
from surplus import cases
from stage1 import arrange
from stage2 import decomps
from surplus import place
def jobs(f,F,c,ret=False):
    E=place(f,cases()[c]);ax=lambda v:(v-f)//2;P=Counter();S=Counter();X=Counter();d=Counter();N=(25-f)//2
    for a,b in E:
        if b<f:continue
        if a<f:X[a,ax(b)]+=1
        elif ax(a)==ax(b):S[ax(a)]+=2
        else:P[tuple(sorted((ax(a),ax(b))))]+=1
        for v in(a,b):
            if v>=f:d[ax(v)]+=1
    n=max(d,default=-1)+1
    o=sorted(range(n),key=lambda i:(-sum(X[x,i]for x in range(f)),-S[i],-d[i],[-P[tuple(sorted((i,j)))]for j in range(n)]))
    out=[];meta=[]
    for arr in arrange(f,F,E):
        wk=[]
        for pr,tr,qs in arr[0]:
            b=[];m=lambda g:sum(1<<v for v in g)
            # block = free axis seats, mates per seat, mask of fixed bowlers, type (2 pair, 3 trio, 4 foursome)
            b.append((0,2,m(pr),2)if pr else(1,2,0,2))
            if len(tr)==3:b.append((0,2,m(tr),3))
            if len(tr)==1:b.append((1,2,m(tr),3))
            for q in qs:
                b.append(((4-len(q))//2,2,m(q),4))
            wk.append((b,5-len(qs)))
        mv=[]
        for tr,qs in arr[1]:
            b=[(2,1,0,2),(3-len(tr),1,sum(1<<v for v in tr),3)];used=set(tr)
            for q in qs:
                if 4-len(q):b.append((4-len(q),1,sum(1<<v for v in q),4))
                used|=set(q)
            for v in range(f):
                if v not in used:b.append((3,1,1<<v,4))
            k=5-len(qs)-sum(v not in used for v in range(f));b+=[(4,1,0,4)]*k;mv.append(b)
        for nm in itertools.product(*[range(k//2+1)for _,k in wk]):
            w=[('F',b+[(4,1,0,4)]*z+[(2,2,0,4)]*(k-2*z))for(b,k),z in zip(wk,nm)]+[('M',b)for b in mv]
            fixS=sum(cap for t,b in w if t=='F'for cap,mt,_,_ in b if mt==2);tot=N+sum(S.values())//2
            if tot<fixS or(tot-fixS)%2:continue
            D=set()
            for t,ab,pa in decomps(E):
                rq=[]
                for vs,ty in[(t,4),(ab,4)]+[(p,3)for p in pa]:
                    q=[0]*n
                    for v in vs:
                        if v>=f:q[o.index(ax(v))]+=1
                    rq.append((ty,sum(1<<v for v in vs if v<f),*q))
                D.add(tuple(rq))
            L=[f'JOB {c} {f} {F} {N} {n} {len(w)}']
            for i in o:L.append(f'{d[i]//2} {S[i]//2} '+' '.join(str(X[x,i]//2)for x in range(f)))
            L.append(' '.join(str(P[tuple(sorted((o[i],o[j])))]//2)for i in range(n)for j in range(i)))
            for t,b in w:L.append(f'{int(t=="F")} {len(b)} '+'  '.join('%d %d %d %d'%x for x in b))
            L.append(str(len(D)))
            for rq in sorted(D):
                L.append(str(len(rq)))
                for q in rq:L.append(' '.join(map(str,q)))
            out.append('\n'.join(L));meta.append((arr,o,w))
    return(out,meta,E)if ret else out
if __name__=='__main__':
    f,F=int(sys.argv[1]),int(sys.argv[2])
    for c in([int(sys.argv[3])]if len(sys.argv)>3 else range(len(cases()))):
        if place(f,cases()[c]) is not None:
            for j in jobs(f,F,c):print(j)
