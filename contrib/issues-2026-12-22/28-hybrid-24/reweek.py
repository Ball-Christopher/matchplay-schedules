"""usage: reweek.py season...  For each different set of 64 groups: every way to sort it into nine weeks, up to its own symmetries. Writes seasons/r<k>_<i>.json"""
import sys, json, collections, pynauty
from classes import graph, cert, autos
sets = {}
for s in sys.argv[1:]:
    W = json.load(open(f'seasons/{s}.json'))['weeks']; sets.setdefault(cert(graph(W, False)), (s, W))
for k, (s, W) in enumerate(sets.values()):
    B = [tuple(b) for w in W for b in w]; M = [sum(1 << p - 1 for p in b) for b in B]; by = [[i for i in range(64) if M[i] >> p & 1] for p in range(24)]; full = (1 << 24) - 1; cl = []
    def par(u, c):
        if u == full: cl.append(sum(1 << i for i in c)); return
        p = next(p for p in range(24) if not u >> p & 1)
        for i in by[p]:
            if not M[i] & u: par(u | M[i], c + [i])
    par(0, []); sols = []; nodes = 0; ALL = (1 << 64) - 1
    def cov(u, L, c):
        global nodes
        nodes += 1
        if len(c) == 9:
            if u == ALL: sols.append(c)
            return
        cnt = collections.Counter(); best = None                      # group with fewest classes left
        for i in range(64):
            if not u >> i & 1:
                X = [x for x in L if x >> i & 1]
                if best is None or len(X) < len(best): best = X
                if len(best) < 2: break
        for x in best: cov(u | x, [y for y in L if not y & x], c + [x])
    cov(0, cl, []); seen = {}
    for c in sols:
        V = [[list(B[i]) for i in range(64) if x >> i & 1] for x in c]; seen.setdefault(cert(graph(V)), V)
    print(f'r{k} from', s, 'symmetries', autos(graph(W, False)), 'possible weeks', len(cl), 'ways', len(sols), 'different', len(seen), 'nodes', nodes, flush=True)
    for i, V in enumerate(seen.values()):
        json.dump({'weeks': V, 'from': s}, open(f'seasons/r{k}_{i}.json', 'w')); print('  ', f'r{k}_{i}', 'symmetries', autos(graph(V)), 'wraps on 7', sum(max(0, len(w) - 7) for w in V), sorted('/'.join(str(sum(len(g) == s for g in w)) for s in (2, 3, 4)) for w in V))
