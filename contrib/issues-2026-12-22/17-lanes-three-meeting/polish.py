"""python3 polish.py OUT.json SECONDS_BUDGET_ITER restarts SOURCE.json [SOL]   Low-temperature lanes3 from an exact season (a file, or every line of
SOL applied to SOURCE), keeping season counts exact; keeps the best by (off, repeats, within-round visits out, same-lane moves) weighted as RW."""
import sys, json, os, subprocess, tempfile, run3, measure
out, it, rs, src = sys.argv[1:5]; d = json.load(open(src)); starts = [d]
if len(sys.argv) > 5: items = run3.text(d)[1]; starts = [run3.apply(d, items, l) for l in open(sys.argv[5]) if l.startswith('BEST 0')]
rw = float(os.environ.get('RW', 1)); best = None
key = lambda m: (m['off'], m['repeats'] + m['wraps'], rw * m['round_out'] + m['same'])
env = {**os.environ, 'WO': os.environ.get('WO', '0'), 'RELABEL': '1', 'WS': '12', 'WR': str(rw), 'WM': '1', 'WG': '12', 'T0': os.environ.get('T0', '2'), 'T1': '.3', 'PL': '.3'}
for k, s in enumerate(starts):
    s, d0 = s, s; txt, items = run3.text(d0)
    r = subprocess.run(['nice', '-n', '10', run3.HERE + '/tmp/lanes3', str(k), it, rs], input=txt, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, env=env).stdout.strip().split('\n')
    c = run3.apply(d0, items, r[-1]); run3.dump(c, out + '.tmp'); m = measure.measure(out + '.tmp'); assert not m['faults'], m['faults']
    if best is None or key(m) < best: best = key(m); os.replace(out + '.tmp', out); print(k, {x: m[x] for x in ('off', 'round_out', 'same', 'same_worst', 'repeats', 'wraps', 'pos')}, flush=True)
if os.path.exists(out + '.tmp'): os.remove(out + '.tmp')
