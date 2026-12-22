import json,sys
d=json.load(open(sys.argv[1]));W=[]
for w in d['weeks']:
    W.append([(e['group'] if isinstance(e,dict) else e) for e in w if e])
print(d['players'],d['lane_pairs'],len(W))
for w in W:print(len(w),' '.join(f"{len(g)} "+' '.join(map(str,g)) for g in w))
