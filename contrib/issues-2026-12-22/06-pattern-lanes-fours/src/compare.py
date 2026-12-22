"""Library measures (tools/polish/metrics.py) plus spread, consecutive couples and positions, for JSON files. Independent of the searches."""
import sys,json,itertools; from collections import Counter
sys.path.insert(0,__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"../../../../tools/polish")); from metrics import metrics
for f in sys.argv[1:]:
    d=json.load(open(f)); v=d["players"];L=v//4;W=d["weeks"]
    wk=[[{"group":w[4*l:4*l+4]} for l in range(L)] for w in W]
    m=metrics(dict(weeks=W,blocks=d["blocks"],k=4))
    c=Counter();sp=0;prev=set();cc=0;rep=0;i=0;lane=Counter();pos=Counter();opp=0
    for b in d["blocks"]:
        q=Counter()
        for w in W[i:i+b]:
            now=set()
            for l in range(L):
                g=w[4*l:4*l+4]
                for a,x in enumerate(g): lane[x,l]+=1;pos[x,a]+=1
                now|={frozenset(e) for e in itertools.combinations(g,2)}
            for e in now: c[e]+=1;q[e]+=1
            cc+=len(now&prev);prev=now
            z=[c[frozenset(e)] for e in itertools.combinations(range(1,v+1),2)];sp=max(sp,max(z)-min(z))
        i+=b;rep+=sum(x-1 for x in q.values())
    n=len(W);le=[lane[x,l] for x in range(1,v+1) for l in range(L)];pe=[pos[x,a] for x in range(1,v+1) for a in range(4)]
    # longest running lane gap: most minus fewest visits after each week
    r=Counter();gap=0
    for w in W:
        for l in range(L):
            for x in w[4*l:4*l+4]: r[x,l]+=1
        gap=max(gap,max(max(r[x,l] for l in range(L))-min(r[x,l] for l in range(L)) for x in range(1,v+1)))
    print(f.split('/')[-1],"| meet",sorted(set(c.values())),"in-pattern repeats",rep,"blocks",d["blocks"],"| off even in patterns",m["patt_exc"],"(bowlers x patterns off",m["patt_off"],"of",m["patt_tot"],") | season lanes",min(le),max(le),"exact",n//L<=min(le) and max(le)<=-(-n//L),"| positions",min(pe),max(pe),"| spread",sp,"| running lane gap",gap,"| same lane next week",m["stay"],"| consecutive couples",cc,"| repeated foursomes",m["rep3"],"| walk",m["walk"])
