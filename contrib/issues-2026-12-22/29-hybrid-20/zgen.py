"""List 20-bowler 1/3/4 eight-week groupings with a given symmetry group by exact cover on orbits.
usage: zgen.py GROUP cpu seed out.txt [maxweekgroups=7] [only pcb;wcb]   One line per draw: 8 weeks '|', 20 group digits each."""
import sys,random,subprocess,time,os
from gscan import setup,build,comb
from orbgrp import model
name=sys.argv[1];tl=sys.argv[2];seed=int(sys.argv[3]);out=open(sys.argv[4],'a');rnd=random.Random(seed)
G,acts=setup(name);tot=0
for pcb in comb(acts,20,20,0):
    P,_=build(G,acts,pcb)
    if len({tuple(x) for x in P.values()})<len(G): continue
    for wcb in comb(acts,8,99,0):
        if len(sys.argv)>5 and f'{pcb};{wcb}'.replace(' ','')!=sys.argv[5]: continue
        Wk,_=build(G,acts,wcb);t=time.time();M=model(20,(1,3,4),[(tuple(P[g]),tuple(Wk[g])) for g in G])
        if not M: continue
        orbs,items,cn,req,bad=M
        if len(items)>192: print(pcb,wcb,'items',len(items));continue
        oi={}
        ip=list(range(len(items)));rnd.shuffle(ip)
        for i,l in enumerate(items):
            for o in l: oi.setdefault(o-1,[]).append(ip[i])
        keep=[o for o in range(len(orbs)) if o not in bad];rnd.shuffle(keep)
        r=subprocess.run(['./fx',tl],input=f'{len(items)} {len(keep)}\n'+'\n'.join(f"{len(oi[o])} {' '.join(map(str,oi[o]))}" for o in keep),capture_output=True,text=True).stdout.split('\n')
        n=k=0
        for l in r:
            if l.startswith('SOL'):
                W=[[] for _ in range(8)]
                for x in l.split()[1:]:
                    for b,w in orbs[keep[int(x)]]: W[w].append(b)
                n+=1
                if max(map(len,W))>7: continue
                k+=1;row=[]
                for w in W:
                    a=['?']*20
                    for i,b in enumerate(w):
                        for p in b:a[p]=str(i)
                    row.append(''.join(a))
                out.write('|'.join(row)+'\n')
        tot+=k;print(name,[acts[i][0] for i in pcb],pcb,[acts[i][0] for i in wcb],wcb,'opts',len(keep),'items',len(items),r[-2],'| sols',n,'usable',k,flush=True)
print('total',tot)
