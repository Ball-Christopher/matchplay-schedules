"""Season-exact lanes that move with the GF(9) translation, for three 9-week orbits + the 8 transversal weeks.
All 9! lane orders of each base week; three blocks must give every bowler every lane pair exactly 3 times
(hash join, then recounted). usage: gen36.py seed n_first published|library out.txt"""
import sys,itertools,random
import numpy as np
from join36 import *
seed,n1,mode,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4]
rng=random.Random(seed);R=np.random.default_rng(seed)
PERM=np.array(list(itertools.permutations(range(9))),dtype=np.int8)
SUB=np.array([[sub(l,x) for x in range(9)] for l in range(9)])
r=R.integers(0,2**63,(4,9),dtype=np.uint64)*np.uint64(2)+np.uint64(1)
target=np.uint64(sum(3*int(v) for v in r.ravel())%2**64)
def hashes(base):
    h=np.zeros(len(PERM),dtype=np.uint64)
    for g,gr in enumerate(base):
        tab=np.array([sum(int(r[p//9,SUB[l,p%9]]) for p in gr)%2**64 for l in range(9)],dtype=np.uint64); h+=tab[PERM[:,g]]
    return h
def lowdev(base,n):
    c=np.zeros((len(PERM),36),dtype=np.int8);ix=np.arange(len(PERM))
    for g,gr in enumerate(base):
        for p in gr: c[ix,9*(p//9)+SUB[PERM[:,g],p%9]]+=1
    d=np.abs(c-1).sum(1); o=np.argsort(d+R.random(len(d))*.9); return o[:n],d
def bases():
    if mode=='published':
        sys.path.insert(0,'../../prefix-2026-12-13')
        from build import cycle_block,faces
        return [cycle_block(c,faces())[0] for c in ((0,3,1,2),(0,2,3,1),(0,1,2,3))]
    b=[]
    for c in CY:
        p=rng.choice(LIB)[0];L=rng.choice(Ls);e=(rng.randrange(9),rng.randrange(9))
        b.append([[9*c[q//9]+add(L[q%9],e[(q//9)%2]) for q in p[4*g:4*g+4]] for g in range(9)])
    return b
if mode!='published': LIB=load(['lib.txt'])
f=open(out,'w');n=0
for it in range(1 if mode=='published' else 40):
    b=bases();H=[hashes(x) for x in b];o=np.argsort(H[2]);S=H[2][o];k=0;D=[]
    I,dv=lowdev(b[0],n1); print('deviation counts',np.unique(dv[I],return_counts=True))
    for i in I:
        need=target-H[0][i]-H[1]; j=np.searchsorted(S,need);j[j==len(S)]=0
        for q in np.nonzero(S[j]==need)[0]:
            lam=[PERM[i],PERM[q],PERM[o[j[q]]]];W=[]
            for base,la in zip(b,lam):
                wk=[None]*9
                for g,l in enumerate(la):wk[l]=base[g]
                W+=[[[9*(p//9)+add(p%9,h) for p in wk[sub(l,h)]] for l in range(9)] for h in range(9)]
            D.append(int(dv[i]))
            K=rng.randrange(9)
            T=[[[9*a+add(sub(sub(l,K),mul(s,4)),mul(a,s)) for a in range(4)] for l in range(9)] for s in range(1,9)]
            W+=T; g,fin=gap_ok([W]); mt=meets([W]); assert fin==1 and mt[0],(fin,mt)
            if mt[1]: continue
            n+=1;k+=1;f.write(' '.join(str(p) for w in W for g in w for p in g)+'\n')
            if k>=400: break
        if k>=400: break
    print(it,k,Counter(D),flush=True); f.flush()
print(n,'round drafts')
