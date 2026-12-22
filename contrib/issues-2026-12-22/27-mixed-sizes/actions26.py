"""Every action of a 2-group on 26 bowlers and 9 weeks whose involutions pass the counts in README (f fixed bowlers, F fixed weeks):
(4,3), (2,1), (0,odd). Writes cfgs/<group>_<n>.txt for exact.cpp and gan.c.   usage: actions26.py group..."""
import sys, itertools, layout
from layout import close, subgroups, cfg
def perm(n,*cs):
    p=list(range(n))
    for c in cs:
        for a,b in zip(c,c[1:]+c[:1]): p[a]=b
    return tuple(p)
GR={'z2':[perm(2,[0,1])],'z4':[perm(4,[0,1,2,3])],'v4':[perm(4,[0,1]),perm(4,[2,3])]}
OK={(4,3),(2,1)}|{(0,F) for F in (1,3,5,7,9)}
def run(name,write=True):
    G=close(GR[name]); n=len(G); idx={g:i for i,g in enumerate(G)}; mul=[[idx[tuple(a[i] for i in b)] for b in G] for a in G]; gi=[idx[g] for g in GR[name]]
    acts=[]
    for H in subgroups(G,range(n)):
        cos,seen=[],{}
        for a in range(n):
            c=frozenset(mul[a][h] for h in H)
            if c not in seen: seen[c]=len(cos); cos.append(c)
        acts.append([[seen[frozenset(mul[g][x] for x in c)] for c in cos] for g in range(n)])
    inv=[g for g in range(n) if g and mul[g][g]==0]; size=[len(a[0]) for a in acts]
    fix=[[sum(a[g][i]==i for i in range(len(a[g]))) for g in inv] for a in acts]
    def multis(tot,k=0):
        if k==len(size):
            if tot==0: yield ()
            return
        for c in range(tot//size[k]+1):
            for r in multis(tot-c*size[k],k+1): yield (c,)+r
    fx=lambda m:tuple(sum(c*fix[k][j] for k,c in enumerate(m)) for j in range(len(inv)))
    # automorphisms of V4 permute its three middle subgroups
    mid=[k for k in range(len(size)) if size[k]==2] if name=='v4' else []
    out=set()
    for m in multis(26):
        f=fx(m)
        if any(x not in (0,2,4) for x in f): continue
        for mw in multis(9):
            if all((a,b) in OK for a,b in zip(f,fx(mw))):
                if mid:
                    c=[]
                    for q in itertools.permutations(mid):
                        x,y=list(m),list(mw)
                        for s,t in zip(mid,q): x[s]=m[t]; y[s]=mw[t]
                        c.append((tuple(x),tuple(y)))
                    out.add(min(c))
                else: out.add((m,mw))
    out=sorted(out)
    def gens(m):
        res=[[] for _ in gi]
        for k,c in enumerate(m):
            for _ in range(c):
                b=len(res[0])
                for r,g in zip(res,gi): r+=[b+x for x in acts[k][g]]
        return res
    print(name,'orbit sizes',size,'layouts',len(out),file=sys.stderr)
    for i,(m,mw) in enumerate(out):
        if write: cfg(f'{name}_{i:03d}',gens(m),gens(mw),(1,0,8))
        print(f'{name}_{i:03d}','bowlers',m,'weeks',mw)
for g in sys.argv[1:]: run(g)
