"""Everything seat.cpp leaves open about the shape of the season: which mover-only components the fixed weeks hold (kept by the
symmetry, or swapped in twos) and which scored shapes the swapped weeks hold, so that the season has one of the 14 patterns
and every swapped couple's own match is scored once. One job per line block, for route.cpp.
usage: jobs.py f F seatfile [stat] ; a couple is one unit; a place = a seat type in a block:
 week kept? units inner d1 d2 fixedmask, then the matches between places of a block"""
import sys,itertools
from collections import Counter
PT=[(12,5,10,'SD'),(12,6,9,'PD'),(13,1,12,'SSS'),(13,2,11,'SSP'),(13,3,10,'S4D'),(13,4,9,'SCD'),(13,3,10,'SPP'),(13,4,9,'4PD'),(13,5,8,'CPD'),(13,4,9,'PPP'),(13,4,9,'SDDD'),(13,5,8,'PDDD'),(15,2,11,'SD'),(15,3,10,'PD')]
def parse(l):
    r=[]
    for w in l.split('|'):
        t=w.split();r.append((int(t[0]),[(x[0],[int(c)for c in x[1:x.index(':')]],int(x[x.index(':')+1:]))for x in t[1:]]))
    return r
ED=[(0,1),(0,2),(1,2),(0,3),(1,3),(2,3)]
def used(wk):
    P=ph=tr=0;part=Counter();cp=inn=Q=0
    for sh,cs in wk:
        for t,v,g in cs:
            if t=='P':P+=1
            elif t=='T':ph+=g>=0;tr+=g<0
            elif t=='C':ph+=g;tr+=1-g;cp+=1;inn+=1-g
            elif t=='Q':
                n=bin(g).count('1');d=Counter(x for i,e in enumerate(ED)if g>>i&1 for x in e)
                if n<6:part['D'if n==5 else('P'if min(d.values())==1 else'C')if n==4 else'S'if max(d.values())==3 else'4']+=1
            else:
                cp+=1;inn+=g in(0,1,3,4)
                if g:part['DDPPSSC'[g-1]]+=1
    return P,ph,tr,part,cp,inn
INV={'full':2,'D':1,'C0':0,'C1':2,'4':1}  # own matches scored in a kept four made of two couples
def msplit(items,k):  # multisets handled by product then dedupe
    return itertools.product(items,repeat=k)
def jobs(f,F,line):
    wk=parse(line);s=(37-f)//2;O=(13-F)//2;P,ph,tr,part,cp,inn=used(wk);odd=max(w[0]for w in wk);out=set()
    for a,b,c,pp in PT:
        o=1 if a==12 else 2 if a==15 else 0
        if o!=odd:continue
        lp=Counter(pp);lp.subtract(part)
        if min(lp.values())<0 or ph>b or tr>c:continue
        lp=Counter({k:v for k,v in lp.items()if v});
        # partial fours in twos: in swapped weeks or as swapped fours of a fixed week
        tw=[k for k in lp if lp[k]>=2]
        opts=[(None,lp)]+[(k,lp-Counter({k:2}))for k in tw]
        # paths left: path twins (0,3,7), swapped weeks
        for tk,rest in opts:
            if any(k in'SP'for k in rest):continue          # a star or paw of movers only is never kept
            kept=[]
            for k in rest.elements():kept.append(('C0','C1')if k=='C'else(k,))
            for kp in set(tuple(sorted(x))for x in itertools.product(*kept)):
                left=[];
                for sh,cs in wk:
                    p={0:1,1:0,2:3}[sh]-sum(x[0]=='P'for x in cs);t={0:1,1:3,2:1}[sh]-sum(x[0]in'TC'for x in cs);m={0:8,1:7,2:7}[sh]-sum(x[0]in'QR'for x in cs);left.append((p,t,m))
                if any(t%2 for _,t,_ in left):continue
                # swapped weeks: number of paths; twin of the partial
                for tt in range(sum(t//2 for _,t,_ in left)+1):    # path twins in fixed weeks
                    mp=b-ph-2*tt
                    if mp<0 or mp%2 or mp//2>O:continue
                    mp//=2                                        # swapped weeks whose trio is a path
                    twp=[None]if tk is None else['fix']+[('v',q)for q in(0,1)]+[('m',q)for q in(0,1)]  # partial with a fixed bowler / movers only, in a week whose trio is a triangle / path
                    for where in twp:
                        if where and where!='fix':
                            if where[1]and not mp or not where[1]and mp==O:continue
                            if where[0]=='m'and f==8:continue
                        # fixed weeks: pairs kept, fours kept
                        def rec(i,kpl,twl,ttl,sel,inner):
                            if inner>s:return
                            if i==F:
                                if kpl or twl or ttl or inner!=s:return
                                yield tuple(sel);return
                            p,t,m=left[i]
                            for pk in range(p%2,p+1,2):
                                for q in range(min(t//2,ttl)+1):
                                    for h in(0,1)if twl else(0,):
                                        for sub in set(tuple(sorted(x))for n in range(len(kpl)+1)for x in itertools.combinations(kpl,n)):
                                            for z in range(m%2,m+1,2):
                                                if z<len(sub)or(m-z)//2<h:continue
                                                r=list(kpl)
                                                for x in sub:r.remove(x)
                                                yield from rec(i+1,tuple(r),twl-h,ttl-q,sel+[(pk,(p-pk)//2,q,t//2-q,z,sub,(m-z)//2,tk if h else None)],inner+pk+2*(z-len(sub))+sum(INV[x]for x in sub))
                        for sel in rec(0,kp,1 if where=='fix'else 0,tt,[],inn):
                            out.add((sel,mp,tk if where and where!='fix'else None,where if where!='fix'else None))
    return wk,s,O,sorted(out,key=repr)
def fmt(name,f,F,wk,s,O,job):
    """places and matches"""
    sel,mp,tk,where=job;W=[]
    def b4(k,v=0):  # four of single seats: units; v>0: with a fixed bowler of mask v scoring three
        if v:
            return{'full':([(3,0,0,0,v)],[(0,0)]),'S':([(3,0,1,0,v)],[]),'P':([(1,0,1,0,v),(2,0,0,1,v)],[(1,1)]),'D':([(1,0,0,0,v),(2,0,0,1,v)],[(0,1)])}[k]
        return{'full':([(4,0,0,0,0)],[(0,0)]),'S':([(1,0,0,0,0),(3,0,1,0,0)],[(0,1)]),'P':([(1,0,0,0,0),(2,0,0,1,0),(1,0,1,0,0)],[(0,1),(1,1),(0,2)]),'D':([(2,0,0,0,0),(2,0,0,1,0)],[(0,0),(0,1)])}[k]
    TRI=([(3,0,0,1,0)],[(0,0)]);PATH=([(1,0,0,1,0),(2,0,1,0,0)],[(0,1)]);PAIR=([(2,0,1,0,0)],[(0,0)])
    KEPT={'full':([(2,1,0,0,0)],[(0,0,2)]),'D':([(1,0,0,1,0),(1,1,0,0,0)],[(0,1,2)]),'C0':([(2,0,0,1,0)],[(0,0,2)]),'C1':([(2,1,0,1,0)],[(0,0,1)]),'4':([(1,0,1,0,0),(1,1,0,1,0)],[(0,1,1)])}
    for(sh,cs),(pk,pt,q,tt,z,sub,nt,h)in zip(wk,sel):
        B=[]
        for t,v,g in cs:
            m=sum(1<<x for x in v)
            if t=='C':B.append((1,([(1,1-g,g,0,m)],[])if g else([(1,1,0,1,m)],[])))
            if t=='R':
                a,b=1<<v[0],1<<v[1]
                B.append((1,([[(1,1,0,0,a|b)],[(1,1,0,0,a|b)],[(1,0,0,1,a|b)],[(1,1,0,1,a)],[(1,1,0,1,b)],[(1,0,1,0,a)],[(1,0,1,0,b)],[(1,0,0,1,a|b)]][g],[])))
        B+=[(1,([(1,1,1,0,0)],[]))]*pk+[(0,PAIR)]*pt+[(0,PATH)]*q+[(0,TRI)]*tt
        B+=[(1,KEPT[x])for x in sub]+[(1,KEPT['full'])]*(z-len(sub))+([(0,b4(h))]if h else[])+[(0,b4('full'))]*(nt-bool(h))
        W.append((1,B))
    for i in range(O):
        path=i<mp;B=[(0,PAIR),(0,PATH if path else TRI)];h=None
        if where and((where[1]and i==0)or(not where[1]and i==mp)):h=where[0]
        out=[]
        vs=[(0,b4('full',1<<x))for x in range(f)]+[(0,b4('full'))]*(8-f)
        if h=='m':vs[f]=(0,b4(tk))
        W.append((0,B+vs,h=='v'))
    # a partial four with a fixed bowler: which fixed bowler
    res=[]
    for x in(range(f)if any(len(w)>2 and w[2]for w in W)else[None]):
        L=[f'JOB {name} {f} {s} {len(W)}']
        for w in W:
            B=list(w[1])
            if len(w)>2 and w[2]:B[2+x]=(0,b4(tk,1<<x))
            L.append(f'{w[0]} {len(B)}')
            for inv,(pl,cr)in B:L.append(f' {inv} {len(pl)} '+'  '.join(' '.join(map(str,p))for p in pl)+f'  {len(cr)} '+' '.join('%d %d %d'%(c if len(c)==3 else c+(1,))for c in cr))
        res.append('\n'.join(L))
    return res
if __name__=='__main__':
    f,F=int(sys.argv[1]),int(sys.argv[2]);n=0;h=Counter()
    for k,l in enumerate(open(sys.argv[3])):
        wk,s,O,js=jobs(f,F,l.strip());c=0
        for i,j in enumerate(js):
            for r in fmt(f'{k}.{i}',f,F,wk,s,O,j):
                c+=1
                if len(sys.argv)<5:print(r)
        n+=c;h[c>0]+=1
    print('seatings',dict(h),'jobs',n,file=sys.stderr)
