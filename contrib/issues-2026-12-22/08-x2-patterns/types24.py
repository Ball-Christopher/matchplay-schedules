"""Sort the cases by isomorphism type of H; also describe A."""
import json,collections,networkx as nx,pynauty
C=json.load(open('cases24.json'))
def cert(E):
    ad=collections.defaultdict(list)
    for a,b in E: ad[a-1].append(b-1)
    g=pynauty.Graph(24,adjacency_dict=ad); return pynauty.certificate(g).hex(),pynauty.autgrp(g)[1:3]
T={}
for i,c in enumerate(C):
    k,(m,e)=cert(c['H']); T.setdefault(k,[i,0,m*10**e])[1]+=1
out=[]
for k,(i,n,au) in sorted(T.items(),key=lambda x:-x[1][1]):
    G=nx.Graph(C[i]['H']); tri=sum(nx.triangles(G).values())//3
    print('type',len(out),'case',i,'count',n,'aut',au,'comps',sorted(map(len,nx.connected_components(G))),'triangles',tri,'K4s',sum(len(q)==4 for q in nx.enumerate_all_cliques(G)))
    out.append(i)
json.dump(out,open('types24.json','w'))
from itertools import combinations
for a in (C[0],C[-1]):
    E=[p for w in a['A'] for g in w for p in combinations(g,2)]; G=nx.Graph(E); print('A',a['A']); print('comps',sorted(map(len,nx.connected_components(G))),'aut',cert(E)[1], 'K4',sum(len(q)==4 for q in nx.enumerate_all_cliques(G)))
