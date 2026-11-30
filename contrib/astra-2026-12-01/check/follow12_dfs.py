"""Independent DFS: can each group's directed 4-cycle be chosen so no ordered pair repeats?"""
import json, sys, time
from itertools import permutations

ROOT = sys.argv[1]

def cycles(g):
    out = []
    for t in permutations(g[1:]):
        c = (g[0],) + t
        out.append(frozenset(zip(c, c[1:] + c[:1])))
    return out

def feasible(blocks):
    groups = [cycles(tuple(g)) for b in blocks for g in b]
    used = set(); nodes = [0]
    def go(rem):
        nodes[0] += 1
        if not rem: return True
        best, opts = None, None
        for i in rem:                     # fewest remaining options first
            o = [c for c in groups[i] if not (c & used)]
            if best is None or len(o) < len(opts):
                best, opts = i, o
                if not o: return False
        r2 = [i for i in rem if i != best]
        for c in opts:
            used.update(c)
            if go(r2): return True
            used.difference_update(c)
        return False
    return go(list(range(len(groups)))), nodes[0]

def norm(design):
    # archive: blocks as strings of 12 chars, or lists; map chars to ints
    def m(x):
        return x if isinstance(x, int) else '123456789TE0'.index(x) if isinstance(x, str) and len(x) == 1 else x
    return [[[m(x) for x in g] for g in b] for b in design]

schemes = json.load(open(f'{ROOT}/qualifying/schemes.json'))['schemes']
pub = next(s for s in schemes if s['id'] == 'M3_K4_B10')['draw']
cands = [('published', pub)]
arch = json.load(open(f'{ROOT}/contrib/astra-2026-11-24/results/designs12.json'))
print('archive sample:', repr(arch[0][0])[:80], len(arch), [len(d) for d in arch])
for i, d in enumerate(arch, 1):
    d = norm(d)
    for j in range(len(d)):
        cands.append((f'design {i} -block {j+1}', d[:j] + d[j+1:]))
# control: a 9-block prefix should usually be feasible (sanity that the search can say yes)
cands.append(('control: published first 9 blocks', pub[:9]))
cands.append(('control: published first 5 blocks', pub[:5]))
t = time.time(); n_unsat = 0
for name, b in cands:
    assert all(sorted(x for g in blk for x in g) == sorted(x for g in b[0] for x in g) for blk in b), name
    ok, nodes = feasible(b)
    if name.startswith('control') or ok:
        print(name, 'FEASIBLE' if ok else 'infeasible', nodes)
    else:
        n_unsat += 1
print(f'{n_unsat} of {len(cands) - 2} candidates infeasible, {time.time() - t:.1f}s')
