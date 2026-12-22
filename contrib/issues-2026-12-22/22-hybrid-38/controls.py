"""Controls for exact.cpp: all layouts of small groups on small seasons known to exist (no counting filter), solved with and
without symmetry breaking; verdicts must agree, and gan must never solve a layout exact calls infeasible."""
import subprocess, itertools, layout, actions as a, sys, collections
def acts(name):
    G = layout.close(a.GR[name]); n = len(G); idx = {g: i for i, g in enumerate(G)}; mul = [[idx[tuple(x[i] for i in y)] for y in G] for x in G]
    out = []
    for H in layout.subgroups(G, range(n)):
        cos, seen = [], {}
        for x in range(n):
            c = frozenset(mul[x][h] for h in H)
            if c not in seen: seen[c] = len(cos); cos.append(c)
        out.append([[seen[frozenset(mul[idx[g]][x] for x in c)] for c in cos] for g in a.GR[name]])
    return out
def multi(sz, tot):
    if not sz:
        if tot == 0: yield ()
        return
    for c in range(tot // sz[0] + 1):
        for r in multi(sz[1:], tot - c * sz[0]): yield (c,) + r
def gens(A, m, ng):
    res = [[] for _ in range(ng)]
    for k, c in enumerate(m):
        for _ in range(c):
            b = len(res[0])
            for r, p in zip(res, A[k]): r += [b + x for x in p]
    return res
run = lambda *x: subprocess.run(x, capture_output=True, text=True).stdout.split('\n')[-2]
tot = collections.Counter()
for N, R, mix, gs in ((12, 5, (1, 2, 2), 'z3 s3 z6 z4 a4'), (16, 5, (0, 0, 5), 'z3 s3 z6 v4 a4 d6 z4'), (18, 9, (1, 8, 0), 'z12 a4 z3z3 z9'), (18, 8, (1, 5, 2), 'z6 a4 z3z3 z9 z12'), (18, 7, (1, 2, 4), 'z6 a4 s3 z3z3 z9'), (14, 7, (1, 6, 0), 'z6 a4 z3 z12 s3')):
    if 1 * mix[0] + 2 * mix[1] + 3 * mix[2] != N - 1: print('skip', N, mix); continue
    layout.N = N
    for g in gs.split():
        if g=='z3': a.GR['z3']=[a.perm(3,[0,1,2])]
        A = acts(g); sz = [len(x[0]) for x in A]; ng = len(a.GR[g])
        for m in multi(sz, N):
            if m[0] == 0: continue
            for mw in multi(sz, R):
                if len(layout.close([tuple(x) + tuple(N + y for y in z) for x, z in zip(gens(A, m, ng), gens(A, mw, ng))])) != len(layout.close(a.GR[g])): continue
                layout.cfg('T_t', gens(A, m, ng), gens(A, mw, ng), mix)
                e = run('./exact4', 'cfgs/T_t.txt', '4', 's/T1', ).split()[1]; f = run('./exact4', 'cfgs/T_t.txt', '4', 's/T2', 'nosym').split()[1]
                h = 'FOUND' in run('./gan', 'cfgs/T_t.txt', '1', '2', '0.7', '0.25', '0.3', 's/T3', '6') if (e == 'FOUND' or tot[N, R, g, e, f] < 25) else None
                tot[N, R, g, e, f] += 1
                if {e, f} == {'FOUND', 'INFEASIBLE'} or (h and e == 'INFEASIBLE'): print('MISMATCH', N, R, g, m, mw, e, f, h); sys.exit(1)
                if h: tot[N, R, g, 'gan found', e] += 1
    print({k[2:]: v for k, v in tot.items() if k[:2] == (N, R)}, flush=True)
