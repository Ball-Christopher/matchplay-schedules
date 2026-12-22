"""From near-exact lanes, make many exact lane maps close by (lanemap, clashes with the weeks penalised) and let SAT re-sort the weeks for each.
usage: repair.py problems.in lanefast_output maxE K secs seed clashweight"""
import sys, random, subprocess, time, collections
from mapweeks import weeks, save
inp, res, mE, K, T, seed, cw = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), sys.argv[7]; rng = random.Random(seed)
t = list(map(int, open(inp).read().split())); i = 0; P = []
while i < len(t):
    v, R, n = t[i:i+3]; i += 3; W = []
    for _ in range(R):
        k = t[i]; i += 1; w = []
        for _ in range(k): s = t[i]; w.append(t[i+1:i+1+s]); i += 1 + s
        W.append(w)
    P.append(W)
L = open(res).read().split('\n'); S = []
for j, l in enumerate(L):
    f = l.split()
    if 'best' in l and int(f[4]) <= mE: W = P[int(f[0])]; S.append((int(f[4]), [(g, w, x) for w in range(11) for g, x in zip(W[w], map(int, L[j+1+w].split()))]))
print(len(S), 'starts'); t0 = time.time(); tl = collections.Counter(); cl = collections.Counter(); lp = 0
while time.time() - t0 < T:
    e, G = rng.choice(S); b = [g for g, w, x in G]
    s = f'30 11 9 {len(b)}\n' + '\n'.join(f'{len(g)} ' + ' '.join(map(str, g)) for g in b) + '\n' + ' '.join(f'{w} {x}' for g, w, x in G)
    r = subprocess.run(['./lanemap', '0.45', '0.15', '1e6', '10', str(rng.randrange(1 << 30)), cw], input=s, capture_output=True, text=True); tl['mapfail'] += r.stderr.count('fail')
    for l in sorted(set(r.stdout.splitlines()), key=lambda l: int(l.split()[0])):
        la = list(map(int, l.split())); cl[la[0]] += 1; z = weeks(b, la[1:], 30, 11, 9, K, 10, rng); tl['SAT' if z else 'UNSAT' if z is False else 'timeout'] += 1
        if z: save(b, la[1:], z, 9, K, f'des/rep_K{K}_{seed}.json'); print('FOUND', dict(tl), sorted(cl.items()), f'{time.time()-t0:.0f}s'); sys.exit()
print(dict(tl), sorted(cl.items()))
