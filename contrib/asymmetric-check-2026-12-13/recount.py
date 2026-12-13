"""Recount the two trials and the scoring patterns at 25 and 37."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
import json
from itertools import combinations,combinations_with_replacement as cwr,product
from collections import Counter,defaultdict
E2=lambda g:[tuple(sorted(e)) for e in combinations(g,2)]
# 1 trials
for n,mix in ((25,(1,1,7)),(26,(1,0,8))):
    d=json.load(open(ROOT / f'contrib/asymmetric-2026-12-13/v{n}_trial.json')); W=d['weeks']; assert len(W)==9
    seen=Counter(); deg=defaultdict(Counter); cum=[]
    lanes=defaultdict(Counter)
    for w in W:
        ppl=[p for g in w for p in g['group']]; assert sorted(ppl)==list(range(1,n+1))
        assert len({g['lane'] for g in w})==len(w)==7 and all(1<=g['lane']<=7 and len(g['group'])<=4 for g in w)
        dd=Counter()
        for g in w:
            s=[tuple(sorted(e)) for e in g['scored']]; assert len(set(s))==len(s) and set(s)<=set(E2(g['group']))
            for e in s: seen[e]+=1; dd[e[0]]+=1; dd[e[1]]+=1
            for p in g['group']: lanes[p][g['lane']]+=1
        for p in range(1,n+1): deg[p][dd[p]]+=1
        cum.append(len(seen))
    assert all(tuple(deg[p][k] for k in (1,2,3))==mix for p in deg)
    allp=set(E2(range(1,n+1)))
    miss=allp-set(seen); rep={e for e in seen if seen[e]>1}
    assert miss=={tuple(sorted(e)) for e in d['missing']} and rep=={tuple(sorted(e)) for e in d['repeated']}
    off=[p for p in lanes if not all(lanes[p][l] in (1,2) for l in range(1,8))]
    print(n,len(seen),'of',len(allp),cum,'maxrep',max(seen.values()),'lane off',off,'max visits',max(max(c.values()) for c in lanes.values()))
# 2 scoring patterns: connected components as graphs on 2..4 vertices
def graphs():
    out=defaultdict(set)
    for k in (2,3,4):
        ed=list(combinations(range(k),2))
        for m in range(1,1<<len(ed)):
            s=[e for i,e in enumerate(ed) if m>>i&1]; c=Counter(x for e in s for x in e)
            if len(c)==k: out[k].add(tuple(sorted(c.values())))
    return out
G=graphs(); print({k:sorted(v) for k,v in G.items()})
def patterns(n,weeks,hi):
    # season totals: every player one deg1, one deg2, hi deg3; edges all once. Groups max lanes free? weeks by sizes
    tot=n*(n-1)//2; assert 1+2+3*hi==n-1
    # (pairs, p3, tri, full, partial 4s not splitting into pairs) ; triangles vertex disjoint -> 3*tri<=n
    part=[t for t in G[4] if t not in((3,3,3,3),(1,1,1,1))]
    res=[]
    nhigh=n*hi
    for k in range(0,9):
        for P in cwr(part,k):
            c=Counter(x for t in P for x in t)
            h=nhigh-c[3]
            if h<0 or h%4: continue
            full=h//4
            # deg2: p3 + 3 tri + c2 = n ; deg1: 2 pairs + 2 p3 + c1 = n
            for p3 in range(0,n+1):
                r=n-c[2]-p3
                if r<0 or r%3: continue
                tri=r//3; q=n-c[1]-2*p3
                if q<0 or q%2: continue
                pairs=q//2
                # weeks: each week 2a+3b+4c=n ; totals a=pairs,b=p3+tri,c=full+k
                if feasible(n,weeks,pairs,p3+tri,full+k): res.append((pairs,p3,tri,full,P))
    return res
from functools import lru_cache
L={25:7,37:10}
def feasible(n,weeks,a,b,c):
    if 2*a+3*b+4*c!=n*weeks: return False
    # lanes: no restriction on groups beyond players per week (pairs may share)
    opts=[(x,y,(n-2*x-3*y)//4) for x in range(n//2+1) for y in range(n//3+1) if n-2*x-3*y>=0 and (n-2*x-3*y)%4==0]
    @lru_cache(None)
    def f(w,a,b,c):
        if w==0: return (a,b,c)==(0,0,0)
        return any(x<=a and y<=b and z<=c and f(w-1,a-x,b-y,c-z) for x,y,z in opts)
    return f(weeks,a,b,c)
for n,w,hi in((25,9,7),(37,13,11)):
    r=patterns(n,w,hi); print(n,len(r)); [print('  ',x) for x in r]
