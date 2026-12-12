"""As f20.py but also fixes the second fixed week's composition. Whole-cycle trios: 20 trios = 2 (mod 3) and each 3-cycle's own couples are used
once, so exactly two whole-cycle trios in the two fixed weeks. usage: f20b.py cpu seed"""
import os,sys,json,itertools
from orbsat import solve,check
tl=float(sys.argv[1]);seed=int(sys.argv[2]);pc=[3]*6+[1,1];wc=[3,3,1,1];mix=(1,3,4)
def setparts(l):
    if not l: yield [];return
    a=l[0]
    for k in range(0,4):
        for c in itertools.combinations(l[1:],k):
            for r in setparts([x for x in l[1:] if x not in c]): yield [(a,)+c]+r
n=0;jobs=[]
for rest in ([2,1,1],[3,1],[4],[2,2]):
    W7=[];i=2
    for k in rest:W7.append(tuple(range(i,i+k)));i+=k
    sing={b[0] for b in W7 if len(b)==1}
    auts=[p for p in itertools.permutations(range(6)) if set(p[:2])=={0,1} and sorted(tuple(sorted(p[x] for x in b)) for b in W7)==sorted(W7)]
    seen=set()
    for P in setparts(list(range(6))):
        one=[b[0] for b in P if len(b)==1]
        if len(one)+len(sing)!=2 or any(x<2 or x in sing for x in one): continue
        # a pair of cycles gives one double per bowler: allow at most one 2-part per cycle overall
        two=[b for b in W7+P if len(b)==2]
        if len({x for b in two for x in b})<2*len(two): continue
        key=min(tuple(sorted(tuple(sorted(p[x] for x in b)) for b in P)) for p in auts)
        if key in seen: continue
        seen.add(key);jobs.append((W7,list(key)))
print(len(jobs),'cases',flush=True)
def pts(b): return [3*b[0],3*b[0]+1,3*b[0]+2] if len(b)==1 else None
for W7,P in jobs:
    F=['6:18,19','7:0,1,2,18','7:3,4,5,19']+['7:'+','.join(map(str,pts(b) or [3*x for x in b])) for b in W7]
    # offsets in week 6 are normalised for cycles whose rotation is still free (0, 1 and whole-cycle trios of week 7)
    free={0,1}|{b[0] for b in W7 if len(b)==1}; loose=[b for b in P if len(b)>1 and sum(x not in free for x in b)>1]
    F+=['6:'+','.join(map(str,pts(b) or [3*x for x in b])) for b in P if b not in loose]
    off=[[(b,(0,)+t) for t in itertools.product(*[range(3) if x not in free else (0,) for x in b[1:]])] if b[0] not in free else
         [(b,(0,)+t) for t in itertools.product(*[range(3) if x not in free else (0,) for x in b[1:]])] for b in loose]
    res=[]
    for c in itertools.product(*off):
        G=F+['6:'+','.join(str(3*x+t) for x,t in zip(b,ts)) for b,ts in c]
        os.environ['FORCE']=';'.join(G)
        try:r,W,k=solve(20,mix,pc,wc,tl,seed,'xc',True)
        except AssertionError:res.append('bad');continue
        res.append(r)
        if W:
            check(20,mix,W);json.dump({'v':20,'mix':mix,'weeks':W,'aut':[pc,wc]},open(f'raw/v20_1-3-4_o3b_s{seed}_{n}.json','w'));print('FOUND',n,flush=True);n+=1;break
    print(W7,P,res,flush=True)
