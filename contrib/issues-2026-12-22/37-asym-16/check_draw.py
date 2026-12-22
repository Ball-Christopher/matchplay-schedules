"""Plain recount of a finished draw. usage: check_draw.py files"""
import json,sys
from collections import Counter
from itertools import combinations
for f in sys.argv[1:]:
    d=json.load(open(f)); met=Counter(); sc=Counter(); lanes=Counter(); pos=Counter(); mix={b:[0]*4 for b in range(1,17)}; stay=0; last={}
    for w in d["weeks"]:
        assert sorted(b for g in w for b in g["group"])==list(range(1,17)); assert sorted(g["lane"] for g in w)==[1,2,3,4]
        now={}
        for g in w:
            assert len(g["group"])==4; k=Counter(x for c in g["scored"] for x in c)
            for c in combinations(sorted(g["group"]),2): met[c]+=1
            for c in g["scored"]: assert set(c)<=set(g["group"]); sc[tuple(sorted(c))]+=1
            for i,b in enumerate(g["group"]): lanes[b,g["lane"]]+=1; pos[b,i]+=1; mix[b][k[b]]+=1; now[b]=g["lane"]
        stay+=sum(last.get(b)==now[b] for b in now); last=now
    P=[[lanes[b,p] for p in (1,2,3,4)] for b in range(1,17)]; Q=[pos[b,i] for b in range(1,17) for i in range(4)]
    print(f,"couples met",len(met),"meetings",dict(Counter(met.values())),"scored once",len(sc)==120 and set(sc.values())=={1},
      "mixes",{tuple(m[1:]) for m in mix.values()},"off",[(b+1,x) for b,x in enumerate(P) if not set(x)<={1,2}],"positions",min(Q),max(Q),"stays",stay)
