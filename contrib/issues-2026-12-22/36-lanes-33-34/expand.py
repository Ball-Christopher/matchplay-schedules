"""full weeks of a symmetric solution. usage: expand.py layout solfile lanes out ; writes dump format"""
import sys,os,json
name,sol,L,out=sys.argv[1:5];os.environ['V']=name[:2]
import layout
W=layout.expand(name,sol);V=layout.N
assert all(sorted(p for g in w for p in g)==list(range(1,V+1)) for w in W)
W.sort(key=lambda w:-len(w));print([sorted(map(len,w)) for w in W][:12:4])
open(out,'w').write(f'{V} {L} {len(W)}\n'+''.join(f"{len(w)} "+' '.join(f"{len(g)} "+' '.join(map(str,g)) for g in w)+'\n' for w in W))
