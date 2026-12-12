"""Match the rebuild's three seven-week packings to those in Astra's seven.json and, if given, to the
near-resolutions of the S(2,4,25) designs (pickle written by s2425-check/res.py). Plain backtracking."""
import json,sys,pickle,itertools
from collections import Counter
def pack(W):
    W=[[frozenset(b) for b in w] for w in W]; pts=sorted(set().union(*W[0])); ix={x:i for i,x in enumerate(pts)}
    W=[[frozenset(ix[x] for x in b) for b in w] for w in W]; assert len(W)==7 and all(sorted(x for b in w for x in b)==list(range(24)) for w in W)
    wk=[[-1]*24 for _ in range(24)]
    for t,w in enumerate(W):
        for b in w:
            for x,y in itertools.permutations(b,2): assert wk[x][y]<0; wk[x][y]=t
    return wk
def isos(A,B):
    """number of point bijections carrying weeks of A to weeks of B (as unordered weeks)"""
    n=0
    # order points so early choices constrain most: the block-mates of 0 first
    order=[0]+[x for t in range(7) for x in range(24) if A[0][x]==t]+[x for x in range(1,24) if A[0][x]<0]
    def rec(d,m,used,wm,inv):
        nonlocal n
        if d==24: n+=1; return
        x=order[d]
        for y in range(24):
            if used>>y&1: continue
            new=[]; ok=True
            for z in order[:d]:
                a=A[x][z]; b=B[y][m[z]]
                if (a<0)!=(b<0): ok=False;break
                if a<0: continue
                if wm[a]<0 and inv[b]<0: wm[a]=b;inv[b]=a;new.append(a)
                elif wm[a]!=b: ok=False;break
            if ok: m[x]=y; rec(d+1,m,used|1<<y,wm,inv)
            for a in new: inv[wm[a]]=-1; wm[a]=-1
    rec(0,[0]*24,0,[-1]*7,[-1]*7); return n
mine=[]
for l in open('out/p7classes.txt'):
    if l.strip(): mine.append(pack([[[p for p in range(24) if s[p]==c] for c in '012345'] for s in l.split()]))
astra=[pack(d['fours']) for d in json.load(open('../../hybrid/tools/uniform/check017/packing24/seven.json'))]
print('rebuild x rebuild',[[isos(a,b) for b in mine] for a in mine]); print('rebuild x Astra  ',[[isos(a,b) for b in astra] for a in mine])
for f in sys.argv[1:]:
    bl,cl,out,p=pickle.load(open(f,'rb')); rows=[]
    for o in out: q=pack([[bl[i] for i in cl[k]] for k in o]); rows.append(tuple(isos(a,q) for a in mine))
    print('rebuild x near-resolutions of S(2,4,25)',Counter(rows))
