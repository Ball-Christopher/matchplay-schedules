"""Covers with lane pairs built in (lanecover.c), then CP-SAT scoring.
usage: lanesearch.py BIN v weeks lanepairs 'shapes' trials iters nout outdir [mix|-] [first_seed]"""
import random, subprocess, sys, time
from collections import Counter
from asymlib import *
import asymlib; asymlib.WORKERS = 4
b, v, R, n, shapes, trials, it, nout, out = sys.argv[1:10]; v, R, n = int(v), int(R), int(n); shapes = shapes.split()
want = [tuple(map(int, sys.argv[10].split('-')))] if len(sys.argv) > 10 and sys.argv[10] != '-' else mixes(v, R)
first = int(sys.argv[11]) if len(sys.argv) > 11 else 1; done = set(); st = Counter(); t0 = time.time()
for seed in range(first, first + int(trials)):
    if len(done) == len(want): break
    random.seed(seed); spec = ','.join(sorted((random.choice(shapes) for _ in range(R)), reverse=True))
    r = subprocess.run([b, str(v), str(n), spec, str(seed), it, nout], capture_output=True, text=True)
    print(seed, r.stderr.strip(), f'{time.time()-t0:.0f}s', dict(st), flush=True)
    for block in r.stdout.strip().split('\n\n'):
        if not block: continue
        ent = [[e for e in l.split('|')] for l in block.splitlines()]
        W = [[list(map(int, e.split())) for e in wk if e != '-'] for wk in ent]
        L = {}
        for w, wk in enumerate(ent):
            i = 0
            for l, e in enumerate(wk):
                if e != '-': L[w, i] = l; i += 1
        for mix in want:
            if mix in done: continue
            s = score(W, mix, 30); st[mix, s if isinstance(s, str) else 'SCORED'] += 1
            if isinstance(s, str): continue
            f = f'{out}/v{v}_{R}w_{"-".join(map(str, mix))}_{n}p.json'
            write(f, W, s, L, n, mix, 0, f'Simulated annealing with lane pairs built in (lanecover.c, weeks {spec}, seed {seed}) until every couple '
                  'shares a lane pair; CP-SAT chose the scored night of each couple; tools/positions.py ordered the groups.')
            print(mix, 'EXACT', f, flush=True); done.add(mix)
print('done', sorted(done), 'of', want, dict(st))
