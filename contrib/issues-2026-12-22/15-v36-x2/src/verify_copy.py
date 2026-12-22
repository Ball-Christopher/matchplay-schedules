"""Library verify.py on the draws in a temporary copy, then on a damaged one (control). Then round 1 against 4way/v36_oil."""
import json,shutil,subprocess,sys,tempfile,os
from pathlib import Path
from itertools import combinations
from collections import Counter
H=Path(__file__).resolve().parents[1]; R=H.parents[2]
def run(src,ctrl):
    with tempfile.TemporaryDirectory() as t:
        t=Path(t); shutil.copy(R/'verify.py',t); (t/'3way').mkdir(); (t/'4way').mkdir()
        for f in src.glob('v36*.*'): shutil.copy(f,t/'4way')
        if ctrl:
            f=t/'4way/v36_oil_x2.json'; d=json.loads(f.read_text()); w=d['weeks'][50]; w[0],w[5]=w[5],w[0]; f.write_text(json.dumps(d))
        r=subprocess.run([sys.executable,'verify.py'],cwd=t,capture_output=True,text=True); print(r.stdout[:900])
run(H,0); run(H/'even',0); print('CONTROL'); run(H,1)
sys.path.insert(0,str(R/'tools/polish')); from metrics import metrics
def m(f):
    d=json.load(open(f)); W=d['weeks']; x=metrics({**d,'k':4}); at=[{p:i//4 for i,p in enumerate(w)} for w in W]
    C=[{frozenset(c) for i in range(0,36,4) for c in combinations(w[i:i+4],2)} for w in W]; x['consecutive']=sum(len(a&b) for a,b in zip(C,C[1:]))
    g=pg=0; l={p:[0]*9 for p in range(1,37)}; q={p:[0]*4 for p in range(1,37)}
    for w in W:
        for i,p in enumerate(w): l[p][i//4]+=1; q[p][i%4]+=1
        g=max(g,max(max(c)-min(c) for c in l.values())); pg=max(pg,max(max(c)-min(c) for c in q.values()))
    x.update(lane_gap=g,pos_gap=pg,spread_sum=sum(d['prefix_spread']),spread2=d['prefix_spread'].count(2),blocks=d['blocks']); return x
for f in (R/'4way/v36_oil.json',H/'v36_oil.json',H/'even/v36_oil.json'): print(m(f))
a=json.load(open(H/'v36_oil.json'))['weeks']; assert a==json.load(open(H/'v36_oil_x2.json'))['weeks'][:35]; print('round 1 identical inside x2')
