"""Season text + layout -> library JSON: weeks in the order with fewest same-lane moves (exact, dynamic programme over sets of weeks), lane pairs named to
keep the average move short (swaps, 60 starts), then positions (tools/positions.py). usage: finish.py season.txt layout out.json "method" [fixed week order, commas]"""
import json,sys,random
sys.dont_write_bytecode=True;sys.path.insert(0,'../../../tools');from positions import assign
import numpy as np
L=[list(map(int,x.split())) for x in open(sys.argv[1])];v,G,R=L[0];W=[]
for a in L[1:R+1]:
    i=1;w=[]
    for _ in range(a[0]): w.append([p+1 for p in a[i+1:i+1+a[i]]]);i+=1+a[i]
    W.append(w)
o=[list(map(int,x.split())) for x in open(sys.argv[2])][1:]
S=[[[W[w][x] for x in o[w*G+l][1:]] for l in range(G)] for w in range(R)]
at=np.zeros((R,v),int)
for w in range(R):
    for l in range(G):
        for g in S[w][l]:
            for p in g: at[w][p-1]=l
if len(sys.argv)>5: order=list(map(int,sys.argv[5].split(',')))
else:
    s=np.array([[(at[a]==at[b]).sum() for b in range(R)] for a in range(R)]);C=np.full((1<<R,R),9999);P=np.zeros((1<<R,R),int)
    for i in range(R): C[1<<i][i]=0
    for m in range(1,1<<R):
        if m&(m-1)==0: continue
        for i in range(R):
            if m>>i&1: c=C[m^(1<<i)]+s[i];j=int(c.argmin());C[m][i]=c[j];P[m][i]=j
    m=(1<<R)-1;i=int(C[m].argmin());order=[]
    while m: order.append(i);j=int(P[m][i]);m^=1<<i;i=j
at=at[order];S=[S[w] for w in order];M=np.zeros((G,G),int)
for t in range(1,R):
    for p in range(v): M[at[t-1][p]][at[t][p]]+=1
M=M+M.T;best=None;rnd=random.Random(1)
cost=lambda n:sum(M[a][b]*abs(n[a]-n[b]) for a in range(G) for b in range(a))
for _ in range(60):
    n=list(range(G));rnd.shuffle(n);c=cost(n);go=True
    while go:
        go=False
        for a in range(G):
            for b in range(a):
                n[a],n[b]=n[b],n[a];e=cost(n)
                if e<c: c=e;go=True
                else: n[a],n[b]=n[b],n[a]
    if best is None or c<best[0]: best=(c,n[:])
n=best[1];S=[[w[n.index(l)] for l in range(G)] for w in S]
for k in (2,3,4):
    q=[[(l,i) for l in range(G) for i,g in enumerate(w[l]) if len(g)==k] for w in S]
    r=assign([[w[l][i] for l,i in z] for w,z in zip(S,q)],k)
    for w,z,y in zip(S,q,r):
        for (l,i),g in zip(z,y): w[l][i]=list(g)
rows=[json.dumps([None if not e else e[0] if len(e)==1 else {'wrapped':e} for e in w],separators=(',',':')) for w in S]
open(sys.argv[3],'w').write('{"players": %d, "lane_pairs": %d, "method": %s,\n "weeks": [\n  %s\n ]}\n'%(v,G,json.dumps(sys.argv[4]),',\n  '.join(rows)))
