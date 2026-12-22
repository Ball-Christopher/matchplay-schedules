"""Basin hopping between short low-temperature anneals: keeps the best states and restarts from them.
usage: pool.py cfg startfile seconds seed Mmoves [T0 list]"""
import sys, subprocess, os, random, time
cfg, start, secs, seed, mm = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), sys.argv[5]; T0 = sys.argv[6].split(',') if len(sys.argv) > 6 else ['0.2', '0.25', '0.3', '0.35', '0.4']
random.seed(seed); nw = None; tag = f's/pool_{cfg}_{seed}'
def load(f):
    L = open(f).read().strip('\n').split('\n'); i = [k for k, l in enumerate(L) if l.startswith('#')] + [len(L)]
    return [(int(L[a][1:]), '\n'.join(L[a:b])) for a, b in zip(i, i[1:])]
pool = load(start); t0 = time.time(); best = 99; n = 0
while time.time() - t0 < secs:
    n += 1; open(tag + '.init', 'w').write('\n'.join(b for _, b in pool) + '\n'); near = tag + '.sol.near'
    if os.path.exists(near): os.remove(near)
    T = random.choice(T0)
    r = subprocess.run(['./gan2', f'cfgs/{cfg}.txt', str(seed * 10000 + n), '6', T, str(min(float(T), 0.2)), mm, tag + '.sol'], env=dict(os.environ, INIT=tag + '.init', DUMP=str(best + 2 if best < 99 else 40)), capture_output=True, text=True).stdout
    if 'FOUND' in r: print(r[-300:]); break
    if 'fit' in r: print(r); break
    new = load(near) if os.path.exists(near) else []
    A = {b: c for c, b in (pool if best < 99 else []) + new}; b0 = min(list(A.values()) + [best])
    if b0 < best: best = b0; print(f'{cfg} seed {seed} {time.time()-t0:.0f}s T {T} best {best}', flush=True)
    pool = [(c, b) for b, c in A.items() if c <= best + 1]; random.shuffle(pool); pool = sorted(pool, key=lambda x: x[0])[:40] or load(start)
print('end', cfg, 'best', best, 'rounds', n)
