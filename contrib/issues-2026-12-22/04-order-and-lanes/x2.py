"""x2.py SINGLE X2 : two-round file on the new round 1 (draws/SINGLE). Round 2 keeps its groups and week order; its bowlers and lane pairs are renamed so that
both rounds together are exact and no group comes back, with few same-lane moves and couples where the rounds meet. Positions are chosen for both rounds
at once, and draws/SINGLE takes the same positions, so round 1 stays identical in both files.   e.g. x2.py 3way/v24 3way/v24_x2"""
import sys, json, re, random
import numpy as np
from pathlib import Path
from itertools import combinations
from measure import measure, LIB
from finish import NOTE, better
sys.path.insert(0, str(LIB / 'tools')); from positions import assign
H = Path(__file__).parent / 'draws'
def runs(W):
    c = 1; s = set()
    for wk in W:
        q = {x for g in wk for x in combinations(sorted(g), 2)}
        if q & s: c += 1; s = set()
        s |= q
    return c
def key_(m, mo, W, blocks):
    bl = runs(W); return (m['season'], max(0, m['repgroups'] - mo['repgroups']), 0 if blocks else bl, 20 * max(0, m['gap'][0] - mo['gap'][0]) + 3 * max(0, m['stay'] - mo['stay']) + 3 * max(0, m['consec'] - mo['consec']) + (.1 * max(0, m['gap'][1] - mo['gap'][1]) if m['gap'][0] >= mo['gap'][0] else 0) + .05 * max(0, m['walk'] - mo['walk']), m['stay'] + 1.5 * m['consec'] + .02 * m['gap'][1] + .003 * m['walk'])
def flat(W): return [[x for g in w for x in g] for w in W]
def run(single, x2, tries=150, seed=1, fixed=False):
    f1 = H / (single.replace('/', '_') + '.json'); d1 = json.loads(f1.read_text()); old1 = json.loads((LIB / f'{single}.json').read_text()); old = json.loads((LIB / f'{x2}.json').read_text())
    v, k = old['players'], old['group']; n = v // k; r = len(d1['weeks']); T = len(old['weeks']); lo, hi = T // n, -(-T // n); G = lambda W: [[w[i:i + k] for i in range(0, v, k)] for w in W]
    assert [sorted(map(sorted, w)) for w in G(old['weeks'][:r])] == [sorted(map(sorted, w)) for w in G(old1['weeks'])], 'x2 does not start with the present round 1'
    A, B = G(d1['weeks']), G(old['weeks'][r:]); ca = np.zeros((v + 1, n), int); cb = np.zeros((v + 1, n), int)
    for W, c in ((A, ca), (B, cb)):
        for wk in W:
            for l, g in enumerate(wk):
                for p in g: c[p, l] += 1
    # Round 2 keeps its groups, lanes and order up to names: sg renames its bowlers, pi its lane pairs. Annealed for exact season lanes, no group of round 1 again,
    # and few same-lane moves and couples at the change of round.
    rng = random.Random(seed); T1 = np.zeros((v + 1,) * k, bool)
    from itertools import permutations
    for wk in A:
        for g in wk:
            for q in permutations(g): T1[q] = True
    g2 = np.array([g for wk in B for g in wk]).T; lastl = np.zeros(v + 1, int); lastg = np.zeros((v + 1, v + 1), int)
    for l, g in enumerate(A[-1]):
        for p in g: lastl[p] = l; lastg[p, g] = 1
    f_l = np.zeros(v + 1, int); fp = [c for g in B[0] for c in combinations(g, 2)]; fa = np.array(fp).T
    for l, g in enumerate(B[0]):
        for p in g: f_l[p] = l
    rep0 = old.get('repeated_groups', 0); rows = np.arange(1, v + 1)
    def cost(sg, pi):
        inv = np.empty(v + 1, int); inv[sg] = np.arange(v + 1); s = ca[1:] + cb[inv[1:]][:, ipi(pi)]; off = (np.maximum(0, lo - s) + np.maximum(0, s - hi)).sum()
        return 4 * off + 6 * max(0, int(T1[tuple(sg[g2])].sum()) - rep0) + 1.0 * int((pi[f_l[rows]] == lastl[sg[rows]]).sum()) + 1.5 * int(lastg[sg[fa[0]], sg[fa[1]]].sum())
    def ipi(pi):
        q = np.empty(n, int); q[pi] = np.arange(n); return q
    mo = measure(old); sols = {}; blocks = d1.get('blocks'); oil = 'oil' in x2
    import os, time; t0 = time.time(); LIM = float(os.environ.get('LIM', 90))
    import subprocess
    if os.environ.get('RFILE'): sols[(0,)] = json.load(open(os.environ['RFILE']))['R']   # round 2 found elsewhere (turn18.py)
    if k == 3 and os.environ.get('NAMES'):   # names.cpp finds the names; here they are only scored
        inp = f"{v} {k} {r} {lo} {hi} {rep0}\n" + '\n'.join(' '.join(str(x - 1) for g in wk for x in g) for wk in A + B) + '\n'
        q = subprocess.run(['nice', './names', str(seed), *os.environ['NAMES'].split()], input=inp, capture_output=True, text=True); print('   names:', q.stdout.count('|') // 2, 'exact; last runs', q.stderr.split('\n')[-4:])
        cand = [([0] + [int(x) + 1 for x in y.split('|')[1].split()], list(map(int, y.split('|')[2].split()))) for y in q.stdout.strip().split('\n') if y]
        for sg, pi in cand:
            R = [[None] * n for _ in B]
            for i, wk in enumerate(B):
                for l in range(n): R[i][pi[l]] = [sg[x] for x in wk[l]]
            z = dict(old); z['weeks'] = flat(A + R); m = measure(z); sols[key_(m, mo, A + R, blocks)] = R
    for t in range(0 if os.environ.get('NAMES') or os.environ.get('RFILE') else 100000):
        if t >= tries and (min(sols)[0] == min(sols)[1] == 0 and min(sols)[3] <= 0 or time.time() - t0 > LIM): break
        sg = np.arange(v + 1); pi = np.arange(n); e = cost(sg, pi)
        N = int(os.environ.get('N', 4000))
        for it in range(N):
            Tm = float(os.environ.get('T0', 4)) * (0.05 ** (it / N)); u = sg.copy(); y = pi.copy()
            if rng.random() < .7: i, j = rng.sample(range(1, v + 1), 2); u[i], u[j] = u[j], u[i]
            else: i, j = rng.sample(range(n), 2); y[i], y[j] = y[j], y[i]
            f = cost(u, y)
            if f <= e or rng.random() < np.exp((e - f) / Tm): sg, pi, e = u, y, f
        R = [[None] * n for _ in B]
        for i, wk in enumerate(B):
            for l in range(n): R[i][pi[l]] = [int(sg[x]) for x in wk[l]]
        z = dict(old); z['weeks'] = flat(A + R); m = measure(z)
        sols[key_(m, mo, A + R, blocks)] = R
    best = min(sols.items(), key=lambda q: q[0]); print('   key', best[0])
    if fixed:   # round 1's rows are already shared with another two-round file: round 2's positions by CP-SAT (tools/polish/x2write.py)
        import x2write
        try: W = x2write.positions(A + best[1], r, k, v, 1)[0]
        except AssertionError: W = x2write.positions(A + best[1], r, k, v, 2)[0]
    else: W = assign(A + best[1], k)
    d = dict(old); d['weeks'] = flat(W)
    # patterns: oil files keep their own; the others get the fewest consecutive clash-free runs (greedy is optimal)
    if 'blocks' in old:
        if oil or 'blocks' in d1: q = old['blocks']; b1 = d1.get('blocks') or q[:0]; bl = list(b1) + list(q[len(b1):]) if b1 else q
        else:
            bl = []; seen_ = set(); b = 0
            for wk in W:
                cp = {c for g in wk for c in combinations(sorted(g), 2)}
                if cp & seen_: bl.append(b); b = 0; seen_ = set()
                seen_ |= cp; b += 1
            bl.append(b)
        d['blocks'] = bl
    m, mo = measure(d), measure(old); real = range(1, v + 1); lane = {p: [0] * n for p in real}; pos = {p: [0] * k for p in real}
    for wk in W:
        for l, g in enumerate(wk):
            for q, p in enumerate(g): lane[p][l] += 1; pos[p][q] += 1
    d['lane_counts'] = {str(p): lane[p] for p in real}; d['position_counts'] = {str(p): pos[p] for p in real}; meet = {c: 0 for c in combinations(real, 2)}; ps = []
    for wk in W:
        for g in wk:
            for c in combinations(sorted(g), 2): meet[c] += 1
        ps.append(max(meet.values()) - min(meet.values()))
    d['prefix_spread'] = ps
    s1 = {tuple(sorted(g)) for wk in W[:r] for g in wk}; again = sum(tuple(sorted(g)) in s1 for wk in W[r:] for g in wk)
    if 'repeated_groups' in d: d['repeated_groups'] = again
    assert again == old.get('repeated_groups', 0); d['lane_off_bowlers'] = m['bowlers_off']; d['lane_balance_exact'] = m['bowlers_off'] == 0
    note = f"Round 1 re-laid on 22 December 2026, week order and lane pairs together, and round 2's bowlers and lane pairs renamed to match (contrib/issues-2026-12-22/04-order-and-lanes)."
    d['method'] = old['method'].rstrip() + ' ' + note
    head, tail = (LIB / f'{x2}.toml').read_text().split('[schedule]', 1); L = []
    for ln in head.rstrip('\n').split('\n'):
        if re.match(r'#   block \d+:', ln): continue
        if ln.startswith('# Oil-pattern blocks'):
            L.append(f"# Oil-pattern blocks (consecutive weeks): {' + '.join(map(str, d['blocks']))} = {T} weeks{ln.split(f'= {T} weeks', 1)[1]}"); a = 0
            for i, b in enumerate(d['blocks']): L.append(f'#   block {i + 1}: weeks {a + 1}-{a + b}'); a += b
            continue
        if ln.startswith(f'# Weeks 1-{r} are '): ln = f'# Weeks 1-{r} are {Path(single).name} unchanged.'
        L.append(re.sub(r'([Ww]orst prefix spread) \d+', lambda z: f'{z[1]} {max(ps)}', ln))
    L.append('# ' + note); out = H / x2.replace('/', '_')
    out.with_suffix('.json').write_text(json.dumps(d, indent=1) + '\n')
    out.with_suffix('.toml').write_text('\n'.join(L) + '\n[schedule]' + tail.split('weeks = [')[0] + 'weeks = [\n' + ''.join(f'  {json.dumps(w)},\n' for w in d['weeks']) + ']\n')
    if fixed: assert W[:r] == A
    # round 1's rows from the joint positions go back into the one-round file
    W1 = flat(W[:r]); d1['weeks'] = W1; pc = {p: [0] * k for p in real}; pg = []
    for wk in W[:r]:
        for g in wk:
            for q, p in enumerate(g): pc[p][q] += 1
        pg.append(max(max(c) - min(c) for c in pc.values()))
    d1['position_counts'] = {str(p): pc[p] for p in real}
    for key in ('position_prefix_spread', 'prefix_position_spread'):
        if key in d1: d1[key] = pg
    f1.write_text(json.dumps(d1, indent=1) + '\n'); t = f1.with_suffix('.toml'); a = t.read_text().split('weeks = [\n')[0]
    t.write_text(a + 'weeks = [\n' + ''.join(f'  {json.dumps(w)},\n' for w in W1) + ']\n')
    if not oil and 'blocks' not in d1: [z.pop(q, None) for z in (m, mo) for q in ('patt', 'pattrep')]   # its patterns are only a count of clash-free runs
    print(x2, 'better on', better(m, mo), 'patterns', len(old.get('blocks', [])), '->', len(d.get('blocks', [])))
    for q in ('season', 'spread', 'gap', 'stay', 'consec', 'walk', 'posgap', 'repgroups', 'patt', 'pattrep'):
        if q in m: print(f'   {q}: {mo[q]} -> {m[q]}')
if __name__ == '__main__': run(*sys.argv[1:3], seed=int(sys.argv[3]) if len(sys.argv) > 3 else 1, fixed=len(sys.argv) > 4)
