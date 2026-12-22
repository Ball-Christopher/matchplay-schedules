"""Library JSON -> season text (0-based) for lan/exact programs. usage: j2t.py in.json out.txt"""
import json,sys
d=json.load(open(sys.argv[1]));f=open(sys.argv[2],'w');print(d['players'],d['lane_pairs'],len(d['weeks']),file=f)
for w in d['weeks']:
    g=[x for e in w if e for x in (e['wrapped'] if isinstance(e,dict) else [e])];print(len(g),*[y for x in g for y in [len(x)]+[p-1 for p in x]],file=f)
