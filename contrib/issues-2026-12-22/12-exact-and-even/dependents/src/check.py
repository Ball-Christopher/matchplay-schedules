"""verify.py on a temporary copy, the same on a damaged copy, round 1 / vacancy against ../v*_oil, and the table against the library files."""
import json,shutil,subprocess,sys,tempfile
from pathlib import Path
H=Path(__file__).resolve().parents[1]; R=H.parents[3]; sys.path.insert(0,str(H/'src')); from vac import measure
def run(name,hit):
    with tempfile.TemporaryDirectory() as t:
        t=Path(t); shutil.copy(R/'verify.py',t); (t/'3way').mkdir(); (t/'4way').mkdir()
        for f in H.glob('v*.*'): shutil.copy(f,t/'4way')
        if hit: f=t/f'4way/{name}.json'; d=json.loads(f.read_text()); w=d['weeks'][20]; w[0],w[5]=w[5],w[0]; f.write_text(json.dumps(d))
        r=subprocess.run([sys.executable,'verify.py'],cwd=t,capture_output=True,text=True); print(('damaged '+name if hit else 'verify'),'exit',r.returncode); hit or print(r.stdout)
run('',0)
for n in sorted(f.stem for f in H.glob('v*.json')): run(n,1)
J=lambda f:json.load(open(f))
for V in (36,24):
    o=J(H.parent/f'v{V}_oil.json')['weeks']
    f=H/f'v{V}_oil_x2.json'
    if f.exists(): print(V,'round 1 unchanged seat for seat:',J(f)['weeks'][:V-1]==o)
    x=J(H/f'v{V}_vacant.json')['weeks']; m={}; ok=all(m.setdefault(a,b)==b for u,w in zip(o,x) for a,b in zip(u,w)) and len(set(m.values()))==V; print(V,'vacancy is a renaming of the round:',ok,{a:b for a,b in m.items() if a!=b})
def tab(t,fs):
    print('\n'+t); M=[measure((d:=J(f))['weeks'],d['players'],d.get('vacant'),d.get('blocks')) for f in fs]
    for k in dict.fromkeys(k for r in M for k in r): print(f'{k:16}',*(f'{str(r.get(k,"-")):>28}' for r in M))
L=R/'4way'
for t,fs in (('36 x2: v36_oil_x2, _7pat, new',[L/'v36_oil_x2.json',L/'v36_oil_x2_7pat.json',H/'v36_oil_x2.json']),('24 x2: v24_oil_x2, new',[L/'v24_oil_x2.json',H/'v24_oil_x2.json']),('35: library, new',[L/'v36_vacant.json',H/'v36_vacant.json']),('23: v24_vacant, v24_even_vacant, new',[L/'v24_vacant.json',L/'v24_even_vacant.json',H/'v24_vacant.json']),('24 one round: v24, v24_even, new',[L/'v24.json',L/'v24_even.json',H.parent/'v24_oil.json'])):
    if all(f.exists() for f in fs): tab(t,fs)
