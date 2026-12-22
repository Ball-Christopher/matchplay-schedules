"""Second check of the lane minimums, sharing no code with the C++: sort each covering in coverings.txt into weeks in every way (plain backtracking),
then ask the library's lane_bound.py about each. usage: check_bound.py library_root"""
import sys
sys.path.insert(0,sys.argv[1]+'/hybrid/asymmetric'); sys.dont_write_bytecode=True
from lane_bound import feasible
from itertools import combinations
def ways(B,v,R):
    n=v//4; full=(1<<v)-1; cl=[]
    def pc(left,ch):
        if not left: cl.append(frozenset(ch)); return
        low=left&-left
        for i,b in enumerate(B):
            if b&low and b&~left==0: pc(left&~b,ch+[i])
    pc(full,[]); out=[]
    def rec(left,ch):
        if not left: out.append(ch); return
        x=min(left)
        for c in cl:
            if x in c and c<=left: rec(left-c,ch+[c])
    rec(frozenset(range(len(B))),[]); return len(cl),out
for l in open('coverings.txt'):
    if l[0]=='#': print(l.strip('# \n')); continue
    B=[int(x,16) for x in l.split()]; v=max(b.bit_length() for b in B); R=4*len(B)//v
    c,W=ways(B,v,R); print(' ',c,'possible weeks,',len(W),'seasons')
    for w in W:
        wk=[[[p+1 for p in range(v) if B[i]>>p&1] for i in sorted(k)] for k in w]
        met={}; 
        for t,k in enumerate(wk):
            for g in k:
                for e in combinations(g,2): met.setdefault(e,[]).append(t)
        assert len(met)==v*(v-1)//2
        E=[e for e in met if len(met[e])>1]; lost=set()
        def sc(k):
            if k==len(E): return True
            for t in met[E[k]]:
                m={(u,p) for u in met[E[k]] if u!=t for p in E[k]}
                if lost&m: continue
                lost.update(m)
                if sc(k+1): return True
                lost.difference_update(m)
            return False
        d={'players':v,'lane_pairs':v//4,'weeks':[[{'group':g} for g in k] for k in wk]}; k=0
        while not feasible(d,k): k+=1
        print('    fewest off',k,'| can score 0/%d/%d:'%(3*R-(v-1),R-3*R+v-1),sc(0),flush=True)
