"""For each split into 8 foursome types (72 foursomes under the nine translations): all sets of nine disjoint foursomes,
and whether eight of them use every foursome once (weeks). Prints counts; writes week sets found."""
import sys
sys.setrecursionlimit(10000)
A=lambda x,y:(x%3+y%3)%3+3*((x//3+y//3)%3)
full=(1<<36)-1
for ln,l in enumerate(open(sys.argv[1])):
    v=list(map(int,l.split())); T=[v[4*i:4*i+4] for i in range(8)]
    B=[[p//9*9+A(p%9,h) for p in t] for t in T for h in range(9)]; M=[sum(1<<p for p in b) for b in B]
    by=[[i for i in range(72) if M[i]>>p&1] for p in range(36)]
    cls=[]
    def rec(u,c):
        if u==full: cls.append(sum(1<<i for i in c));return
        best=None
        for p in range(36):
            if not u>>p&1:
                o=[i for i in by[p] if not M[i]&u]
                if best is None or len(o)<len(best): best=o
                if not o:return
        for i in best: rec(u|M[i],c+[i])
    rec(0,[])
    cov=0
    for c in cls: cov|=c
    # exact cover of 72 by classes
    byb=[[c for c in cls if c>>i&1] for i in range(72)]; nod=0; res=[]
    def ex(u,ch):
        global nod
        nod+=1
        if len(res)>=1000 or nod>300000:return
        if u==(1<<72)-1: res.append(ch);return
        best=None
        for i in range(72):
            if not u>>i&1:
                o=[c for c in byb[i] if not c&u]
                if best is None or len(o)<len(best):best=o
                if not o:return
        for c in best: ex(u|c,ch+[c])
    if cov==(1<<72)-1: ex(0,[])
    print(ln,'cover',v[32],'types/layers',[''.join(str(p//9) for p in t) for t in T],'parallel classes',len(cls),'foursomes in one',bin(cov).count('1'),'nodes',nod,'resolutions',len(res),flush=True)
