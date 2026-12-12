"""Driver for joint.cpp: python3 joint.py v a2/a3/a4 w1,w2[,w3] total_sec per_config_sec seed OUT.json
Samples week shapes at random among those that meet the counting conditions, and anneals each."""
import sys, os, random, subprocess, time, json
from season_counts import shapes
v, mix, ws, tot, per, seed, out = int(sys.argv[1]), list(map(int, sys.argv[2].split('/'))), list(map(int, sys.argv[3].split(','))), float(sys.argv[4]), sys.argv[5], int(sys.argv[6]), sys.argv[7]
rng = random.Random(seed); sh = shapes(v); C = v * (v - 1) // 2; G = (v * mix[0] // 2, v * mix[1] // 3, v * mix[2] // 4)
def sample():
    """random shapes per round by hill climbing on the totals"""
    while True:
        S = [[rng.choice(sh) for _ in range(w)] for w in ws]
        def bad():
            t = [sum(x[i] for r in S for x in r) for i in range(3)]
            return sum(abs(sum(a + 3 * b + 6 * c for a, b, c in r) - C) for r in S) + 2 * sum(abs(a - b) for a, b in zip(t, G))
        b = bad()
        for _ in range(4000):
            if b == 0: return S
            r = rng.randrange(len(ws)); i = rng.randrange(ws[r]); old = S[r][i]; S[r][i] = rng.choice(sh); n = bad()
            if n <= b or rng.random() < 0.02: b = n
            else: S[r][i] = old
t0 = time.time(); k = 0
while time.time() - t0 < tot:
    S = sample(); k += 1
    cfg = f"{v} {len(ws)}\n{' '.join(map(str, mix))}\n"
    for r in S:
        cfg += f'{len(r)}\n'
        for a, b, c in r: z = [4] * c + [3] * b + [2] * a; cfg += f"{len(z)} {' '.join(map(str, z))}\n"
    p = subprocess.run(['nice', '-n', '10', os.environ['JOINT_BIN'], str(seed * 1000 + k), per], input=cfg, capture_output=True, text=True)
    print(k, p.stderr.strip(), [sorted(r) for r in S] if 'FOUND' in p.stderr else '', flush=True)
    if 'FOUND' in p.stderr:
        W = [[] for _ in ws]
        for l in p.stdout.strip().split('\n'):
            r, *g = l.split('|'); W[int(r)].append([list(map(int, x.split())) for x in g])
        json.dump({'players': v, 'mix': mix, 'rounds': W}, open(out, 'w')); break
