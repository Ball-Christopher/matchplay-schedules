"""Every choice of empty slot in a round, all measures over real bowlers. vac.py ROUND.json"""
import json,sys
from itertools import combinations
from collections import Counter
def measure(W,V,vac=None,B=None):
    L=V//4; real=[p for p in range(1,V+1) if p!=vac]; T=len(W); at=[{p:i for i,p in enumerate(w)} for w in W]; met=Counter(); sp=[]; prev=set(); cons=0; cs=list(combinations(real,2)); gr=Counter(); r1=set(); again=0
    for t,w in enumerate(W):
        G=[tuple(sorted(p for p in w[i:i+4] if p!=vac)) for i in range(0,V,4)]; e={c for g in G for c in combinations(g,2)}; cons+=len(e&prev); prev=e; met.update(e); x=[met[c] for c in cs]; sp.append(max(x)-min(x)); gr.update(G)
        if t<V-1: r1|=set(G)
        else: again+=sum(g in r1 for g in G)
    l={p:[0]*L for p in real}; q={p:[0]*4 for p in real}; lg=pg=g3=0
    for a in at:
        for p in real:
            l[p][a[p]//4]+=1; q[p][a[p]%4]+=1; g=max(l[p])-min(l[p]); lg=max(lg,g); g3+=g>2; pg=max(pg,max(q[p])-min(q[p]))
    walk=sum(abs(a[p]//4-b[p]//4) for a,b in zip(at,at[1:]) for p in real)
    # fewest oil patterns in this order (greedy is exact), and longest clash-free runs
    gb=[];seen=set();n=0
    for w in W:
        e={c for i in range(0,V,4) for c in combinations(sorted(p for p in w[i:i+4] if p!=vac),2)}
        if seen&e: gb.append(n);seen=set();n=0
        seen|=e;n+=1
    gb.append(n)
    m=dict(couples=sorted(set(met.values())),lane_values=sorted({x for c in l.values() for x in c}),lanes_off=sum(max(c)-min(c)>1 for c in l.values()),pos_values=sorted({x for c in q.values() for x in c}),spread=max(sp),spread_sum=sum(sp),weeks_at_2=sp.count(2),weeks_at_3=sp.count(3),
      same_lane=sum(a[p]//4==b[p]//4 for a,b in zip(at,at[1:]) for p in real),consecutive=cons,lane_gap=lg,lane_gap3_weeks=g3,pos_gap=pg,walk=walk,walk_mean=round(walk/len(real)/(T-1),2),repeats=sum(c-1 for c in gr.values()),again_r2=again,fewest_patterns=len(gb))
    if vac:
        s=[a[vac]//4 for a in at]; k=Counter(s); m.update(slot_lanes=''.join(str(k[i]) for i in range(L)),slot_same=sum(a==b for a,b in zip(s,s[1:])),slot_seats=[sum(a[vac]%4==i for a in at) for i in range(4)],pairs_left=sum(v-1 for g,v in gr.items() if len(g)==2))
    if B:
        i=ex=cl=0; ea=[]
        for b in B:
            x=0
            for p in real:
                c=Counter(a[p]//4 for a in at[i:i+b]); x+=sum(max(0,c[j]-(-(-b//L)))+max(0,b//L-c[j]) for j in range(L))
            z=Counter(c for w in W[i:i+b] for j in range(0,V,4) for c in combinations(sorted(p for p in w[j:j+4] if p!=vac),2)); cl+=sum(v-1 for v in z.values()); ea.append(x); i+=b
        assert i==T; m.update(blocks='+'.join(map(str,B)),visits_off=sum(ea),off_each='+'.join(map(str,ea)),clashes=cl)
    return m
if __name__=='__main__':
    d=json.load(open(sys.argv[1])); V=d['players']; R=[]
    for p in range(1,V+1):
        m=measure(d['weeks'],V,p,d['blocks']); R.append(((m['spread_sum'],m['weeks_at_2'],m['same_lane'],m['visits_off'],m['slot_same'],m['walk']),p,m['lane_gap'],m['lane_gap3_weeks'],m['slot_lanes'],m['slot_seats'],m['consecutive']))
    for r in sorted(R)[:12]: print(*r)
