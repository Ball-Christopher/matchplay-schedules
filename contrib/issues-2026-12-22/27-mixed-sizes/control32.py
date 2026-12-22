"""Positive control for solve.cpp at 32 bowlers, 1/0/10 in 11 weeks (a draw exists): its symmetry group has order two. Writes that
symmetry as an input and plants 30 to 50 of its groups; the program (built with -DVV=32 -DRR=11) must complete them."""
import json, random, pynauty, sys
d=json.load(open('../../../hybrid/files/v32_1-0-10.json')); W=[]
for wk in d['weeks']:
    gs=[]
    for e in wk:
        if e is None: continue
        gs+= [list(g) for g in e['wrapped']] if isinstance(e,dict) else [e]
    W.append([[p-1 for p in g] for g in gs])
n=32+11; adj={i:[] for i in range(n+sum(map(len,W)))}; z=n
for i,w in enumerate(W):
    for g in w: adj[z]=g+[32+i]; z+=1
G=pynauty.Graph(z,adjacency_dict=adj,vertex_coloring=[set(range(32)),set(range(32,43)),set(range(43,z))])
gens,o,e,_,_=pynauty.autgrp(G); print('automorphism group order',o*10**e)
gens=[tuple(g[:43]) for g in gens]; random.seed(1); mul=lambda a,b:tuple(a[x] for x in b); I=tuple(range(43)); els=[I]
for _ in range(3000): els.append(mul(els[-1],random.choice(gens)))
def close(gs):
    Q=[I]
    for q in Q:
        for g in gs:
            y=mul(q,g)
            if y not in Q: Q.append(y)
            if len(Q)>8: return Q
    return Q
g=gens[0]; print('fixed bowlers',sum(g[i]==i for i in range(32)),'fixed weeks',sum(g[i]==i for i in range(32,43)))
open('cfgs/c32.g','w').write('1\n'+' '.join(map(str,g))+'\n')
for keep in (30,40,50):
    random.seed(keep); allg=[(i,sum(1<<p for p in x)) for i,w in enumerate(W) for x in w]; random.shuffle(allg)
    open(f'cfgs/c32_plant{keep}.txt','w').write('\n'.join(f'{a} {b}' for a,b in allg[:keep])+'\n')
