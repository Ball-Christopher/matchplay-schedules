"""Library verify.py on a temporary copy (and on a damaged copy as control), then every scored measure against the current files."""
import json,shutil,subprocess,sys,tempfile
from pathlib import Path
from itertools import combinations
from collections import Counter
H=Path(__file__).resolve().parents[1]; R=H.parents[2]
def run(ctrl):
    with tempfile.TemporaryDirectory() as t:
        t=Path(t); shutil.copy(R/'verify.py',t); (t/'3way').mkdir(); (t/'4way').mkdir()
        for f in H.glob('v*_oil*.*'): shutil.copy(f,t/'4way')
        if ctrl:
            f=t/'4way/v36_oil.json'; d=json.loads(f.read_text()); w=d['weeks'][20]; w[0],w[5]=w[5],w[0]; f.write_text(json.dumps(d))
        r=subprocess.run([sys.executable,'verify.py'],cwd=t,capture_output=True,text=True); print(r.returncode,(r.stdout+r.stderr)[-700:])
run(0); print('CONTROL'); run(1)
sys.path.insert(0,str(R/'tools/polish')); from metrics import metrics
def m(f):
    d=json.load(open(f)); W=d['weeks']; v=d['players']; L=v//4; x=metrics({**d,'k':4,'lanes':L}); C=[{frozenset(c) for i in range(0,v,4) for c in combinations(w[i:i+4],2)} for w in W]
    x['consecutive']=sum(len(a&b) for a,b in zip(C,C[1:])); g=pg=st3=0; l={p:[0]*L for p in range(1,v+1)}; q={p:[0]*4 for p in l}; met=Counter(); sp=[]
    for w,c in zip(W,C):
        met.update(c); a=[met[frozenset(z)] for z in combinations(range(1,v+1),2)]; sp.append(max(a)-min(a))
        for i,p in enumerate(w): l[p][i//4]+=1; q[p][i%4]+=1
        s=[max(c)-min(c) for c in l.values()]; g=max(g,max(s)); pg=max(pg,max(max(c)-min(c) for c in q.values()))
    x.update(couples=set(met.values()),season_off=sum(max(c)-min(c)>1 for c in l.values()),lane_gap=g,pos_gap=pg,pos_season=max(max(c)-min(c) for c in q.values()),spread=max(sp),spread_sum=sum(sp),spread2=sp.count(2),blocks=d['blocks'],
      clashes=sum(sum(z-1 for z in Counter(e for c in C[a:b] for e in c).values()) for a,b in zip([sum(d['blocks'][:i]) for i in range(4)],[sum(d['blocks'][:i+1]) for i in range(4)]))); return x
for f in (R/'4way/v24_oil.json',R/'4way/v24_oil_lanes.json',H.parent/'06-pattern-lanes-fours/v24_oil.json',H/'v24_oil.json',R/'4way/v36_oil.json',R/'4way/v36_oil_lanes.json',H.parent/'15-v36-x2/v36_oil.json',H.parent/'15-v36-x2/even/v36_oil.json',H/'v36_oil.json'): print(f.relative_to(R)); print('  ',m(f))
