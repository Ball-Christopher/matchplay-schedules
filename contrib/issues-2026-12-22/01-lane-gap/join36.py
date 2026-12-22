"""Chain blocks so that no order can push the lane gap past 2.
State per layer: the one lane offset lagging by one. The 8-week transversal block leaves offset 0 lagging.
A block is allowed if, in every layer, it is perfect or doubles exactly the lagging offset."""
import sys,json,random,pickle
from itertools import product
from collections import Counter
add=lambda a,b:(a%3+b%3)%3+3*((a//3+b//3)%3)
neg=lambda a:(3-a%3)%3+3*((3-a//3)%3)
sub=lambda a,b:add(a,neg(b))
def mul(a,b):
    u,x=divmod(a,3);v,y=divmod(b,3);return (x*y-u*v)%3+3*((x*v+y*u)%3)
Ls=[]
for p in range(1,9):
    for q in range(1,9):
        if q not in (p,neg(p)): Ls.append([add([0,p,neg(p)][z%3],[0,q,neg(q)][z//3]) for z in range(9)])
assert len(Ls)==48
CY=((0,1,2,3),(0,2,1,3),(0,1,3,2))   # the three 4-cycles on the layers
def dihedral(c): return [tuple(c[(s+d*i)%4] for i in range(4)) for s in range(4) for d in (1,-1)]
def load(files):
    E=[]
    for f in files:
        for r in open(f):
            r=list(map(int,r.split())); E.append((r[:36],r[36:45],r[45:49],r[49:53]))
    return E
def images(e,cyc,lag,rng=None):
    """All (L, even shift, odd shift, arrangement) taking entry e to a block on cycle cyc doubling exactly lag."""
    pts,lam,d,m=e
    for ar in dihedral(cyc):
        t=[lag[ar[i]] for i in range(4)]
        for L in Ls:
            sh=[];ok=True
            for par in (0,1):
                c=[i for i in (par,par+2) if d[i]!=9]
                s={sub(t[i],L[d[i]]) for i in c}
                if len(s)>1: ok=False;break
                sh.append(s)
            if not ok: continue
            for e0 in (sh[0] or range(9)):
                for o0 in (sh[1] or range(9)):
                    new=list(lag)
                    for i in range(4):
                        if d[i]!=9: new[ar[i]]=add(L[m[i]],(e0,o0)[i%2])
                    yield (ar,L,e0,o0),tuple(new)
def realise(e,im):
    """Lane l gets the group; offset = lane - coordinate, so shifting offsets by s moves coordinates by -s."""
    pts,lam,_,_=e; ar,L,e0,o0=im; week=[None]*9
    for g in range(9):
        week[L[lam[g]]]=[9*ar[p//9]+sub(L[p%9],(e0,o0)[(p//9)%2]) for p in pts[4*g:4*g+4]]
    return [[[9*(p//9)+add(p%9,h) for p in week[sub(l,h)]] for l in range(9)] for h in range(9)]
def transversal(): return [[[9*j+add(sub(l,mul(s,4)),mul(j,s)) for j in range(4)] for l in range(9)] for s in range(1,9)]
def gap_ok(blocks):
    n=[[0]*9 for _ in range(36)];worst=0
    for b in blocks:
        for w in b:
            for l,g in enumerate(w):
                for p in g:n[p][l]+=1
            worst=max(worst,max(max(r)-min(r) for r in n))
    return worst,max(max(r)-min(r) for r in n)
def meets(blocks):
    c=Counter(); g4=Counter()
    for b in blocks:
        for w in b:
            for g in w:
                g4[tuple(sorted(g))]+=1
                for i in g:
                    for j in g:
                        if i<j:c[i,j]+=1
    return len(c)==630 and set(c.values())=={3}, sum(v-1 for v in g4.values())
