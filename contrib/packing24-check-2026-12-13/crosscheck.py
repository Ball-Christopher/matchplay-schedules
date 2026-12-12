"""Independent plain-Python checks, sharing no code with the C++.
1. Number of ordered week pairs by type against the count of 6x6 0/1 matrices with row and column sums 4.
2. Number of third weeks over each base pair by a subset DP (no listing).
3. For sample triples: 4th weeks, and 6-/7-week completions, by networks of disjoint pair sets."""
import itertools,math,random,sys
from fractions import Fraction
from collections import defaultdict
CYC=[(2,2,2),(3,3),(4,2),(6,)]; G=[768,144,64,24]; N3=[32610560,31963284,32198264,32004978]
rows=[sum(1<<j for j in c) for c in itertools.combinations(range(6),4)]
d={(0,)*6:1}
for _ in range(6):
    e=defaultdict(int)
    for k,v in d.items():
        for c in itertools.combinations(range(6),4):
            t=list(k)
            for j in c:t[j]+=1
            if max(t)<=4:e[tuple(t)]+=v
    d=e
M=d[(4,)*6]; stab=math.factorial(4)**6*720
lhs=sum(Fraction(2*stab,g) for g in G); rhs=Fraction(M*math.factorial(4)**6,720)
print('matrices',M,'second weeks by orbits',lhs,'by matrices',rhs,lhs==rhs); assert lhs==rhs
def base(t):
    h=set();s=0
    for k in CYC[t]:
        for i in range(k):h|={(s+i,s+i),(s+(i+1)%k,s+i)}
        s+=k
    c=[(i,j) for i in range(6) for j in range(6) if (i,j) not in h]
    return [x[0] for x in c],[x[1] for x in c]
def quads(ws):
    nb=[[q for q in range(24) if q!=p and all(w[p]!=w[q] for w in ws)] for p in range(24)]; S=[set(x) for x in nb]
    return [(a,b,c,d) for a in range(24) for b in nb[a] if b>a for c in nb[a] if c>b and c in S[b] for d in nb[a] if d>c and d in S[b] and d in S[c]]
def count(ws):
    by=defaultdict(list)   # highest point first, unlike the C++
    for q in quads(ws): by[q[3]].append(sum(1<<x for x in q))
    layer={(1<<24)-1:1}
    for _ in range(6):
        n=defaultdict(int)
        for f,v in layer.items():
            for b in by[f.bit_length()-1]:
                if b&f==b:n[f^b]+=v
        layer=n
    return layer.get(0,0)
for t in range(4):
    x=count(base(t)); print('third weeks, type',t,x,x==N3[t]); assert x==N3[t]
def listweeks(ws):
    by=defaultdict(list)
    for q in quads(ws): by[q[3]].append((sum(1<<x for x in q),q))
    out=[]
    def rec(f,cur):
        if not f: out.append(list(cur));return
        for b,q in by[f.bit_length()-1]:
            if b&f==b: cur.append(q);rec(f^b,cur);cur.pop()
    rec((1<<24)-1,[]);return out
T=[l.split() for l in open('out/triples.txt')]
res={}
import glob
for r in glob.glob('out/[A-D][0-2].res'):
    for l in open(r):
        w=l.split()
        if len(w)==10: res[int(w[0])]=list(map(int,w[3:]))
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 5)
has7=[i for i in res if res[i][3]]; has6=[i for i in res if res[i][2] and not res[i][3]]
for i in random.sample(sorted(has7),min(3,len(has7)))+random.sample(sorted(has6),4)+random.sample(sorted(res),3):
    t=int(T[i][0]); A,B=base(t); ws=[A,B,[int(c) for c in T[i][4]]]; W=listweeks(ws)
    P=[frozenset(p for q in w for p in itertools.combinations(q,2)) for w in W]
    at=defaultdict(set)
    for k,s in enumerate(P):
        for p in s: at[p].add(k)
    allw=set(range(len(P))); N={}; n5=0
    for k,s in enumerate(P):
        c=allw.difference(*(at[p] for p in s)); n5+=len(c); N[k]=c
    n6=n7=0
    for a in N:
        for b in N[a]:
            if b>a:
                for c in N[a]&N[b]:
                    if c>b:
                        n6+=1; n7+=sum(1 for d in N[a]&N[b]&N[c] if d>c)
    got=[len(W),n5//2,n6,n7]; print('triple',i,'type',T[i][:3],got,res[i][:4],got==res[i][:4],'DP',count(ws)==len(W)); assert got==res[i][:4] and count(ws)==len(W)
