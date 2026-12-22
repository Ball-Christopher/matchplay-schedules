"""Re-lay lanes and week order of a two-round season with tools/polish/polish.cpp, then positions afresh.
python3 polish_season.py IN.json OUT.json seconds relabel(0/1)   env POLISH = compiled polish.cpp"""
import sys, os, json, subprocess
ROOT = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../..'); sys.dont_write_bytecode = True
sys.path[:0] = [ROOT + '/tools', ROOT + '/tools/polish', ROOT + '/contrib/mixed-weeks-2026-12-13/f-multi-round']
import positions, check_multi
from metrics import metrics
from build_season import dump
src, out, secs, rel = sys.argv[1:5]; d = json.load(open(src)); n = d['lane_pairs']; v = d['players']; T = out + '.in'
cells = [[[] if e is None else e['wrapped'] if isinstance(e, dict) else [e] for e in w] for w in d['weeks']]
bl = [i for i, b in enumerate(d['blocks']) for _ in range(b)]
o = ['s', v, 0, n, len(cells), *bl, *bl, *[0] * len(cells)]
for w in cells:
    for c in w:
        o.append(len(c))
        for g in c: o += [len(g), *g]
open(T, 'w').write('1\n' + ' '.join(map(str, o)) + '\n')
p = subprocess.run(['nice', '-n', '10', os.environ['POLISH'], T, secs, rel], capture_output=True, text=True); os.remove(T); print(p.stdout.strip())
r = json.loads(p.stderr); W = [[[[r['sig'][b][x] for x in g] for g in cells[ow][l]] for l in oc] for ow, oc, b in zip(r['ow'], r['oc'], bl)]
for k in (2, 3, 4):
    new = positions.assign([[g for c in w for g in c if len(g) == k] for w in W], k)
    for w, nw in zip(W, new):
        q = iter(nw)
        for c in w:
            for i, g in enumerate(c):
                if len(g) == k: c[i] = next(q)
d['weeks'] = [[None if not c else c[0] if len(c) == 1 else {'wrapped': c} for c in w] for w in W]
dump(d, out); print(json.dumps(check_multi.check(out)))
print(metrics({'weeks': W, 'blocks': d['blocks'], 'slots': n}))
