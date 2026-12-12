import json,sys
from itertools import combinations
for f in sys.argv[1:]:
    W=json.load(open(f))['weeks']; v=16; N={i:set() for i in range(1,17)}
    for w in W:
        for e in w:
            for g in ([] if e is None else e['wrapped'] if isinstance(e,dict) else [e]):
                if len(g)==2: N[g[0]].add(g[1]); N[g[1]].add(g[0])
    seen=set(); comp=[]
    for i in N:
        if i in seen: continue
        st=[i]; c=set()
        while st:
            x=st.pop()
            if x in c: continue
            c.add(x); st+=N[x]
        seen|=c; comp.append(len(c))
    print(f, 'leave components',comp,'triangles',sum(b in N[a] and c in N[a] and c in N[b] for a,b,c in combinations(range(1,17),3)))
