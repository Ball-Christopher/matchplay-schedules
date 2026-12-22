"""Positive controls for route.cpp from published draws: the job (sizes only) of one of their symmetries of order two, and the draw's
own routes. usage: uv run -q --with pynauty python control.py DRAW f F OUT   -> OUT.job, OUT.known"""
import sys,itertools
from autos import load,group,elements
n,W=load(sys.argv[1]);f,F=int(sys.argv[2]),int(sys.argv[3]);r,nb=group(n,W);V=n+nb+len(W)
for g in sorted(elements([tuple(x)for x in r[0]],V)):
    if all(g[g[i]]==i for i in range(V))and sum(g[i]==i for i in range(n))==f and sum(g[i]==i for i in range(n+nb,V))==F:break
else:sys.exit('no such symmetry')
fx={v:i for i,v in enumerate(i for i in range(n)if g[i]==i)};cp=[(i,g[i])for i in range(n)if g[i]>i];ix={v:c for c,p in enumerate(cp)for v in p}
wk=[(i,g[n+nb+i]-n-nb)for i in range(len(W))];keep=[i for i,j in wk if i==j]+[i for i,j in wk if i<j];jb=[];route=[[]for _ in cp];np=0
for i in keep:
    kept=g[n+nb+i]==n+nb+i;B=[];done=set()
    for b in W[i]:
        im=tuple(sorted(g[v]for v in b))
        if b in done:continue
        m=sum(1<<fx[v]for v in b if v in fx);mv=[v for v in b if v not in fx]
        if not mv:continue
        if im==b:B.append((1,len(mv)//2,1,m,mv[::1]))
        else:
            if kept:done.add(im)
            B.append((0,len(mv),0,m,mv))
    B.sort(key=lambda x:x[:4]);jb.append(f'{int(kept)} {len(B)}')
    for inv,cap,own,m,mv in B:
        jb.append(f' {inv} 1 {cap} {own} 0 0 {m}  '+(f'1 0 0 {2 if inv else 1}'if cap>1 else'0'))
        for c in(sorted({ix[v]for v in mv})if inv else[ix[v]for v in mv]):route[c].append(np)
        np+=1
s=len(cp);open(sys.argv[4]+'.job','w').write('\n'.join([f'JOB control 0{f} {s} {len(keep)}'.replace('control 0','control ')]+jb)+'\n')
open(sys.argv[4]+'.known','w').write('\n'.join(' '.join(map(str,r))for r in route)+'\n')
