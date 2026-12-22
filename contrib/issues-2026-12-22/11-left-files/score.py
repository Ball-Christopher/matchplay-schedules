"""Own checker: every measure of a one-meeting file, from the weeks alone. usage: score.py files (hybrid JSON or 4way JSON)"""
import json,sys
from itertools import combinations
from collections import Counter
for f in sys.argv[1:]:
    d=json.load(open(f));v=d['players'];W=d['weeks']
    if 'lane_pairs' not in d: k=d['group'];W=[[w[i:i+k] for i in range(0,v,k)] for w in W]
    n=len(W[0]);R=len(W);lo,hi=R//n,-(-R//n);T=[[None]*R for _ in range(v+1)];met=Counter();pos={};mix=[Counter() for _ in range(v+1)];wr=0
    gap=pgap=0;C=[[0]*n for _ in range(v+1)]
    for t,w in enumerate(W):
        assert len(w)==n
        for l,e in enumerate(w):
            gs=[] if e is None else [e] if isinstance(e,list) else e['wrapped'];wr+=len(gs)>1;assert sum(map(len,gs))<=4
            for g in gs:
                for i,p in enumerate(g):
                    assert T[p][t] is None;T[p][t]=l;C[p][l]+=1;mix[p][len(g)]+=1;pos.setdefault((p,len(g)),[0]*len(g))[i]+=1;c=pos[p,len(g)];pgap=max(pgap,max(c)-min(c))
                met.update(frozenset(x) for x in combinations(g,2))
        assert all(T[p][t] is not None for p in range(1,v+1));gap=max(gap,max(max(c)-min(c) for c in C[1:]))
    assert len(met)==v*(v-1)//2 and set(met.values())=={1} and all(m==mix[1] for m in mix[1:]),'groups'
    out=[sum(max(0,lo-x)+max(0,x-hi) for x in c) for c in C[1:]];st=[sum(a==b for a,b in zip(t,t[1:])) for t in T[1:]]
    run=max(max(len(s) for s in ''.join('=' if a==b else ' ' for a,b in zip(t,t[1:])).split(' '))+1 for t in T[1:])
    walk=sum(abs(a-b) for t in T[1:] for a,b in zip(t,t[1:]))/(v*(R-1));ps=max(max(c)-min(c) for c in pos.values())
    print(f"{f.split('/')[-1]}: v{v} R{R} lanes{n} mix {dict(sorted(mix[1].items()))} | off {sum(x>0 for x in out)} out {sum(out)} worst bowler {max(out)} most {max(map(max,C[1:]))} never {sum(x==0 for c in C[1:] for x in c)} | wraps {wr} | stays {sum(st)} most {max(st)} run {run} | walk {walk:.2f} | position spread {ps}, during {pgap} | lane gap during {gap}")
