"""One named action, long run. usage: one.py v a2 a3 a4 GROUP pointcombo weekcombo cpu seed"""
import sys,json
from gscan import setup,build
from orbgrp import run_group
from orbsat import check
a=sys.argv;v=int(a[1]);mix=tuple(map(int,a[2:5]));G,acts=setup(a[5]);pcb=tuple(map(int,a[6].split(',')));wcb=tuple(map(int,a[7].split(',')))
P,pc=build(G,acts,pcb);Wk,wc=build(G,acts,wcb);R=sum(mix)
c=[(p,tuple(range(R))) for p in pc]+[(tuple(range(v)),w) for w in wc]
r,W=run_group(v,mix,[(tuple(P[g]),tuple(Wk[g])) for g in G],float(a[8]),int(a[9]),lambda s:print(s,flush=True),c)
print(*a[1:],r,flush=True)
if W:
    check(v,mix,W);json.dump({'v':v,'mix':mix,'weeks':W,'group':a[5]},open(f"raw/v{v}_{'-'.join(map(str,mix))}_{a[5]}_{a[6].replace(',','.')}_{a[7].replace(',','.')}_s{a[9]}.json",'w'));print('FOUND',flush=True)
