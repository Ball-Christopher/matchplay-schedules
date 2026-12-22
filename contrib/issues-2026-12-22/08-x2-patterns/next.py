"""Make a polish2 result the starting point of another run.  next.py PROBLEM RESULT OUT"""
import sys,json
prob,res,out=sys.argv[1:4]
cells=json.load(open(prob+'.json')); r=json.loads(open(res).read().strip().splitlines()[-1]); T=len(cells); n=T//2
W=[[[r['sig'][0 if t<n else 1][x] for x in cells[ow][q]] for q in oc] for t,(ow,oc) in enumerate(zip(r['ow'],r['oc']))]
o=open(prob).read().split('\n')[1].split(); h=o[:5+3*T]
for w in W:
    for g in w: h+=['1',str(len(g)),*map(str,g)]
open(out,'w').write('1\n'+' '.join(h)+'\n'); json.dump(W,open(out+'.json','w'))
