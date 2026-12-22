"""Templates for one symmetry of prime order p with f fixed bowlers (sym.cpp format). Foursomes kept by it in a week it fixes hold
4 fixed bowlers, or (p=2) one swapped pair + 2 fixed, or two swapped pairs, or (p=3) a 3-cycle + 1 fixed; the rest move in p-sets.
usage: cfgp.py outdir v R p f"""
import sys
ND=int(sys.argv[6]) if len(sys.argv)>6 else 0   # sixth argument: this many empty seats, the last fixed points (1 or 4)
DUM=ND>0
from itertools import combinations_with_replacement as cwr
out,v,R,p,f=sys.argv[1],*map(int,sys.argv[2:6]); n=(v-f)//p; assert n*p+f==v
act=lambda t,x: x if x>=n*p else x//p*p+(x%p+t)%p
def types():
    r=[]
    for a in range(f//4+1):
        for b in range(n+1):
            if 4*a+(2 if p==2 else 1)*b!=f or (b and p>3): continue
            for c in range(n//2+1 if p==2 else 1):
                k=n-b-2*c
                if k<0 or k%4: continue
                r.append((a,b,c,k//4))
    return r
def part(t):
    a,b,c,d=t; F=list(range(n*p,v)); C=[[i*p+j for j in range(p)] for i in range(n)]; B=[]
    for _ in range(a): B.append([F.pop() for _ in range(4)])
    for _ in range(b): B.append(C.pop()+[F.pop() for _ in range(4-p)])
    for _ in range(c): B.append(C.pop()+C.pop())
    for _ in range(d):
        q=[C.pop() for _ in range(4)]
        for j in range(p): B.append([x[j] for x in q])
    assert sorted(x for b in B for x in b)==list(range(v)); return B
T=types(); cnt=0
for m in range(0,R//p+1):
    g=R-p*m
    if f>=2:
        pass
    for ch in cwr(range(len(T)),g):
        # couples of fixed bowlers and swapped pairs must be coverable without too much surplus
        ex=1 if v in(24,28) and not (ND==1) and not (v==24 and ND==4) else 2; fr=f-ND
        if p==2:
            own=sum(T[i][1]+2*T[i][2] for i in ch)
            if own+0 > n*(1+ex): continue
        ff=sum(6*(T[i][0]-(ND==4 and T[i][0]>0))+(T[i][1] if p==2 else 0) for i in ch)
        if ND==4 and not 1<=sum(T[i][0]==0 for i in ch)<=(1 if v==28 else 2): continue
        if ff>fr*(fr-1+ex)/2+(ND==1)*99: continue
        # a moved week covers a fixed couple p times, so for p>ex+1 all fixed couples need fixed weeks
        if p>ex+1 and ff<fr*(fr-1)/2: continue
        name=f"{out}/{v}_p{p}_f{f}_m{m}_"+'.'.join(''.join(map(str,T[i])) for i in ch)+'.txt'
        with open(name,'w') as o:
            o.write(f'{v} {R} {p}\n')
            for t in range(p): o.write(' '.join(str(act(t,x)) for x in range(v))+'\n'+' '.join(str(w//p*p+(w%p+t)%p if w<m*p else w) for w in range(R))+'\n')
            o.write(f'{m+g}\n')
            base=[list(range(i,i+4)) for i in range(0,v,4)]
            for i in range(m): o.write(f'{i*p}  '+'  '.join(' '.join(map(str,b)) for b in base)+'\n')
            for k,i in enumerate(ch): o.write(f'{m*p+k}  '+'  '.join(' '.join(map(str,b)) for b in part(T[i]))+'\n')
        cnt+=1
print(v,R,'order',p,'fixed',f,'types',T,'templates',cnt)
