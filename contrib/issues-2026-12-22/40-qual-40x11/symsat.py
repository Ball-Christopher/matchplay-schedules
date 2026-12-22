"""Prescribed-symmetry SAT search for the 40-bowler eleven-block draw.
usage: symsat.py CASE [seconds] [blocks] [seed]
A case gives generators, each a triple of permutations (bowlers, lanes, blocks).
Variables are orbits of (bowler, lane, block)."""
import sys, json, time, random, threading
from itertools import combinations
from collections import defaultdict
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType

def cyc(sizes, mult=None):
    """Permutation made of cycles of these lengths, on consecutive points."""
    out, s = [], 0
    for z in sizes:
        out += [s + (i + 1) % z for i in range(z)]; s += z
    return out

def cases(B):
    C = {}
    C['z10a'] = [(cyc([10]*4), cyc([10]), cyc([10]+[1]*(B-10)))]
    C['z10b'] = [(cyc([10]*4), cyc([10]), cyc([5, 5]+[1]*(B-10)))]
    C['z10c'] = [(cyc([10]*4), cyc([5, 5]), cyc([10]+[1]*(B-10)))]
    C['z5'] = [(cyc([5]*8), cyc([5, 5]), cyc([5, 5]+[1]*(B-10)))]
    C['z3'] = [(cyc([1]+[3]*13), cyc([1, 3, 3, 3]), cyc([1]*(B-9)+[3]*3))]
    C['z3b'] = [(cyc([1]*4+[3]*12), cyc([1, 3, 3, 3]), cyc([1]*(B-9)+[3]*3))]
    C['z4'] = [(cyc([4]*10), cyc([4, 4, 1, 1]), cyc([4, 4]+[1]*(B-8)))]
    C['z4b'] = [(cyc([4]*10), cyc([4, 4, 2]), cyc([4, 4]+[1]*(B-8)))]
    C['z4c'] = [(cyc([4]*10), cyc([4, 4, 2]), cyc([4, 4, 2]+[1]*(B-10)))]
    C['z2'] = [(cyc([2]*20), cyc([2]*5), cyc([2]*5+[1]*(B-10)))]
    C['z6'] = [(cyc([1, 3]+[6]*6), cyc([1, 3, 6]), cyc([1]*(B-9)+[3, 6]))]
    C['z5f'] = [(cyc([5]*8), cyc([5, 5]), cyc([1]*B))]
    C['z5m'] = [(cyc([5]*8), cyc([5, 5]), cyc([5]+[1]*(B-5)))]
    return C

def solve(gens, B, limit, seed=0, M=10, K=4, solver='cadical195'):
    n = M*K
    def orbits(items, act):
        rep = {}
        for it in items:
            if it in rep: continue
            rep[it] = it; st = [it]
            while st:
                u = st.pop()
                for g in gens:
                    v = act(g, u)
                    if v not in rep: rep[v] = it; st.append(v)
        return rep
    X = orbits([(p, l, b) for p in range(n) for l in range(M) for b in range(B)],
               lambda g, u: (g[0][u[0]], g[1][u[1]], g[2][u[2]]))
    ids = list(dict.fromkeys(X.values()))
    if seed: random.Random(seed).shuffle(ids)
    num = {r: i+1 for i, r in enumerate(ids)}
    v = lambda p, l, b: num[X[p, l, b]]
    top = len(num); cl = set()
    clauses = []
    def add(c): clauses.append(list(c))
    def card(lits, k, kind):
        nonlocal top
        cnt = defaultdict(int)
        for x in lits: cnt[x] += 1
        # repeated literals: allowed by CardEnc as separate inputs through copies
        L = []
        for x, m in cnt.items():
            L.append(x)
            for _ in range(m-1):
                top += 1; add([-top, x]); add([top, -x]); L.append(top)
        e = getattr(CardEnc, kind)(lits=L, bound=k, top_id=top, encoding=EncType.seqcounter)
        top = max(top, e.nv); clauses.extend(e.clauses)
    done = set()
    def once(key):
        if key in done: return False
        done.add(key); return True
    for p in range(n):
        for b in range(B):
            L = tuple(sorted(v(p, l, b) for l in range(M)))
            if once(('pb', L)): card(L, 1, 'equals')
        for l in range(M):
            L = tuple(sorted(v(p, l, b) for b in range(B)))
            if once(('pl', L)):
                add(set(L)); card(L, 2, 'atmost')
    for l in range(M):
        for b in range(B):
            L = tuple(sorted(v(p, l, b) for p in range(n)))
            if once(('lb', L)): card(L, K, 'equals')
    P = orbits(list(combinations(range(n), 2)), lambda g, u: tuple(sorted((g[0][u[0]], g[0][u[1]]))))
    for p, q in set(P.values()):
        cnt = defaultdict(int)
        for l in range(M):
            for b in range(B):
                a, c = sorted((v(p, l, b), v(q, l, b))); cnt[a, c] += 1
        L = []
        for (a, c), m in cnt.items():
            if m > 1: add([-a] if a == c else [-a, -c])
            elif a == c: L.append(a)
            else: top += 1; add([-a, -c, top]); L.append(top)
        if len(L) > 1: card(L, 1, 'atmost')
    print('vars', len(num), 'all', top, 'clauses', len(clauses), flush=True)
    s = Solver(name=solver, bootstrap_with=clauses)
    r = s.solve()
    if not r: return r, None
    m = set(x for x in s.get_model() if x > 0)
    return True, [[[p for p in range(n) if v(p, l, b) in m] for l in range(M)] for b in range(B)]

def check(d):
    n = len(d[0])*4; met = set(); M = len(d[0])
    vis = [[0]*M for _ in range(n)]
    for blk in d:
        assert sorted(x for g in blk for x in g) == list(range(n))
        for l, g in enumerate(blk):
            assert len(g) == 4
            for x in g: vis[x][l] += 1
            for e in combinations(g, 2):
                assert e not in met; met.add(e)
    assert all(1 <= z <= 2 for r in vis for z in r)
    return True

if __name__ == '__main__':
    name = sys.argv[1]; limit = int(sys.argv[2]) if len(sys.argv) > 2 else 600
    B = int(sys.argv[3]) if len(sys.argv) > 3 else 11
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    import signal; signal.alarm(limit)          # ends only this process: undecided
    t = time.time()
    r, d = solve(cases(B)[name], B, limit, seed)
    print(name, 'blocks', B, 'seed', seed, 'SAT' if r else 'UNSAT', round(time.time()-t, 1), flush=True)
    if d:
        check(d); json.dump(d, open(f'found_{name}_B{B}_s{seed}.json', 'w')); print('checked')
