"""Positive control for solve.cpp at 28 bowlers, nine weeks of fours (draws exist): subgroups of the published draw's symmetry group, searched from
scratch with solve.cpp built -DVV=28 -DDBL=0."""
import json, random, pynauty, glob, sys
d=json.load(open(sys.argv[1])); W=[[[p-1 for p in w[i:i+4]] for i in range(0,28,4)] for w in d['weeks']]
n=28+9; adj={i:[] for i in range(n+63)}; z=n
for i,w in enumerate(W):
    for g in w: adj[z]=g+[28+i]; z+=1
G=pynauty.Graph(z,adjacency_dict=adj,vertex_coloring=[set(range(28)),set(range(28,n)),set(range(n,z))])
gens,o,e,_,_=pynauty.autgrp(G); print('automorphism group order',o*10**e)
gens=[tuple(g[:n]) for g in gens]; random.seed(1); mul=lambda a,b:tuple(a[x] for x in b); I=tuple(range(n)); els=[I]
for _ in range(3000): els.append(mul(els[-1],random.choice(gens)))
def close(gs):
    Q=[I]
    for q in Q:
        for g in gs:
            y=mul(q,g)
            if y not in Q: Q.append(y)
            if len(Q)>8: return Q
    return Q
got={}
for _ in range(20000):
    gs=[g for g in random.sample(els,2) if g!=I]
    if random.random()<.4: gs=gs[:1]
    if not gs: continue
    Q=close(gs)
    if 2<=len(Q)<=8:
        k=(len(Q),tuple(sorted((sum(q[i]==i for i in range(28)),sum(q[i]==i for i in range(28,n))) for q in Q)))
        if k not in got: got[k]=gs
for i,(k,gs) in enumerate(sorted(got.items(),reverse=True)):
    open(f'cfgs/c28_{i}.g','w').write(f'{len(gs)}\n'+'\n'.join(' '.join(map(str,g)) for g in gs)+'\n'); print(i,k)
# the symmetry of order two alone, with a few of the draw's groups given
random.seed(5); allg=[(i,sum(1<<p for p in x)) for i,w in enumerate(W) for x in w]; random.shuffle(allg)
for keep in (12,16,20): open(f'cfgs/c28_plant{keep}.txt','w').write('\n'.join(f'{a} {b}' for a,b in allg[:keep])+'\n')
