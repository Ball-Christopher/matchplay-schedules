import itertools, layout
from layout import close, subgroups, cfg
def perm(n,*cs):
    p=list(range(n))
    for c in cs:
        for a,b in zip(c,c[1:]+c[:1]): p[a]=b
    return tuple(p)
GR={'a4':[perm(4,[0,1,2]),perm(4,[0,1],[2,3])],'d6':[perm(5,[0,1,2]),perm(5,[0,1]),perm(5,[3,4])],'s3':[perm(3,[0,1,2]),perm(3,[0,1])],'z12':[perm(7,[0,1,2],[3,4,5,6])]}
def run(name,maxorb):
    G=close(GR[name]); n=len(G); idx={g:i for i,g in enumerate(G)}; mul=[[idx[tuple(a[i] for i in b)] for b in G] for a in G]; gi=[idx[g] for g in GR[name]]; acts=[]
    for H in subgroups(G,range(n)):
        cos,seen=[],{}
        for a in range(n):
            c=frozenset(mul[a][h] for h in H)
            if c not in seen: seen[c]=len(cos); cos.append(c)
        acts.append([[seen[frozenset(mul[g][x] for x in c)] for c in cos] for g in range(n)])
    size=[len(a[0]) for a in acts]
    def ms(tot,cap,k=0):
        if k==len(size):
            if tot==0: yield ()
            return
        for c in range(min(cap,tot//size[k])+1):
            for r in ms(tot-c*size[k],cap-c,k+1): yield (c,)+r
    def gens(m):
        res=[[] for _ in gi]
        for k,c in enumerate(m):
            for _ in range(c):
                b=len(res[0])
                for r,g in zip(res,gi): r+=[b+x for x in acts[k][g]]
        return res
    fix=lambda m,g:sum(c*sum(a[g][i]==i for i in range(len(a[g]))) for c,a in zip(m,acts)); order=lambda g:next(k for k in range(1,13) if pw(g,k)==0)
    def pw(g,k):
        x=0
        for _ in range(k): x=mul[g][x]
        return x
    i=0
    for m in ms(34,maxorb):
        if any(fix(m,g)>4 for g in range(1,n)): continue
        for w in ms(13,5):
            cfg(f'{name}_{i}',gens(m),gens(w),(3,0,10)); print(f'{name}_{i}',m,w); i+=1
for a in ('a4','d6','z12'): run(a,5)
run('s3',7)
