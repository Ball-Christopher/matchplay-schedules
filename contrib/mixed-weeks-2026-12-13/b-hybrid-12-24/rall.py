"""rall.py v a2 a3 a4 order cpu_per_branch [seed] [maxfixed]: rscan over every point/week cycle type of that order."""
import sys, json, math
from rscan import run, check
v=int(sys.argv[1]);mix=tuple(map(int,sys.argv[2:5]));m=int(sys.argv[5]);tl=float(sys.argv[6]);seed=int(sys.argv[7]) if len(sys.argv)>7 else 0
mf=int(sys.argv[8]) if len(sys.argv)>8 else v//2; R=sum(mix); D=[d for d in range(m,0,-1) if m%d==0]
def types(n,D):
    if len(D)==1: yield [1]*n; return
    for k in range(n//D[0],-1,-1):
        for r in types(n-k*D[0],D[1:]): yield [D[0]]*k+r
for pc in types(v,D):
    if math.lcm(*pc)!=m or pc.count(1)>mf: continue
    for wc in types(R,D):
        L=[]; r,W=run(v,mix,pc,wc,tl,seed,L.append)
        if r!='UNSAT-trivial': print(v,mix,pc,wc,r,sum('TIMEOUT' in l for l in L),'open of',L[0].split()[-1] if L else 0,flush=True)
        if W:
            check(v,mix,W);fn=f"raw/v{v}_{'-'.join(map(str,mix))}_{'.'.join(map(str,pc))}_{'.'.join(map(str,wc))}_s{seed}.json"
            json.dump({'v':v,'mix':mix,'weeks':W,'aut':[pc,wc]},open(fn,'w'));print('FOUND',fn,flush=True)
print('ALL DONE',*sys.argv[1:],flush=True)
