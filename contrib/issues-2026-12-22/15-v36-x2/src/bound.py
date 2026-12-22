"""Why the published 4way/v36_oil cannot be round 1 of a 7-pattern season, and a control.
Needs at least two weeks of round 2 that share no couple with round 1's last run or with each other."""
import json,sys
from itertools import combinations
def free_quads(W):
    adj={v:set(range(1,37))-{v} for v in range(1,37)}
    for w in W:
        for g in w:
            for p in g: adj[p]-=set(g)
    Q=[(a,b,c,d) for a in adj for b in adj[a] if b>a for c in adj[a]&adj[b] if c>b for d in adj[a]&adj[b]&adj[c] if d>c]
    return adj,Q
def runs(W):
    seen=set();st=[0]
    for i,w in enumerate(W):
        e={c for g in w for c in combinations(sorted(g),2)}
        if e&seen: st.append(i);seen=set()
        seen|=e
    return st
def two_weeks(Q):                       # CP-SAT: two couple-disjoint weeks made of the quads Q?
    from ortools.sat.python import cp_model
    m=cp_model.CpModel(); x=[[m.NewBoolVar('') for _ in Q] for _ in range(2)]
    for r in x:
        for p in range(1,37): m.AddExactlyOne(v for v,q in zip(r,Q) if p in q)
    by={}
    for i,q in enumerate(Q):
        for c in combinations(q,2): by.setdefault(c,[]).extend((x[0][i],x[1][i]))
    for c in by.values(): m.AddAtMostOne(c)
    s=cp_model.CpSolver(); s.parameters.num_workers=2; s.parameters.max_time_in_seconds=300
    return s.StatusName(s.Solve(m))
def lemma():
    """One layer (9 bowlers, all couples free) seen by two weeks: each week splits it into quads plus a set U of bowlers in cross
    quads, |U| = 1, 5 or 9; the U's must be disjoint and quads of different weeks share at most one bowler. Count the pairs."""
    P=[]
    F=frozenset(range(9))
    P.append((F,[]))
    for q in combinations(range(9),4):
        q=frozenset(q); P.append((F-q,[q]))
        for r in combinations(sorted(F-q),4):
            if min(r)>min(q): P.append((F-q-set(r),[q,frozenset(r)]))
    ok=lambda a,b,cap: not a[0]&b[0] and all(len(q&r)<=cap for q in a[1] for r in b[1])
    return len(P),sum(ok(a,b,1) for a in P for b in P),sum(ok(a,b,2) for a in P for b in P)
for f in sys.argv[1:]:
    raw=json.load(open(f))['weeks'][:35]; W=[[tuple(w[i:i+4]) for i in range(0,36,4)] for w in raw]; st=runs(W)+[35]
    print(f,'runs start at weeks',[s+1 for s in st[:-1]])
    for a,b in zip(st,st[1:]):
        adj,Q=free_quads(W[a:b]); deg={len(x) for x in adj.values()}; print(f'  weeks {a+1}-{b}: free couples per bowler {deg}, free foursomes {len(Q)}',end='')
        if b==35 or not Q: print('; two more weeks:',two_weeks(Q) if Q else 'impossible (none)')
        else: print()
        if len(Q)==513:
            # structure: 4 sets of 9 with every couple free, and 9 disjoint cross foursomes that are the only other free couples
            cross=[q for q in Q if not any(set(q)<=set(r)|{x for x in adj if set(r)<=adj[x]} and False for r in Q)]
            comp=[];left=set(adj)
            K9=[]
            while left:
                p=min(left); K=[S for S in combinations(sorted(adj[p]),8) if all(y in adj[x] for x,y in combinations(S,2))]; assert len(K)==1
                S={p,*K[0]}; K9.append(S); left-=S
            cr=[q for q in Q if not any(set(q)<=S for S in K9)]
            assert len(cr)==9 and set().union(*map(set,cr))==set(adj) and all(len(set(q)&S)==1 for q in cr for S in K9)
            print('  structure confirmed: 4 layers of 9, 9 disjoint cross foursomes; lemma (options, valid pairs, control sharing 2):',lemma())
