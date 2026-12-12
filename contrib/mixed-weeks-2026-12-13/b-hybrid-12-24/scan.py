"""Scan automorphism types. usage: scan.py v a2 a3 a4 order cpu_per_case [seed] : every generator of exactly that order."""
import sys, json, os, math
from orbsat import solve, check
v=int(sys.argv[1]);mix=tuple(map(int,sys.argv[2:5]));m=int(sys.argv[5]);tl=float(sys.argv[6]);seed=int(sys.argv[7]) if len(sys.argv)>7 else 0
R=sum(mix); D=[d for d in range(m,0,-1) if m%d==0]
def types(n,D):
    if len(D)==1: yield [D[0]]*(n//D[0]) if n%D[0]==0 else None; return
    for k in range(n//D[0],-1,-1):
        for r in types(n-k*D[0],D[1:]):
            if r is not None: yield [D[0]]*k+r
for pc in types(v,D):
    if pc is None or math.lcm(*pc)!=m or pc.count(1)>v//2+1: continue
    for wc in types(R,D):
        if wc is None: continue
        r,W,n=solve(v,mix,pc,wc,tl,seed,'xc',True)
        if r!='UNSAT-trivial': print(v,mix,pc,wc,r,n,flush=True)
        if W:
            check(v,mix,W); f=f"raw/v{v}_{'-'.join(map(str,mix))}_{'.'.join(map(str,pc))}_{'.'.join(map(str,wc))}_s{seed}.json"
            json.dump({'v':v,'mix':mix,'weeks':W,'aut':[pc,wc]},open(f,'w'));print('FOUND',f,flush=True)
print('SCAN DONE',*sys.argv[1:],flush=True)
