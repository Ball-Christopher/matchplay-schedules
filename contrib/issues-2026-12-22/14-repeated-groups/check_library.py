"""Run the library's verify.py on every draw, in a temporary copy laid out like the library, and check JSON and TOML hold the same weeks.
Control: a copy of v24_oil_x2 with two bowlers swapped in one week must be reported."""
import json,os,shutil,subprocess,sys,tempfile,tomllib
H=os.path.dirname(os.path.abspath(__file__))
def run(ctrl):
    with tempfile.TemporaryDirectory() as t:
        shutil.copy(f'{H}/../../../verify.py',t); [os.makedirs(f'{t}/{x}') for x in ('3way','4way')]
        for f in sorted(os.listdir(f'{H}/draws')):
            if f.endswith('.json'):
                assert json.load(open(f'{H}/draws/{f}'))['weeks']==tomllib.load(open(f'{H}/draws/{f[:-5]}.toml','rb'))['schedule']['weeks'],f
            shutil.copy(f'{H}/draws/{f}',f'{t}/3way/{f}')
        if ctrl:
            d=json.load(open(f'{t}/3way/v24_oil_x2.json')); w=d['weeks'][30]; w[0],w[5]=w[5],w[0]; json.dump(d,open(f'{t}/3way/v24_oil_x2.json','w'))
            s=open(f'{t}/3way/v24_oil_x2.toml').read(); a=json.dumps(json.load(open(f'{H}/draws/v24_oil_x2.json'))['weeks'][30]); assert a in s; open(f'{t}/3way/v24_oil_x2.toml','w').write(s.replace(a,json.dumps(w)))
        r=subprocess.run([sys.executable,'verify.py'],cwd=t,capture_output=True,text=True); return r.returncode,r.stdout+r.stderr
print(*run(False)); c=run(True); print('CONTROL',c[0]); print('\n'.join(l for l in c[1].split('\n') if '24' in l))
