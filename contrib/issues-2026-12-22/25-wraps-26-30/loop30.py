"""30 bowlers on 9 lane pairs with few wraps: random pair deleted from a 1/0/10 design, random weeks (SAT), short lane anneal; keeps the best.
usage: loop30.py design.json EX secs seed laneSecs steps outprefix"""
import json, sys, time, random, subprocess
from res32 import resolve, flat, delete
src, EX, T, seed, LS, N, out = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), sys.argv[5], sys.argv[6], sys.argv[7]
rng = random.Random(seed); bl = [g for w in flat(json.load(open(src))) for g in w]; pairs = [g for g in bl if len(g) == 2]; t0 = time.time(); H = {}; best = 99
while time.time() - t0 < T:
    pr = rng.choice(pairs); b = delete(bl, pr); rng.shuffle(b); W = resolve(b, 30, EX, 20, seed=rng.randrange(1 << 30))
    if not W: continue
    k = sum(max(0, len(w) - 9) for w in W)
    r = subprocess.run(['nice', '-n', '10', './lanean', '0.5', '0.2', N, LS, str(rng.randrange(1, 10 ** 6))], input=f'30 11 9 {k}\n' + '\n'.join(f'{len(w)} ' + ' '.join(f'{len(g)} ' + ' '.join(map(str, g)) for g in w) for w in W), capture_output=True, text=True)
    e = 0 if r.returncode == 0 else int(r.stderr.split()[2]) if 'best' in r.stderr else 98; H.setdefault(k, {}); H[k][e] = H[k].get(e, 0) + 1
    if e < best: best = e; json.dump({'weeks': W, 'lanes': r.stdout.split('\n')[:11], 'violations': e, 'wraps': k, 'deleted': pr}, open(out, 'w')); print('best', e, 'wraps', k, pr, f'{time.time()-t0:.0f}s', flush=True)
    if e == 0: break
print({k: sorted(x.items()) for k, x in H.items()})
