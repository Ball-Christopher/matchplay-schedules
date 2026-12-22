"""Controls for exact37: every layout of small seasons with mix 1/1/k, no counting filter. Compares the verdict with and without the
symmetry shortcuts, and with a separate CP-SAT model built straight from the definition. usage: controls.py weeks group... """
import random, sys, subprocess, os, itertools, collections, json
import actions, layout
from ortools.sat.python import cp_model
R = int(sys.argv[1]); N = 3 * R - 2
class Any:
    def __contains__(s, x): return True
    def __iter__(s): return iter((f, w) for f in range(N + 1) for w in range(R + 1))
actions.NB[R] = N; actions.MIX[R] = (1, 1, R - 2); actions.T3[R] = Any(); actions.T2 = Any()
def cps(name, sec):
    d = json.load(open(f'cfgs/{name}.json')); G = [tuple(g) for g in layout.close([tuple(g) for g in d['gens']])]
    m = cp_model.CpModel(); seen = {}; item = collections.defaultdict(list); ones = collections.defaultdict(list); twos = collections.defaultdict(list)
    shapes = {n: [s for k in range(1, 7) for s in itertools.combinations(list(itertools.combinations(range(n), 2)), k) if len({x for e in s for x in e}) == n and (n < 4 or len(s) > 2)] for n in (2, 3, 4)}
    for w in d['reps']:
        for n in (2, 3, 4):
            for b in itertools.combinations(range(N), n):
                for s in shapes[n]:
                    key = (w, frozenset(frozenset(b[i] for i in e) for e in s))
                    if key in seen: continue
                    orb = {(g[w], frozenset(frozenset(g[x] for x in e) for e in key[1])) for g in G}
                    for k in orb: seen[k] = 1
                    E = collections.Counter(e for _, h in orb for e in h); S = collections.Counter((u, x) for u, h in orb for x in frozenset().union(*h))
                    D = collections.Counter((x, sum(x in e for e in h)) for _, h in orb for x in frozenset().union(*h))
                    if max(E.values()) > 1 or max(S.values()) > 1 or any(c > 1 for (x, k), c in D.items() if k < 3): continue
                    v = m.new_bool_var('')
                    for e in E: item[e].append(v)
                    for u in S: item[u].append(v)
                    for (x, k), c in D.items():
                        if k < 3: item['d', x, k].append(v)
    need = [frozenset(e) for e in itertools.combinations(range(N), 2)] + [(N + u, x) for u in range(R) for x in range(N)] + [('d', x, k) for x in range(N) for k in (1, 2)]
    for i in need: m.add_exactly_one(item[i])
    s = cp_model.CpSolver(); s.parameters.num_workers = 1; s.parameters.max_time_in_seconds = sec; return s.status_name(s.solve(m))
tab = collections.Counter()
for g in sys.argv[2:]:
    actions.run(R, g)
    names = [f[:-4] for f in os.listdir('cfgs') if f.startswith(f'{R}_{g}_') and f.endswith('.txt')]; random.Random(1).shuffle(names)
    for nm in names[:40]:
        r = [subprocess.run(['./ex8', f'cfgs/{nm}.txt', '5', 'ctl.sol', *x], env={**os.environ, 'FREE': '1'}, capture_output=True, text=True).stdout.split() for x in ((), ('nosym',))]
        v = [x[3] if len(x) > 3 else '?' for x in r]; c = cps(nm, 10); tab[g, *v, c] += 1
        if 'FOUND' in v and 'INFEASIBLE' in v + [c]: print('DISAGREE', nm, v, c)
        if c in ('OPTIMAL', 'FEASIBLE') and 'INFEASIBLE' in v: print('DISAGREE', nm, v, c)
        for e in ('txt', 'json'): os.remove(f'cfgs/{nm}.{e}')
for k in sorted(tab): print(R, N, *k, tab[k], flush=True)
