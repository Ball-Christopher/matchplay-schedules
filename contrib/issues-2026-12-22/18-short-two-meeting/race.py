"""Race every layout of some groups: python3 race.py NAME groups seconds seed OUT.json [maxorbits] [sample]
Two annealers at a time. Rounds: all layouts at 0.5M moves x 2 runs, then the best quarter at 4 times the work, and so on; the last few repeat till time is up."""
import sys, subprocess, time, random, json, os, collections, itertools
from concurrent.futures import ThreadPoolExecutor
from layouts import layouts, build, expand
name, gs, secs, seed, out = sys.argv[1], sys.argv[2].split(','), float(sys.argv[3]), int(sys.argv[4]), sys.argv[5]; mo = int(sys.argv[6]) if len(sys.argv) > 6 else 12; smp = int(sys.argv[7]) if len(sys.argv) > 7 else 400
T0, T1 = os.environ.get('T0', '0.7'), os.environ.get('T1', '0.25'); rng = random.Random(seed); t0 = time.time(); pool = []; tag = f'tmp/rc_{name}_{os.getpid()}'; found = []
Z3 = {'b26': {(8, 3), (8, 2), (6, 2)}, 'b23': set()}.get(name)
def ok(m, cb, cw):
    if Z3 is None or m % 3: return True
    if m % 5 == 0: return False
    s = lambda t: sum(c for c in t if c % 3 == 0) // 3
    return (s(cb), s(cw)) in Z3
for g in gs:
    G, L = layouts(name, g, mo, ok); n = len(L); L = rng.sample(L, min(n, smp)); print(name, g, n, 'layouts,', len(L), 'taken', f'{time.time()-t0:.0f}s', flush=True)
    for i, l in enumerate(L):
        f = f'{tag}_{g}_{i}'; t, B, W, reps = build(name, G, l); open(f + '.cfg', 'w').write(t); pool.append(dict(f=f, lab=(g, tuple(tuple(z for k, c in enumerate(m) for z in [G.size[k]] * c) for m in l[0]), tuple(z for k, c in enumerate(l[1]) for z in [G.size[k]] * c)), B=B, W=W, reps=reps, best=999))
def job(p, mv, runs):
    if found or time.time() - t0 > secs: return
    o = subprocess.run(['nice', '-n', '10', 'tmp/gan', p['f'] + '.cfg', str(rng.randrange(1 << 30)), '600', T0, T1, str(mv), p['f'] + '.sol', str(runs)], capture_output=True, text=True).stdout
    if 'FOUND' in o: p['best'] = 0; found.append(p); return
    if ' best ' in o:
        l = o.strip().split('\n')[-1]; b = int(l.split(' best ')[1].split()[0]); p['best'] = min(p['best'], b); p['h'] = l.split('hist')[1][:60]; p['K'] = l.split(' K ')[1].split()[0]
mv, runs = 0.5, 2
with ThreadPoolExecutor(int(os.environ.get('CPU', '2'))) as ex:
    while pool and not found and time.time() - t0 < secs:
        list(ex.map(lambda p: job(p, mv, runs), pool)); pool.sort(key=lambda p: p['best'])
        print(f'{len(pool)} at {mv}M x {runs}, {time.time()-t0:.0f}s:', [(p['best'], p.get('K'), *p['lab']) for p in pool[:4]], flush=True)
        if len(pool) <= 4: print(pool[0].get('h')); runs = 20
        pool = pool[:max(3, len(pool) // 4)]; mv = min(mv * 3, 40)
for p in found[:1]:
    W = expand(p['B'], p['W'], p['reps'], p['f'] + '.sol'); v = len(p['B'][0]); c = collections.Counter(e for w in W for b in w for e in itertools.combinations(sorted(b), 2))
    assert len(c) == v * (v - 1) // 2 and set(c.values()) == {1} and all(sorted(x for b in w for x in b) == list(range(1, v + 1)) for w in W)
    json.dump({'players': v, 'weeks': W, 'symmetry': str(p['lab'])}, open(out, 'w')); print('FOUND', name, p['lab'], f'{time.time()-t0:.0f}s, checked, written to', out)
os.system(f'rm -f {tag}_*')
