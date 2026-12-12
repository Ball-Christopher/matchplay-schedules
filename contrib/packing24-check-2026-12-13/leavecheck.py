"""Plain-Python test of every 6-week packing found (stage A rows): is there a pair of edge-disjoint triangle partitions in the leave?"""
import itertools,glob
from crosscheck_base import base
def parts(adj):
    out=[]
    def rec(free,cur):
        if not free: out.append(frozenset(cur));return
        a=max(free)
        for b,c in itertools.combinations(sorted(adj[a]&free),2):
            if c in adj[b]: rec(free-{a,b,c},cur+[(a,b),(a,c),(b,c)])
    rec(frozenset(range(24)),[]);return [frozenset(frozenset(e) for e in p) for p in out]
def two(adj):
    p=parts(adj);return len(p),any(not(x&y) for x,y in itertools.combinations(p,2))
# positive control: two orthogonal triangle weeks plus a perfect matching
pt=lambda i,j:8*i+j%8
adj=[set() for _ in range(24)]
def add(b):
    for x,y in itertools.permutations(b,2): assert y not in adj[x]; adj[x].add(y)
for j in range(8): add([pt(0,j),pt(1,j),pt(2,j)]); add([pt(0,j),pt(1,j+1),pt(2,j+3)])
for i in range(3):
    for j in range(4): add([pt(i,j),pt(i,j+4)])
assert all(len(a)==5 for a in adj); print('control',two(adj)); assert two(adj)[1]
T=[l.split() for l in open('out/triples.txt')]; n=one=hit=0
for f in sorted(glob.glob('out/A?.p6')):
    for l in open(f):
        w=l.split(); t=T[int(w[0])]; A,B=base(int(t[0])); ws=[A,B]+[list(map(int,x)) for x in [t[4]]+w[4:]]
        adj=[{q for q in range(24) if all(x[p]!=x[q] for x in ws)} for p in range(24)]; assert len(ws)==6 and all(len(a)==5 for a in adj) and all(len(set(x))==6 and all(x.count(c)==4 for c in x) for x in ws)
        k,h=two(adj); n+=1; one+=k>0; hit+=h; assert (k>0)==(w[2]=='1')
print('rows',n,'with a triangle partition',one,'with two edge-disjoint',hit)
