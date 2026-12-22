"""Exact fewest (same-lane moves + consecutive-week meetings) over all week orders inside patterns and all pattern orders (no spread rule).
usage: bestorder.py FILE.json"""
import json,sys
from itertools import permutations,combinations
d=json.load(open(sys.argv[1])); W=d['weeks'];V=d['players'];N=len(W)
at=[{p:i//4 for i,p in enumerate(w)} for w in W]; C=[{frozenset(c) for i in range(0,V,4) for c in combinations(w[i:i+4],2)} for w in W]
c=[[sum(a[p]==b[p] for p in a)+len(x&y) for b,y in zip(at,C)] for a,x in zip(at,C)]
st=0;P=[]
for b in d['blocks']:
    ids=range(st,st+b);st+=b;best={}
    for s in ids:
        D={(1<<(s-ids[0]),s):0}
        for _ in range(b-1):
            E={}
            for (m,e),v in D.items():
                for j in ids:
                    if not m>>(j-ids[0])&1:
                        k=(m|1<<(j-ids[0]),j);u=v+c[e][j]
                        if u<E.get(k,1e9):E[k]=u
            D=E
        for (m,e),v in D.items(): best[s,e]=v
    P.append(best)
ans=1e9
for q in permutations(range(len(P))):
    F={}
    for (s,e),v in P[q[0]].items(): F[e]=min(F.get(e,1e9),v)
    for i in q[1:]:
        G={}
        for (s,e),v in P[i].items():
            u=min(F[f]+c[f][s] for f in F)+v; G[e]=min(G.get(e,1e9),u)
        F=G
    ans=min(ans,min(F.values()))
print('exact minimum',ans,'in the file',sum(c[i][i+1] for i in range(N-1)))
