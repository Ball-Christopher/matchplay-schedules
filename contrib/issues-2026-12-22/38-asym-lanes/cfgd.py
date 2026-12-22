"""Templates with one extra lane pair (sym.cpp, DUMMY=4): v real bowlers and four empty seats. In a full week the empty seats sit together;
in each of T trio weeks four trios hold one each. One symmetry of order p (2 or 3) fixing f bowlers and moving dc cycles of empty seats.
usage: cfgd.py outdir v R p f dc T"""
import sys
from itertools import combinations_with_replacement as cwr
out=sys.argv[1]; v,R,p,f,dc,TT=map(int,sys.argv[2:]); n=(v-f)//p; assert n*p+f==v; df=4-p*dc; ex=1 if v==24 else 2
V=v+4
def act(t,x):
    if x<n*p: return x//p*p+(x%p+t)%p
    if x<v+dc*p and x>=v: y=x-v; return v+y//p*p+(y%p+t)%p
    return x
RC=[[i*p+j for j in range(p)] for i in range(n)]; RF=list(range(n*p,v)); DC=[[v+i*p+j for j in range(p)] for i in range(dc)]; DF=list(range(v+dc*p,V))
# kinds: (real cycles, real fixed, dummy cycles, dummy fixed, moved?)
K=[(0,4,0,0,0),(0,3,0,1,0),(4,0,0,0,1),(3,0,1,0,1)]+([(2,0,0,0,0),(1,2,0,0,0),(1,1,0,1,0)] if p==2 else [(1,1,0,0,0),(1,0,0,1,0)])
def types(full):
    r=[]; tot=(n,f,0 if full else dc,0 if full else df)
    def rec(i,left,ch):
        if i==len(K):
            if not any(left): r.append(tuple(ch))
            return
        c=0
        while all(c*K[i][j]<=left[j] for j in range(4)):
            rec(i+1,tuple(left[j]-c*K[i][j] for j in range(4)),ch+[c]); c+=1
    rec(0,tot,[]); return r
def part(t,full):
    rc=[x[:] for x in RC]; rf=RF[:]; d=[x[:] for x in DC]; e=DF[:]; B=[]
    for k,c in zip(K,t):
        for _ in range(c):
            cy=[rc.pop() for _ in range(k[0])]+[d.pop() for _ in range(k[2])]
            if k[4]: B+=[[x[j] for x in cy] for j in range(p)]
            else: B.append(sum(cy,[])+[rf.pop() for _ in range(k[1])]+[e.pop() for _ in range(k[3])])
    if full: B.append(list(range(v,V)))
    assert sorted(x for b in B for x in b)==list(range(V)); return B
F=[(1,t) for t in types(True)]; S=[(0,t) for t in types(False)]; cnt=0
base={1:[list(range(i,i+4)) for i in range(0,V,4)],0:None}
b=[[v+i] for i in range(4)]; r=list(range(v))
for i in range(4): b[i]+=[r.pop() for _ in range(3)]
base[0]=b+[r[i:i+4] for i in range(0,len(r),4)]
for m in range(1,R//p+1):
  for mt in range(0,TT//p+1):
    if mt>m: continue
    g=R-p*m; gt=TT-p*mt
    if gt>g: continue
    for a in cwr(F,g-gt):
        for c in cwr(S,gt):
            ch=list(a)+list(c); ff=0; own=0
            for full,t in ch:
                for k,q in zip(K,t): ff+=q*(k[1]*(k[1]-1)//2); own+=q*k[0]*(not k[4])
            if ff>f*(f-1+ex)/2 or (p>ex+1 and ff<f*(f-1)/2) or own>n*(1+ex): continue
            cnt+=1; name=f'{out}/{v}d_p{p}_f{f}_dc{dc}_T{TT}_m{m}-{mt}_'+'.'.join(('F' if x else 'T')+''.join(map(str,t)) for x,t in ch)+'.txt'
            with open(name,'w') as o:
                o.write(f'{V} {R} {p}\n')
                for t in range(p): o.write(' '.join(str(act(t,x)) for x in range(V))+'\n'+' '.join(str(w//p*p+(w%p+t)%p if w<m*p else w) for w in range(R))+'\n')
                o.write(f'{m+g}\n'); w8=lambda w,B: o.write(f'{w}  '+'  '.join(' '.join(map(str,x)) for x in B)+'\n')
                for i in range(m): w8(i*p,base[0 if i<mt else 1])
                for i,(x,t) in enumerate(ch): w8(m*p+i,part(t,x))
print(v,R,'p',p,'f',f,'dc',dc,'T',TT,'templates',cnt)
