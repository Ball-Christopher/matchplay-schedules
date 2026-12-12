"""Covers by annealing, then scoring and exact lanes by CP-SAT, until a draw has exact lanes.
usage: search.py COVER_BIN v weeks lanepairs '4433 4442 ...' seeds iters outdir [mix e.g. 0-5-2] [first_seed]
Each trial draws a random multiset of the listed week shapes."""
import os, random, subprocess, sys, time
from asymlib import *
b, v, R, n, shapes, seeds, it, out = sys.argv[1:9]; v, R, n = int(v), int(R), int(n); shapes = shapes.split()
want = [tuple(map(int, sys.argv[9].split('-')))] if len(sys.argv) > 9 and sys.argv[9] != '-' else mixes(v, R)
first = int(sys.argv[10]) if len(sys.argv) > 10 else 1
done = set(); nc = 0; t0 = time.time()
for seed in range(first, first + int(seeds)):
    if len(done) == len(want): break
    random.seed(seed); spec = ','.join(sorted((random.choice(shapes) for _ in range(R)), reverse=True))
    r = subprocess.run([b, str(v), spec, str(seed), it], capture_output=True, text=True)
    if r.returncode: print(seed, r.stderr.strip(), flush=True); continue
    nc += 1; W = read(r.stdout); L = None
    for mix in want:
        if mix in done: continue
        s = score(W, mix, 30)
        if isinstance(s, str): print(seed, spec, 'cover;', mix, s, flush=True); continue
        if L is None: L = lanes(W, n, 60)
        if L[2] is None:
            print(seed, spec, mix, 'SCORED, exact lanes', L[0], flush=True)
            f = f'{out}/unlaned_v{v}_{R}w_{"-".join(map(str, mix))}_{seed}.txt'; open(f, 'w').write(r.stdout); continue
        f = f'{out}/v{v}_{R}w_{"-".join(map(str, mix))}.json'
        write(f, W, s, L[2], n, mix, 0, f'Simulated annealing (cover.c, weeks {spec}, seed {seed}) until every couple shares a lane pair; '
              'CP-SAT chose the scored night of each couple and exact lanes; tools/positions.py ordered the groups.')
        print(seed, spec, mix, 'EXACT', f, f'{time.time()-t0:.0f}s', flush=True); done.add(mix)
print('covers', nc, 'mixes done', sorted(done), 'of', want)
