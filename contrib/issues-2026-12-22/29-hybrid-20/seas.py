import json,collections,itertools
for f in ('v20_16w_2-6-8','v20_24w_3-9-12'):
    d=json.load(open(f'/Users/chris/Documents/projects/League/schedules/hybrid/seasons/{f}.json'));print(f,{k:v for k,v in d.items() if k!='weeks'})
    W=d['weeks'];g=lambda e:[] if not e else e['wrapped'] if isinstance(e,dict) else [e]
    wr=[sum(isinstance(e,dict) for e in w) for w in W];print('wraps by week',wr);last={};same=[]
    for w in W:
        now={p:L for L,e in enumerate(w) for x in g(e) for p in x};same.append(sum(last.get(p)==L for p,L in now.items()));last=now
    print('same lane',sum(same),'groups',[sum(len(g(e)) for e in w) for w in W])
    for s in range(0,len(W),8):
        c=collections.Counter(tuple(sorted(q)) for w in W[s:s+8] for e in w for x in g(e) for q in itertools.combinations(x,2));print('round',s//8,'couples',len(c),collections.Counter(c.values()))
