"""More 20-bowler 1/3/4 eight-week draws under Z2xZ2 (random seeds), each tested for wraps on 6 lane pairs and exact lanes on 7."""
import sys,json,subprocess,os
from gscan import setup,build,comb
from orbgrp import run_group
from orbsat import check
G,acts=setup('Z2^2');best=99
for seed in range(int(sys.argv[1]),int(sys.argv[2])):
    for pcb,wcb in (((0,)*5,(0,1,4,4)),((0,)*5,(0,2,4,4))):
        P,_=build(G,acts,pcb);Wk,_=build(G,acts,wcb)
        r,W=run_group(20,(1,3,4),[(tuple(P[g]),tuple(Wk[g])) for g in G],6,seed,lambda s:None)
        if not W: print(seed,wcb,r,flush=True);continue
        check(20,(1,3,4),W);f=f'raw/w20_{seed}_{wcb[1]}.json';json.dump({'v':20,'mix':(1,3,4),'weeks':W},open(f,'w'))
        for n in (6,7):
            t=subprocess.run([sys.executable,'lanes.py',f,str(n),f.replace('.json',f'_{n}.json'),'10','Z2xZ2 acting freely on the bowlers (weeks 4+2+1+1), exact cover (gscan.py, wraps20.py); lanes by CP-SAT'],capture_output=True,text=True).stdout.split('\n')[0]
            print(seed,wcb,[''.join(str(len(b)) for b in w) for w in W][::2],n,t,flush=True)
