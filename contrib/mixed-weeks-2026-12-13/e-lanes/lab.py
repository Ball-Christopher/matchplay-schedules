"""Labelled uniformly resolvable designs (hybrid/tools/uniform/labeled2.py) with new seeds, then tested for a
re-resolution into mixed weeks on G lane pairs. usage: lab.py TAG u g lam SIZES TIMEOUT SEED G1[,G2..] """
import sys, os, json, time, subprocess
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '../../../hybrid/tools/uniform'))
sys.dont_write_bytecode = True
from labeled2 import solve
tag, u, g, lam = sys.argv[1], *map(int, sys.argv[2:5]); sizes = list(map(int, sys.argv[5].split(','))); tl = int(sys.argv[6]); seed = int(sys.argv[7])
t0 = time.time(); c = solve(u, g, lam, sizes, tl, seed)
if isinstance(c, str): print(tag, seed, c, f'{time.time()-t0:.0f}s', flush=True); sys.exit()
W = [[[lam * a + (l + j) % lam + 1 for a, l in zip(*b)] for b in k for j in range(lam)] for k in c]
W.append([[lam * (g * i + a) + j + 1 for a in range(g) for j in range(lam)] for i in range(u // g)])
f = f'{H}/runs/{tag}_{seed}.json'; json.dump({'players': u * lam, 'weeks': W}, open(f, 'w')); print(tag, seed, 'design', f'{time.time()-t0:.0f}s', flush=True)
for G in sys.argv[8].split(','):
    print(subprocess.run([sys.executable, H + '/reres.py', f, f[:-5] + f'_G{G}.json', G, '60', '2', '1'], capture_output=True, text=True).stdout.strip(), flush=True)
