"""All actions of Z2^2 or Z4 that pass the involution counts (README), up to automorphisms of the group, each finished with enumg.py.
usage: sweep.py GROUP cpu_per_branch out.txt [list]"""
import sys,subprocess,itertools
from gscan import setup,comb,build,mul
name,tl,fn=sys.argv[1:4];G,acts=setup(name);e=tuple(range(len(G[0])));inv2=[g for g in G if g!=e and mul(g,g)==e];jobs=[]
fix=lambda D,g:sum(D[g][i]==i for i in range(len(D[g])))
sym=[{0:0,**{i+1:p[i] for i in range(3)},4:4} for p in itertools.permutations((1,2,3))] if name=='Z2^2' else [{i:i for i in range(9)}]
for pcb in comb(acts,20,20,0):
    P,_=build(G,acts,pcb)
    if len({tuple(x) for x in P.values()})<len(G): continue
    if not all(fix(P,h) in (0,2,4,6) for h in inv2): continue
    for wcb in comb(acts,8,99,0):
        W,_=build(G,acts,wcb)
        if any(fix(W,h)<2 or (fix(W,h)==8 and fix(P,h)) for h in inv2): continue
        k=(pcb,wcb)
        if min((tuple(sorted(s[i] for i in pcb)),tuple(sorted(s[i] for i in wcb))) for s in sym)!=k: continue
        jobs.append(k)
print(name,'actions to do',len(jobs),flush=True)
if len(sys.argv)>4: print(jobs);sys.exit()
for p,w in jobs:
    r=subprocess.run([sys.executable,'enumg.py',name,tl,'1',fn,','.join(map(str,p)),','.join(map(str,w))],capture_output=True,text=True)
    print(r.stdout.strip() or f"{name} {p} {w} NO MODEL (some couple or place has no option)" if 'NoneType' in r.stderr or r.stdout else r.stderr[-300:],flush=True)
