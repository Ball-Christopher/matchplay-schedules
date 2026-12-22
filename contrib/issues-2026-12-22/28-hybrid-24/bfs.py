"""Grow the pool of seasons: take one, keep only one of its symmetries (order 2, 3 or 4) and a random part of its groups, and solve the rest exactly.
usage: bfs.py minutes worker season_glob     pool/<hash>.json holds one season per class of group set (all sortings into weeks come from reweek.py)"""
import sys, json, glob, os, time, random, subprocess, hashlib, pynauty, layout
from classes import graph, cert, check, blocks
T = time.time() + 60 * float(sys.argv[1]); me = sys.argv[2]; random.seed(int(me)); os.makedirs('pool', exist_ok=True)
def key(W): return hashlib.md5(cert(graph(W, False))).hexdigest()[:10]
def elements(W):
    g = graph(W); gens, m, e, _, _ = pynauty.autgrp(g); gens = [tuple(x) for x in gens]
    if not gens: return []
    G = layout.close(gens); out = {}
    for x in G:
        o, y = 1, x
        while y != G[0]: y = tuple(x[i] for i in y); o += 1
        if o in (2, 3, 4): out.setdefault((o, sum(x[i] == i for i in range(24)), sum(x[i] == i for i in range(88, 97))), x)
    return [(k, x) for k, x in out.items()]
def add(W):
    check(W); h = key(W); f = f'pool/{h}.json'
    if not os.path.exists(f): json.dump({'weeks': W}, open(f, 'w')); print(f'{time.time()-T+60*float(sys.argv[1]):.0f}s new', h, 'symmetries', round(pynauty.autgrp(graph(W, False))[1]), len(os.listdir('pool')), flush=True); return True
for f in glob.glob(sys.argv[3]): add(json.load(open(f))['weeks'])
tries = 0
while time.time() < T:
    tries += 1
    F = sorted(glob.glob('pool/*.json') + glob.glob('seasons/r*.json')); f = random.choice(F); W = json.load(open(f))['weeks']; E = elements(W)
    if not E: continue
    (o, fb, fw), x = random.choice(E); n = f'b{me}'
    layout.cfg(n, [list(x[:24])], [[i - 88 for i in x[88:]]], (1, 2, 6)); e = json.load(open(f'cfgs/{n}.json'))
    open(f'cfgs/{n}.near', 'w').write('# 0\n' + ''.join(' | '.join(' '.join(str(p - 1) for p in q) for q in W[r - 24]) + ' | \n' for r in e['reps']))
    k = random.choice({2: (18, 20, 22, 25, 28), 3: (8, 12, 16), 4: (6, 8, 10, 14)}[o]); out = f'cfgs/{n}.out'
    if os.path.exists(out): os.remove(out)
    subprocess.run(['./exact6', f'cfgs/{n}.txt', '3', out], env=dict(os.environ, NEAR=f'cfgs/{n}.near', KEEP=str(k), CAP='400000', SEED=str(random.randrange(10**6)), MORE='1'), capture_output=True)
    if os.path.exists(out):
        for i, V in enumerate(blocks(n, out)):
            if i >= 6000: break
            if add(V): print('   from', f, 'element', o, fb, fw, 'keep', k, flush=True)
print('END normal, tries', tries)
