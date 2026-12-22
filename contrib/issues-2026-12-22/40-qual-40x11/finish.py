"""Turn ext5b output into finished draws, all scored by a separate checker and by qualifying/model.py.
usage: finish.py OUT.json FILE..."""
import sys, json, subprocess
from itertools import combinations
from pathlib import Path
H = Path(__file__).resolve().parent; Q = H.parents[2]/'qualifying'
sys.path.insert(0, str(Q)); sys.dont_write_bytecode = True
import model
from ortools.sat.python import cp_model
def expand(v):
    sh = lambda p, k: p//5*5 + (p+k)%5
    pt, fx = v[:40], v[40:]; d = []
    for g in range(5):
        blk = [None]*10
        for k in range(10): blk[k//5*5+(k%5+g)%5] = [sh(p, g) for p in pt[4*k:4*k+4]]
        d.append(blk)
    for f in range(6): d.append([[sh(p, j) for p in fx[8*f+4*t:8*f+4*t+4]] for t in (0, 1) for j in range(5)])
    return d
def expand10(v):    # output of ten.c; bowler 10t+x
    S, off = v[0], v[1:]; d = [[[] for _ in range(10)] for _ in range(11)]; e = 0
    for b in range(6-2*S):
        for t in range(4):
            for x in range(10): d[b][(x+off[e])%10].append(10*t+x)
            e += 1
    for i in range(S):
        b = 6-2*S+2*i
        for t in range(4):
            for p in (0, 1):
                for x in range(10): d[b if x%2 == p else b+1][(x+off[e])%10].append(10*t+x)
                e += 1
    for t in range(4):
        for r in range(5):
            for g in range(5):
                for x in range(10):
                    if (x-g)%5 == r: d[6+g][(x+off[e])%10].append(10*t+x)
            e += 1
    return d
def check(d):       # written apart from the search
    met = set()
    for blk in d:
        assert len(blk) == 10 and sorted(sum(blk, [])) == list(range(40))
        for g in blk:
            for a in g:
                for b in g:
                    if a < b: assert (a, b) not in met; met.add((a, b))
    assert len(d) == 11 and len(met) == 660
    for p in range(40): assert sorted(sum(p in blk[l] for blk in d) for l in range(10)) == [1]*9+[2]
def seats(d):       # positions 2 or 3 times each, left lane 5 or 6 times
    m = cp_model.CpModel(); x = {}
    for b, blk in enumerate(d):
        for l, g in enumerate(blk):
            for p in g:
                for q in range(4): x[p, b, q] = m.new_bool_var('')
                m.add_exactly_one(x[p, b, q] for q in range(4))
            for q in range(4): m.add_exactly_one(x[p, b, q] for p in g)
    for p in range(40):
        for q in range(4): m.add_linear_constraint(sum(x[p, b, q] for b in range(11)), 2, 3)
        m.add_linear_constraint(sum(x[p, b, q] for b in range(11) for q in (0, 2)), 5, 6)
    s = cp_model.CpSolver(); s.parameters.num_workers = 2; s.parameters.max_time_in_seconds = 60
    assert s.solve(m) in (cp_model.OPTIMAL, cp_model.FEASIBLE)
    return [[sorted(g, key=lambda p: next(q for q in range(4) if s.value(x[p, b, q]))) for g in blk] for b, blk in enumerate(d)]
def key(d):
    r = model.evaluate(d); r['links'] = model.links(d); return r, (r['score'], model.full_key(r))
if __name__ == '__main__':
    best = None
    for f in [a for a in sys.argv[2:] if a[0] != '-']:
        for line in open(f):
            if not line.startswith(('SOL', 'TEN')): continue
            d = (expand if line[0] == 'S' else expand10)(list(map(int, line.split()[1:]))); check(d)
            print('valid; sharing', model.sharing(d), 'lambda2', model.links(d)['lambda2'], flush=True)
            if '--quick' in sys.argv: continue
            out = subprocess.run([str(H/'order')]+(['strict'] if '--strict' in sys.argv else []), input=' '.join(str(p) for w in d for g in w for p in g), capture_output=True, text=True).stdout
            if out.startswith('none'): print('no such order'); continue
            o = list(map(int, [l for l in out.splitlines() if l.startswith('order')][0].split()[1:]))
            lp = list(map(int, [l for l in out.splitlines() if l.startswith('lanepos')][0].split()[1:]))
            e = [[None]*10 for _ in range(11)]
            for i, b in enumerate(o):
                for l in range(10): e[i][lp[l]] = d[b][l]
            e = seats(e); new = {p: i for i, p in enumerate(sum(e[0], []))}
            e = [[[new[p] for p in g] for g in w] for w in e]; check(e)
            r, k = key(e); print(k, flush=True)
            if best is None or k < best[0]: best = (k, e)
    pub = [[[p-1 for p in g] for g in w] for w in next(s for s in json.load(open(Q/'schemes.json'))['schemes'] if s['id'] == 'M10_K4_B11')['draw']]
    print('published', key(pub)[1])
    if best:
        json.dump({'id': 'M10_K4_B11', 'draw': [[[p+1 for p in g] for g in w] for w in best[1]]}, open(sys.argv[1], 'w'))
        print('best     ', best[0]); print(key(best[1])[0])
