"""Join one-meeting rounds into one season file and check it.

  python3 build_season.py OUT.json ROUND ROUND [ROUND] [--lanes n] [--sec s] [--seed k] [--tries t] [--keep1]
ROUND is a path from the repository root to a hybrid file, an asymmetric draw, a 3way/4way one-meeting file
(add :N to drop bowler N), or a raw round {"players","weeks":[[group,...],...],"cls":[...]}.
Rounds 2.. are relabelled by matching (METHODS 6, method 2, with cumulative lane counts) when each round's own
lanes allow it, otherwise lane pairs are reassigned as well by season.cpp (annealing). Positions come from
tools/positions.py run over the whole season, one group size at a time. --keep1 keeps round 1's lane pairs.
`cls` (raw rounds): class numbers per bowler; a bowler's classes must be the same in every round, so the season
mix stays equal while the rounds themselves are not (see README, season-fair seasons)."""
import sys, os, json, subprocess, argparse, tempfile, collections, random, time
from itertools import combinations
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(HERE + '/../../..'); sys.path[:0] = [ROOT + '/tools', HERE]
import positions, check_multi
def load(spec):
    """weeks of (lane or None, group, scored or None), players, lane pairs, classes"""
    path, _, drop = spec.partition(':'); path = path if os.path.isabs(path) else os.path.join(ROOT, path); d = json.load(open(path)); v = d['players']
    if 'group' in d:
        k = d['group']; drop = int(drop) if drop else d.get('vacant'); assert drop in (None, v)
        W = [[(i // k, [p for p in w[i:i + k] if p != drop], None) for i in range(0, v, k)] for w in d['weeks']]
        return W, v - (drop is not None), v // k, None
    W = []; n = d.get('lane_pairs') or max(len(w) for w in d['weeks'])
    for w in d['weeks']:
        out = []
        for L, e in enumerate(w):
            if e is None: continue
            if isinstance(e, dict) and 'wrapped' in e: out += [(L, list(g), None) for g in e['wrapped']]
            elif isinstance(e, dict):
                g, s, l = e['group'], [tuple(x) for x in e['scored']], e.get('lane', L + 1) - 1
                if len(s) == 2 and len({x for q in s for x in q}) == 4: out += [(l, list(q), None) for q in s]   # two 2-way matches
                else: out.append((l, list(g), None if len(s) == len(g) * (len(g) - 1) // 2 else s))
            else: out.append((L, list(e), None))
        W.append(out)
    return W, v, n, d.get('cls')
def relay(w, n):
    """a legal starting lane layout on n lane pairs, fewest wrapped lanes"""
    big = [x for x in w if len(x[1]) > 2]; two = [x for x in w if len(x[1]) == 2]; free = n - len(big); wraps = max(0, len(two) - free)
    assert 2 * free >= len(two), 'too few lane pairs'
    out = [(i, g, s) for i, (_, g, s) in enumerate(big)]; L = len(big)
    for i, (_, g, s) in enumerate(two): out.append((L + (i // 2 if i < 2 * wraps else wraps + i - 2 * wraps), g, s))
    return out
def match_rounds(rounds, v, n, cls, seed, sec, w2, w34):
    """Keep every round's own lane layout. Relabel rounds 2.. by bipartite matching, under a random permutation of the
    lane pairs, so that all cumulative lane counts stay at floor/ceil; keep the relabelling that repeats fewest groups."""
    rng = random.Random(seed); lay = [[[(l, tuple(p - 1 for p in g)) for l, g, s in w] for w in W] for W in rounds]
    cnt = [[0] * n for _ in range(v)]; done = []; used = collections.Counter(); R = 0
    for r, W in enumerate(lay):
        own = [[0] * n for _ in range(v)]
        for w in W:
            for l, g in w:
                for p in g: own[p][l] += 1
        R += len(W); lo, hi = R // n, -(-R // n); best = None; t0 = time.time()
        while time.time() - t0 < (0 if r == 0 else sec / (len(lay) - 1)) or best is None:
            if r and best is None and time.time() - t0 > sec: return None
            pi = list(range(n)); r and rng.shuffle(pi)            # source lane l goes to lane pi[l]
            okk = [[q for q in range(v) if cls[r][q] == cls[0][b] and all(lo <= cnt[b][pi[l]] + own[q][l] <= hi for l in range(n))] for b in range(v)]
            if r == 0:
                if any(b not in okk[b] for b in range(v)): return None
                to = {b: b for b in range(v)}
            else:
                for x in okk: rng.shuffle(x)
                owner = {}
                def aug(b, seen):
                    for q in okk[b]:
                        if q in seen: continue
                        seen.add(q)
                        if q not in owner or aug(owner[q], seen): owner[q] = b; return True
                    return False
                if not all(aug(b, set()) for b in range(v)): continue
                to = owner
            ok = [set(x) for x in okk]; gs = [g for w in W for l, g in w]; at = [[g for g in gs if q in g] for q in range(v)]
            rep = lambda G: sum((w2 if len(g) == 2 else w34) for g in G if used[frozenset(to[p] for p in g)])
            cur = rep(gs)
            for _ in range(3000 if r and cur else 0):
                x, y = rng.sample(range(v), 2)
                if x not in ok[to[y]] or y not in ok[to[x]]: continue
                G = set(at[x] + at[y]); o = rep(G); to[x], to[y] = to[y], to[x]; d = rep(G) - o
                if d > 0: to[x], to[y] = to[y], to[x]
                else: cur += d
            if best is None or cur < best[0]: best = (cur, dict(to), pi)
            if cur == 0: break
        _, to, pi = best; done.append([[(pi[l], [to[p] + 1 for p in g]) for l, g in w] for w in W])
        for w in done[-1]:
            for l, g in w:
                used[frozenset(p - 1 for p in g)] += 1
                for p in g: cnt[p - 1][l] += 1
    return done
def anneal(rounds, v, n, cls, seed, sec, keep1, w2, w34):
    txt = [f'{v} {n} {len(rounds)}']
    for r, W in enumerate(rounds):
        txt += [' '.join(map(str, cls[r])), str(len(W))]
        for w in W: txt += [str(len(w))] + [f"{l} {len(g)} {' '.join(str(p - 1) for p in g)}" for l, g, s in w]
    exe = os.environ.get('SEASON_BIN') or os.path.join(tempfile.gettempdir(), 'season_bin')
    if not os.path.exists(exe): subprocess.run(['c++', '-O3', '-std=c++17', '-w', HERE + '/season.cpp', '-o', exe], check=True)
    out = subprocess.run(['nice', '-n', '10', exe, str(seed), str(sec), str(w2), str(w34), str(int(keep1))], input='\n'.join(txt), capture_output=True, text=True).stdout.split('\n')
    it = iter(out[1:]); res = []
    for W in rounds:
        res.append([])
        for w in W:
            x = list(map(int, next(it).split())); i = 1; res[-1].append([])
            for _ in w: res[-1][-1].append((x[i], [p + 1 for p in x[i + 2:i + 2 + x[i + 1]]])); i += 2 + x[i + 1]
    return res
def build(specs, n=None, sec=60, seed=1, keep1=False, w2=1, w34=3, how='auto'):
    rs = [load(s) for s in specs]; v = rs[0][1]; assert all(r[1] == v for r in rs); n = n or max(r[2] for r in rs)
    cls = [r[3] or [0] * v for r in rs]; rounds = [r[0] for r in rs]; res = None
    if how != 'anneal' and all(r[2] == n for r in rs): res = match_rounds(rounds, v, n, cls, seed, min(sec, 30), w2, w34)
    how = 'matched' if res else 'annealed'
    if not res: 
        rounds = [W if r == 0 and keep1 else [relay(w, n) for w in W] for r, W in enumerate(rounds)]
        for r in range(1, len(rounds)):        # season.cpp only swaps labels within a class, so line the classes up first
            pool = collections.defaultdict(list)
            for b in range(v, 0, -1): pool[cls[0][b - 1]].append(b)
            to = {q: pool[cls[r][q - 1]].pop() for q in range(1, v + 1)}; cls[r] = cls[0]
            rounds[r] = [[(l, [to[p] for p in g], s and [(to[a], to[b]) for a, b in s]) for l, g, s in w] for w in rounds[r]]
        res = anneal(rounds, v, n, cls, seed, sec, keep1, w2, w34)
    weeks = []
    for W, X in zip(rounds, res):
        for w, x in zip(W, X):
            wk = []
            for (_, g, s), (l, m) in zip(w, x):
                ren = dict(zip(g, m)); wk.append((l, m, s and [sorted((ren[a], ren[b])) for a, b in s]))
            weeks.append(wk)
    for k in (2, 3, 4):           # positions over the whole season, per group size
        new = positions.assign([[m for _, m, _ in w if len(m) == k] for w in weeks], k)
        for w, nw in zip(weeks, new):
            q = iter(nw)
            for i, (l, m, s) in enumerate(w):
                if len(m) == k: w[i] = (l, next(q), s)
    final = []
    for w in weeks:
        row = [None] * n
        for l, m, s in w:
            e = {'group': m, 'scored': s} if s else m
            if row[l] is None: row[l] = e
            else: row[l] = {'wrapped': [row[l], m]}
        final.append(row)
    return dict(players=v, lane_pairs=n, **{'lambda': len(rs)}, blocks=[len(W) for W in rounds], weeks=final, lanes_by=how)
def dump(d, out):
    body = ',\n'.join('  [' + ', '.join(json.dumps(e) for e in w) + ']' for w in d['weeks'])
    head = ''.join(f' {json.dumps(k)}: {json.dumps(x)},\n' for k, x in d.items() if k != 'weeks')
    open(out, 'w').write('{\n' + head + ' "weeks": [\n' + body + '\n ]\n}\n')
if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('out'); a.add_argument('rounds', nargs='+'); a.add_argument('--lanes', type=int); a.add_argument('--sec', type=float, default=60)
    a.add_argument('--seed', type=int, default=1); a.add_argument('--keep1', action='store_true'); a.add_argument('--w2', type=float, default=1); a.add_argument('--method', default=''); a.add_argument('--how', default='auto')
    o = a.parse_args(); d = build(o.rounds, o.lanes, o.sec, o.seed, o.keep1, o.w2, how=o.how); how = d.pop('lanes_by')
    d['rounds'] = o.rounds; d['method'] = (o.method + ' ' if o.method else '') + 'Rounds joined by build_season.py: ' + ('rounds 2.. relabelled by bipartite matching under a lane-pair permutation, weeks and groups otherwise unchanged' if how == 'matched' else 'rounds 2.. relabelled and lane pairs reassigned by annealing over the whole season (season.cpp)') + ', positions by equitable edge-colouring.'
    dump(d, o.out); print(json.dumps(check_multi.check(o.out)))
