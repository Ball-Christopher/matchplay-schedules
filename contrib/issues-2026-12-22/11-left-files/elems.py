"""Symmetries of order 3 of a season's groups, one per conjugacy class (and inverse): fixed bowlers, kept groups by size, whether the weeks are kept.
usage: elems.py season.txt outprefix"""
import sys,pynauty
L=[list(map(int,l.split())) for l in open(sys.argv[1])];v,G,R=L[0];B=[];wk={}
for w,l in enumerate(L[1:]):
    i=1
    for _ in range(l[0]): b=frozenset(l[i+1:i+1+l[i]]);B.append(b);wk[b]=w;i+=1+l[i]
g=pynauty.Graph(v+len(B),adjacency_dict={v+j:list(b) for j,b in enumerate(B)},vertex_coloring=[set(range(v)),set(range(v,v+len(B)))])
gen=[tuple(x[:v]) for x in pynauty.autgrp(g)[0]];E={tuple(range(v))};fr=list(E);mul=lambda a,b:tuple(a[x] for x in b)
while fr:
    n=[]
    for e in fr:
        for s in gen:
            z=mul(s,e)
            if z not in E: E.add(z);n.append(z)
    fr=n
idt=tuple(range(v));o3=[e for e in E if e!=idt and mul(e,mul(e,e))==idt];seen=set();k=0
inv=lambda e:tuple(sorted(range(v),key=lambda i:e[i]))
print(sys.argv[1],'group order',len(E),'elements of order 3:',len(o3))
for e in o3:
    if e in seen: continue
    for x in E: c=mul(x,mul(e,inv(x)));seen.add(c);seen.add(mul(c,c))
    fx=sum(e[i]==i for i in range(v));kept=[len(b) for b in B if frozenset(e[x] for x in b)==b]
    ok=all(len({wk[frozenset(e[x] for x in b)] for b in B if wk[b]==w})==1 for w in range(R));fw=sum(all(wk[frozenset(e[x] for x in b)]==w for b in B if wk[b]==w) for w in range(R))
    print(' class',k,'fixed bowlers',fx,'kept trios',kept.count(3),'fours',kept.count(4),'doubles',kept.count(2),'weeks kept as a set of weeks',ok,'fixed weeks',fw);print(*e,file=open(f'{sys.argv[2]}.{k}.txt','w'));k+=1
