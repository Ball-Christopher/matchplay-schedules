# 4-RGDDs of type 3^8 = (S(2,4,25), point p, resolution of the 42 blocks missing p)
import re,sys,itertools
s=open(sys.argv[1]).read()
ds=[]
for m in re.finditer(r'blocks\s*:=\s*(\[(?:\s*\[[\d,\s]+\]\s*,?)+\])',s):
    b=[tuple(map(int,x.split(','))) for x in re.findall(r'\[([\d,\s]+)\]',m.group(1))]
    ds.append(b)
print('designs',len(ds),set(map(len,ds)))
def norm(b):
    o=min(map(min,b)); return [frozenset(x-o for x in B) for B in b]
def autos(objs,col):
    # brute automorphisms of design on 25 pts: backtracking via third-point-of-line structure
    pass
from collections import Counter
def resolutions(blocks,p):
    bl=[b for b in blocks if p not in b]; assert len(bl)==42
    pts=[x for x in range(25) if x!=p]; masks=[sum(1<<x for x in b) for b in bl]; full=sum(1<<x for x in pts)
    by={x:[i for i,b in enumerate(bl) if x in b] for x in pts}
    cl=[]
    def rec(cov,ch):
        if cov==full: cl.append(tuple(sorted(ch))); return
        x=next(x for x in pts if not cov>>x&1)
        for i in by[x]:
            if not masks[i]&cov: rec(cov|masks[i],ch+[i])
    rec(0,[])
    cm=[sum(1<<i for i in c) for c in cl]; allb=(1<<42)-1; out=[]
    def rec2(cov,ch):
        if cov==allb: out.append(tuple(ch)); return
        i=next(i for i in range(42) if not cov>>i&1)
        for k,m in enumerate(cm):
            if m>>i&1 and not m&cov: rec2(cov|m,ch+[k])
    rec2(0,[])
    return bl,cl,out
tot=0
for n,b in enumerate(ds):
    B=norm(b)
    c=Counter(frozenset(q) for x in B for q in itertools.combinations(x,2)); assert len(c)==300 and max(c.values())==1
    row=[]
    for p in range(25):
        bl,cl,out=resolutions(B,p); row.append((len(cl),len(out))); tot+=len(out)
        if out:
            print('  design',n+1,'point',p,'near-parallel classes',len(cl),'near-resolutions',len(out))
            import pickle; pickle.dump((bl,cl,out,p),open(sys.argv[2]+f'/d{n+1}_p{p}.pkl','wb'))
    print('design',n+1,'near-par classes per point',sorted(Counter(r[0] for r in row).items()),'resolutions',sum(r[1] for r in row))
print('total',tot)
