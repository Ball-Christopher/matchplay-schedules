"""Other splits of the nine weeks of fours of a 36-in-13 season under a symmetry of order 3 (three base weeks). usage: split13.py season perm outprefix"""
import sys
from itertools import combinations
L=[list(map(int,l.split())) for l in open(sys.argv[1])];g=list(map(int,open(sys.argv[2]).read().split()));W=[]
for a in L[1:]:
    i=1;w=[]
    for _ in range(a[0]): w.append(tuple(a[i+1:i+1+a[i]]));i+=1+a[i]
    W.append(w)
F=[w for w in W if all(len(x)==4 for x in w)];O=[w for w in W if w not in F];B=[frozenset(x) for w in F for x in w];im=lambda b:frozenset(g[x] for x in b)
cy={};n=0
for b in B:
    if b not in cy:
        for _ in range(3): cy[b]=n;b=im(b)
        n+=1
at=[[b for b in B if p in b] for p in range(36)];R=[];nodes=0
def rec(used,c,ch):
    global nodes;nodes+=1
    if len(used)==36: R.append((frozenset(c),ch));return
    best=min(([b for b in at[p] if not b&used and cy[b] not in c] for p in range(36) if p not in used),key=len)
    for b in best: rec(used|b,c|{cy[b]},ch+[b])
rec(frozenset(),frozenset(),[])
key=lambda ch:min(tuple(sorted(tuple(sorted(x)) for x in z)) for z in (ch,[im(b) for b in ch],[im(im(b)) for b in ch]))
U={key(ch):(c,ch) for c,ch in R};V=list(U.values());k=0
for a,b,c in combinations(V,3):
    if not a[0]&b[0] and not a[0]&c[0] and not b[0]&c[0]:
        f=open(f'{sys.argv[3]}{k}.txt','w');k+=1;print(36,11,13,file=f)
        for _,ch in (a,b,c):
            for r in range(3): print(9,*[y for x in ch for y in [4]+sorted(x)],file=f);ch=[im(x) for x in ch]
        for w in O: print(len(w),*[y for x in w for y in [len(x)]+list(x)],file=f)
print(n,'cycles',len(V),'base weeks',k,'splits',nodes,'nodes')
