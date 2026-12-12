"""Three rounds whose own lane layouts are exact: choose lane-pair permutations at random, then match bowlers to slots
of rounds 2 and 3 together (a 3-dimensional matching, solved by CP-SAT) so that all cumulative lane counts are exact.
The rounds may be unfair: only triples of slots whose mixes add up to the season mix are allowed (`cls` is not used).
usage: tri_match.py OUT.json ROUND1 ROUND2 ROUND3 [seconds] [seed]   (rounds as in build_season.py)"""
import sys, os, json, random, time
from itertools import combinations
from collections import defaultdict
from ortools.sat.python import cp_model
import build_season as B, check_multi
out, specs = sys.argv[1], sys.argv[2:5]; sec = float(sys.argv[5]) if len(sys.argv) > 5 else 300; rng = random.Random(int(sys.argv[6]) if len(sys.argv) > 6 else 1)
rs = [B.load(s) for s in specs]; v, n = rs[0][1], rs[0][2]; R = [len(r[0]) for r in rs]
own = []; mix = []          # per round and slot: lane counts, and nights scoring 1, 2, 3 opponents
for W, *_ in rs:
    deg = [defaultdict(int) for _ in range(v)]
    for t, w in enumerate(W):
        for l, g, s in w:
            for a, b in s or combinations(g, 2): deg[a - 1][t] += 1; deg[b - 1][t] += 1
    mix.append([tuple(list(d.values()).count(k) for k in (1, 2, 3)) for d in deg])
T = [sum(m[q][k] for m in mix for q in range(v)) / v for k in range(3)]; assert all(x == int(x) for x in T), T
for W, *_ in rs:
    c = [[0] * n for _ in range(v)]
    for w in W:
        for l, g, s in w:
            for p in g: c[p - 1][l] += 1
    own.append(c)
cum = [sum(R[:i + 1]) for i in range(3)]; lo = [x // n for x in cum]; hi = [-(-x // n) for x in cum]; t0 = time.time(); tried = solved = 0; most = 0
def options(pi, near=False):
    inv = [[p.index(l) for l in range(n)] for p in pi]; c2 = defaultdict(list); opt = []
    for q in range(v): c2[tuple(own[2][q][inv[2][l]] for l in range(n)), mix[2][q]].append(q)
    c1 = [[own[1][q][inv[1][l]] for l in range(n)] for q in range(v)]
    for b in range(v):
        for q in range(v):
            need = tuple(int(t) - x - y for t, x, y in zip(T, mix[0][b], mix[1][q]))
            s = [x + y for x, y in zip(own[0][b], c1[q])]
            if min(s) < lo[1] or max(s) > hi[1]: continue
            if near:            # also triples that leave the bowler one visit over and one short
                for (k, c), rr in c2.items():
                    if c != need: continue
                    dev = sum(max(lo[2] - x - y, x + y - hi[2], 0) for x, y in zip(s, k))
                    if dev <= 2: opt += [(b, q, r, int(dev > 0)) for r in rr]
            elif lo[2] == hi[2]: opt += [(b, q, r) for r in c2.get((tuple(lo[2] - x for x in s), need), ())]
            else: opt += [(b, q, r) for (k, c), rr in c2.items() if c == need and all(lo[2] <= x + y <= hi[2] for x, y in zip(s, k)) for r in rr]
    return opt
NEAR = bool(os.environ.get('NEAR')); best = 99     # NEAR=1: fewest bowlers off when an exact matching is not found
while time.time() - t0 < sec:
    pi = [list(range(n)), rng.sample(range(n), n), rng.sample(range(n), n)]; tried += 1; opt = options(pi)
    if len(opt) < 6 * v:                       # few options: climb over lane swaps first
        stale = 0
        while stale < 60 and time.time() - t0 < sec:
            p = [list(x) for x in pi]; r = rng.randrange(1, 3); i, j = rng.sample(range(n), 2); p[r][i], p[r][j] = p[r][j], p[r][i]; o2 = options(p)
            stale = 0 if len(o2) > len(opt) else stale + 1
            if len(o2) >= len(opt): pi, opt = p, o2
    most = max(most, len(opt))
    if NEAR: opt = options(pi, True)
    if any(len({o[i] for o in opt}) < v for i in range(3)): continue
    m = cp_model.CpModel(); x = [m.NewBoolVar('') for _ in opt]; solved += 1
    for i in range(3):
        by = defaultdict(list)
        for o, y in zip(opt, x): by[o[i]].append(y)
        for k in by: m.AddExactlyOne(by[k])
    if NEAR: m.Minimize(sum(y for o, y in zip(opt, x) if o[3])); best < 99 and m.Add(sum(y for o, y in zip(opt, x) if o[3]) < best)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 15 if NEAR else 30; s.parameters.num_workers = 4
    if s.Solve(m) not in (cp_model.OPTIMAL, cp_model.FEASIBLE): continue
    to = [{b: b for b in range(v)}, {}, {}]
    for o, y in zip(opt, x):
        if s.Value(y): to[1][o[1]] = o[0]; to[2][o[2]] = o[0]
    rounds = [[[(pi[r][l], [to[r][p - 1] + 1 for p in g], sc and [(to[r][a - 1] + 1, to[r][b - 1] + 1) for a, b in sc]) for l, g, sc in w] for w in rs[r][0]] for r in range(3)]
    real = B.match_rounds; B.match_rounds = lambda RR, *a: [[[(l, g) for l, g, sc in w] for w in W] for W in rounds]   # reuse build() for positions and output
    d = B.build(specs, n); d.pop('lanes_by'); d['rounds'] = [os.path.relpath(p, B.ROOT) if os.path.isabs(p) else p for p in specs]
    d['method'] = 'Three one-meeting rounds (`rounds`), each with its own exact lane layout; bowlers of rounds 2 and 3 relabelled together by a 3-dimensional matching (tri_match.py) so that lanes stay exact; positions by equitable edge-colouring (tools/positions.py).'
    B.dump(d, out); print(json.dumps(check_multi.check(out)), flush=True); best = check_multi.check(out)['lanes_off']; B.match_rounds = real
    if best == 0: break
print(f'{tried} lane permutations, {solved} solved, most options {most}, {time.time() - t0:.0f} s')
