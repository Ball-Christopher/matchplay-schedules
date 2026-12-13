"""Lanes by annealing inside the rotating family (see sym_lanes.py for the family):
finds the week orbits of x -> x+1 (bowler = n*class + x + 1), checks that the input lanes
already rotate with it, and runs ./anneal with orbit moves.  Groups, patterns, week order kept.
usage: sym_anneal.py in.json out.json n seconds seed   (anneal weights via env, e.g. WF, WP, T0, T1, ROUNDS)"""
import sys, os, json, subprocess, tempfile
here = os.path.dirname(os.path.abspath(__file__))
src, dst, n, secs, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], sys.argv[5]
d = json.load(open(src)); v = d['players']; L = v // 3
W = [[tuple(sorted(w[3 * l:3 * l + 3])) for l in range(L)] for w in d['weeks']]
sig = lambda p: ((p - 1) // n) * n + ((p - 1) % n + 1) % n + 1
rot = lambda l, i: (l // n) * n + (l % n + i) % n
idx = {frozenset(w): i for i, w in enumerate(W)}
orb = [None] * len(W); ph = [0] * len(W); no = 0
for w0 in range(len(W)):
    if orb[w0] is not None: continue
    cur = w0; j = 0
    while True:
        orb[cur] = no; ph[cur] = j
        sh = {tuple(sorted(sig(p) for p in t)): rot(l, 1) for l, t in enumerate(W[cur])}
        nx = idx[frozenset(sh)]
        if nx != cur: assert all(W[nx][l] == t for t, l in sh.items()), 'input lanes do not rotate'
        if nx == w0: break
        if nx == cur: break
        cur = nx; j += 1
    no += 1
with tempfile.TemporaryDirectory() as tmp:
    open(tmp + '/orb.txt', 'w').write('\n'.join('%d %d' % (o, p) for o, p in zip(orb, ph)))
    r = subprocess.run([here + '/anneal', src, dst, secs, seed], env=dict(os.environ, ORBITS=tmp + '/orb.txt', N=str(n), FIXWEEKS='1'), capture_output=True, text=True)
print(r.stdout.strip(), r.stderr.strip())
o = json.load(open(dst)); o['method'] = d.get('method', '') + ' | Lanes re-made by sym_anneal.py: annealing with the lanes rotating in the week orbits of x -> x+1 mod %d (free in invariant weeks).' % n
json.dump(o, open(dst, 'w'), indent=1)
