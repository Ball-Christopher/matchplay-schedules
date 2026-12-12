"""Order-3 automorphism, exhaustive over the shape of the first fixed week.
usage: o3.py v a2 a3 a4 f weekcycles cpu seed   (f = fixed bowlers, 0..2). Cycles in the fixed week are normalised by rotation."""
import sys, os, json
from orbsat import solve, check
v=int(sys.argv[1]);mix=tuple(map(int,sys.argv[2:5]));f=int(sys.argv[5]);wc=list(map(int,sys.argv[6].split(',')));tl=float(sys.argv[7]);seed=int(sys.argv[8])
c=(v-f)//3; w=sum(wc)-wc.count(1); pc=[3]*c+[1]*f
def parts(n,mx=4):
    if n==0: yield []; return
    for k in range(min(n,mx),0,-1):
        for r in parts(n-k,k): yield [k]+r
heads=[[]] if f==0 else ([[('c',1)]] if f==1 else [[('d',0)],[('c',2)]])   # f=2: double f1f2, or each with a whole cycle
for h in heads:
    for k in range(5):
        pass
    used=0;F0=[]
    if f==1: F0=[f'{w}:0,1,2,{3*c}'];used=1
    if f==2:
        if h[0][0]=='d':F0=[f'{w}:{3*c},{3*c+1}']
        else:
            if wc.count(1)==1: continue     # the double f1f2 needs a fixed week
            F0=[f'{w}:0,1,2,{3*c}',f'{w}:3,4,5,{3*c+1}'];used=2
    for p in parts(c-used):
        if (p.count(2) and not mix[0]) or (4 in p and not mix[2]) or ((3 in p or 1 in p) and not mix[1]): continue
        if f==2 and h[0][0]=='d' and mix[0]==1 and 4*p.count(4)*1==0 and 2*p.count(2)==c and mix[1]==0: continue # uniform doubles week
        F=list(F0);i=used
        for k in p:
            F.append(f'{w}:'+','.join(map(str,([3*i,3*i+1,3*i+2] if k==1 else [3*(i+j) for j in range(k)]))));i+=k
        os.environ['FORCE']=';'.join(F)
        try: r,W,n=solve(v,mix,pc,wc,tl,seed,'xc',True)
        except AssertionError as e: print('bad',e);continue
        print(v,mix,pc,wc,p,h,r,flush=True)
        if W:
            check(v,mix,W);fn=f"raw/v{v}_{'-'.join(map(str,mix))}_o3f{f}_{'.'.join(map(str,wc))}_{'.'.join(map(str,p))}_s{seed}.json"
            json.dump({'v':v,'mix':mix,'weeks':W,'aut':[pc,wc]},open(fn,'w'));print('FOUND',fn,flush=True)
