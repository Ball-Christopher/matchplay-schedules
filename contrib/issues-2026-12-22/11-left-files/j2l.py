"""Library JSON -> layout for its own season text (j2t.py). usage: j2l.py in.json out.lan"""
import json,sys
d=json.load(open(sys.argv[1]));f=open(sys.argv[2],'w');print(0,file=f)
for w in d['weeks']:
    k=0
    for e in w:
        n=0 if e is None else len(e['wrapped']) if isinstance(e,dict) else 1;print(n,*range(k,k+n),file=f);k+=n
