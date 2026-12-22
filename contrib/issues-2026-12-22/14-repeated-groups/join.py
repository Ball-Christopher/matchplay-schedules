"""Weeks that can share round 1's last pattern (no couple of that pattern): all of them, and the largest clash-free set.
join.py [NEWDIR]   Complete enumeration."""
import json,sys
from itertools import combinations
D='../05-pattern-lanes-trios/'
LONG={12:4,18:8,24:11,30:14,36:17}
def run(v,W,tail,verbose=1,need_new=False):
    P=range(1,v+1);G=[[w[i:i+3] for i in range(0,v,3)] for w in W]
    fr=[0]*(v+1)
    for p in P: fr[p]=sum(1<<q for q in P if q!=p)
    for w in G[len(W)-tail:]:
        for g in w:
            for a in g:
                for b in g:
                    if a!=b: fr[a]&=~(1<<b)
    old={frozenset(g) for w in G for g in w}
    T=[t for t in combinations(P,3) if fr[t[0]]>>t[1]&1 and fr[t[0]]>>t[2]&1 and fr[t[1]]>>t[2]&1]
    N=[t for t in T if frozenset(t) not in old]
    out=[]
    for S in (T,N):
        mk=[(sum(1<<x for x in t),t) for t in S]; by={p:[m for m in mk if p in m[1]] for p in P}; wk=[];nodes=0
        def go(m,a):
            nonlocal nodes
            nodes+=1
            if len(a)==v//3: wk.append(a); return
            best=None
            for p in P:
                if not m>>p&1:
                    o=[z for z in by[p] if not z[0]&m]
                    if best is None or len(o)<len(best): best=o
                    if len(o)<2: break
            for z,t in best: go(m|z,a+[t])
        go(0,[]); 
        E=[{e for g in w for e in combinations(g,2)} for w in wk]
        big=1 if wk else 0; pairs=[]
        if len(wk)<6000:
            pairs=[(i,j) for i in range(len(wk)) for j in range(i) if not E[i]&E[j]]
            if pairs: big=2
            nb={}
            for i,j in pairs: nb.setdefault(i,set()).add(j); nb.setdefault(j,set()).add(i)
            tri=sum(len(nb[i]&nb[j]) for i,j in pairs)//3
            if tri: big=3
        else: tri='?'
        out.append((len(S),len(wk),len(pairs),tri,nodes))
    return out
if __name__=='__main__':
    for v in (12,18,24,30,36):
        d=json.load(open(D+f'v{v}.json')); W=d['weeks']; t=d['blocks'][-1]; r=v-1; L=LONG[v]
        # greedy cut
        g=[];seen=set();b=0
        for w in W:
            e={frozenset(c) for i in range(0,v,3) for c in combinations(w[i:i+3],2)}
            if e&seen: g.append(b);b=0;seen=set()
            seen|=e;b+=1
        g.append(b)
        print(v,'blocks',d['blocks'],'greedy',g,'bound',len(g)-1+-(-(g[-1]+r)//L),flush=True)
        a,b=run(v,W,t); print('   any trio: free trios %s weeks %s clash-free pairs %s triples %s nodes %d'%a); print('   no round-1 trio: free trios %s weeks %s clash-free pairs %s triples %s nodes %d'%b,flush=True)
