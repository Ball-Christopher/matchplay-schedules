"""Exact three-meeting seasons for V-2 and V-3 bowlers (V = 16, 28, 40) from the library's exact season for V in V-1 weeks.
There a bowler visits each of the n = V/4 lane pairs 4 times, except one lane pair 3 times, and each lane pair is missed by four bowlers.
So one more week with everybody on the lane pair they miss makes all counts 4. Leave out 2 or 3 bowlers; put the extra week in any round;
CP-SAT chooses who scores in that round, so that every couple scores once and all season mixes are equal.
usage: extra_week.py v OUTDIR seed wanted [seconds per model]"""
import json, sys, random, os
from itertools import combinations
from collections import Counter
from ortools.sat.python import cp_model
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(HERE + '/../../..'); sys.path[:0] = [ROOT + '/tools', HERE]
import positions; from run3 import dump
def build(d, v, drop, last, sec, seed):
    """season without `drop`, extra week added to round `last`; None (with the reason) if it can't be scored fairly"""
    V, n = d['players'], d['lane_pairs']; U = (V - 1) // 3; keep = [p for p in range(1, V + 1) if p not in drop]; ren = {p: i for i, p in enumerate(keep, 1)}
    B = [[[[ren[p] for p in g if p not in drop] for g in w] for w in d['weeks'][r * U:(r + 1) * U]] for r in range(3)]
    if any(len(g) < 2 for b in B for w in b for g in w): return 'group of one'
    c = Counter((p, l) for b in B for w in b for l, g in enumerate(w) for p in g); P = range(1, v + 1); miss = {p: [l for l in range(n) if c[p, l] == 3] for p in P}
    assert all(len(m) == 1 for m in miss.values())
    x = [[p for p in P if miss[p] == [l]] for l in range(n)]
    if any(len(g) == 1 for g in x): return 'group of one in the extra week'
    mix = {p: Counter(len(g) - 1 for r, b in enumerate(B) if r != last for w in b for g in w if p in g) for p in P}   # nights already fixed
    if V - v == 3 and V > 16 and max(c[1] for c in mix.values()) > 1: return 'two 2-way nights in the other rounds'
    W = B[last] + [x]; m = cp_model.CpModel(); y = {(t, *q): m.NewBoolVar('') for t, w in enumerate(W) for g in w for q in combinations(sorted(g), 2)}
    for q in combinations(P, 2): m.AddExactlyOne([y[t, *q] for t in range(len(W)) if (t, *q) in y])
    one, two = m.NewIntVar(0, 3 * U + 1, ''), m.NewIntVar(0, 3 * U + 1, '')      # the common season mix
    for p in P:
        z = [[], []]
        for t, w in enumerate(W):
            g = next(g for g in w if p in g); s = sum(y[t, *sorted((p, q))] for q in g if q != p); a = [m.NewBoolVar('') for _ in range(3)]
            m.AddExactlyOne(a); m.Add(s == a[0] + 2 * a[1] + 3 * a[2]); z[0].append(a[0]); z[1].append(a[1])
        m.Add(sum(z[0]) + mix[p][1] == one); m.Add(sum(z[1]) + mix[p][2] == two)
    m.Minimize(one)
    s = cp_model.CpSolver(); s.parameters.num_workers = 1; s.parameters.max_time_in_seconds = sec; s.parameters.random_seed = seed; st = s.Solve(m)
    if st not in (2, 4): return s.StatusName(st)
    k = V // 4; out = []
    for r, b in enumerate(B):
        for t, w in enumerate(W if r == last else b):
            row = []
            for l, g in enumerate(w):
                sc = [list(q) for q in combinations(sorted(g), 2) if r != last or s.Value(y[t, *q])]; row.append((l, g, None if len(sc) == len(g) * (len(g) - 1) // 2 else sc))
            out.append(row)
    for size in (2, 3, 4):
        a = positions.assign([[g for _, g, _ in w if len(g) == size] for w in out], size)
        for w, nw in zip(out, a):
            q = iter(nw)
            for i, (l, g, sc) in enumerate(w):
                if len(g) == size: w[i] = (l, next(q), sc)
    return {'players': v, 'lane_pairs': n, 'lambda': 3, 'blocks': [U + (r == last) for r in range(3)], 'rounds': [f'hybrid/seasons/v{V}_{3 * U}w'],
            'method': f'The exact {V}-bowler season in {3 * U} weeks without bowlers {drop}, plus one week in round {last + 1} with every bowler on the lane pair visited three times so far (extra_week.py); scoring couples of that round by CP-SAT; positions by equitable edge-colouring (tools/positions.py).',
            'weeks': [[{'group': g, 'scored': sc} if sc else g for _, g, sc in w] for w in out]}, s.Value(one), s.Value(two)
if __name__ == '__main__':
    v, outdir, seed, want = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); sec = float(sys.argv[5]) if len(sys.argv) > 5 else 20
    V = -(-v // 4) * 4; src = {16: 'v16_15w_0-0-15', 28: 'v28_27w_0-0-27', 40: 'v40_39w_0-0-39'}[V]; d = json.load(open(f'{ROOT}/hybrid/seasons/{src}.json'))
    rng = random.Random(seed); C = [(D, l) for D in combinations(range(1, V + 1), V - v) for l in range(3)]; rng.shuffle(C); why = Counter(); got = 0
    for D, l in C:
        r = build(d, v, list(D), l, sec, seed)
        if isinstance(r, str): why[r] += 1; sum(why.values()) % 500 == 0 and print(dict(why), flush=True); continue
        s, one, two = r; got += 1; print('solved', D, l + 1, one, two, flush=True); why[f'solved {one}/{two}'] += 1; dump(s, f'{outdir}/x{v}_{"-".join(map(str, D))}_{l + 1}.json')
        if got == want: break
    print(v, 'choices', len(C), dict(why), flush=True)
