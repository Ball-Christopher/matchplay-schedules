"""4way/v24 at 21 patterns: round 2 must be A(3 weeks, joins round 1's last 4) + two 7-week packings + one 6-week packing.
Then A's graph = H (couples the 6 weeks miss, 5-regular) + two disjoint triangle factors (what the 7-week packings miss).
List every A and every such pair of factors."""
from tail24 import *
import itertools,json,collections
W=load(R+'4way/v24.json',4); T=set().union(*map(pr,W[-4:]))
ng,ws=weeks_avoiding(T,24,4); P=[pr(w) for w in ws]
N=len(ws); tr=[(a,b,c) for a,b,c in itertools.combinations(range(N),3) if not(P[a]&P[b] or P[a]&P[c] or P[b]&P[c])]
print('weeks',N,'clash-free pairs',sum(not P[a]&P[b] for a,b in itertools.combinations(range(N),2)),'triples A',len(tr))
def factors(E):
    ad=collections.defaultdict(set)
    for a,b in E: ad[a].add(b);ad[b].add(a)
    tri=[frozenset(t) for t in itertools.combinations(range(1,25),3) if t[1] in ad[t[0]] and t[2] in ad[t[0]] and t[2] in ad[t[1]]]
    by=collections.defaultdict(list)
    for t in tri: by[min(t)].append(t)
    out=[]
    def rec(l,c):
        if not l: out.append(c);return
        for t in by[min(l)]:
            if t<=l: rec(l-t,c+[t])
    rec(frozenset(range(1,25)),[]); return tri,out
cases=[];st=collections.Counter()
for a in tr:
    E=P[a[0]]|P[a[1]]|P[a[2]]; tri,F=factors(E); FE=[pr(f) for f in F]
    pairs=[(i,j) for i,j in itertools.combinations(range(len(F)),2) if not FE[i]&FE[j]]
    st[len(tri),len(F),len(pairs)]+=1
    K=[(x,y) for x,y in itertools.combinations(range(1,25),2)]
    left=[e for e in K if e not in E and e not in T]
    for i,j in pairs: cases.append(dict(A=[[sorted(g) for g in ws[x]] for x in a],d1=[sorted(t) for t in F[i]],d2=[sorted(t) for t in F[j]],H=sorted(E-FE[i]-FE[j])))
print('(triangles, factors, disjoint pairs): number of A',dict(st)); print('cases',len(cases))
json.dump(cases,open('cases24.json','w'))
