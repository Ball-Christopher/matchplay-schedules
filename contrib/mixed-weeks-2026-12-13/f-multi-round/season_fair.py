"""Season-fair seasons for V-2 and V-3 bowlers, V = 16, 28, 40: L rounds in L*(V-1)/3 + 1 weeks.

Rounds 1..L-1 are the one-meeting fours round on V bowlers without 2 (or 3, not from one foursome) of them: (V-1)/3
weeks, every couple once, every couple in a group scores. They are not fair: the few bowlers who once play 2-way
(class A: 2 bowlers for V-2, 6 for V-3) have one more 1-opponent night and two fewer 2-opponent nights than the rest.
The A sets of these rounds are made disjoint. The last round is an asymmetric draw of (V-1)/3 + 1 weeks whose scoring
nights are chosen again (rescore.py) so that exactly the former A bowlers have one 1-opponent night fewer.
usage: season_fair.py v L cover.json [seconds]"""
import sys, json, os, random
from itertools import combinations
from rescore import rescore
from build_season import build, dump, load, HERE, ROOT
import check_multi
v, L, cover = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; sec = float(sys.argv[4]) if len(sys.argv) > 4 else 60
V = next(x for x in (16, 28, 40) if v < x <= v + 3); k = V - v; U = (V - 1) // 3; os.makedirs(HERE + '/rounds', exist_ok=True)
d = json.load(open(f'{ROOT}/4way/v{V}.json')); B = [[w[i:i + 4] for i in range(0, V, 4)] for w in d['weeks']]
drop = [V - 1, V] if k == 2 else next([a, V - 1, V] for a in range(1, V - 1) if not any({a, V - 1, V} <= set(g) for w in B for g in w))
ren = {p: i for i, p in enumerate([p for p in range(1, V + 1) if p not in drop], 1)}
B = [[[ren[p] for p in g if p not in drop] for g in w] for w in B]
A = sorted({p for w in B for g in w if len(g) == 2 for p in g}); assert all(len(g) > 1 for w in B for g in w)
rest = [p for p in range(1, v + 1) if p not in A]; paths = []
def transfer(seed):
    """a new cover: the same V-k round plus one more week, its groups drawn at random lane by lane so that lanes stay
    exact (needs an exact V round): each bowler goes to a lane pair he has visited floor(U/n) times"""
    rng = random.Random(seed); n = V // 4; lo = U // n; cnt = {(p, l): sum(p in w[l] for w in B) for p in range(1, v + 1) for l in range(n)}
    while True:
        cap = {l: [] for l in range(n)}; order = rng.sample(range(1, v + 1), v)
        def put(p, seen):
            for l in rng.sample(range(n), n):
                if cnt[p, l] > lo or l in seen: continue
                seen.add(l)
                if len(cap[l]) < 4: cap[l].append(p); return True
                for q in rng.sample(cap[l], 4):
                    cap[l].remove(q)
                    if put(q, seen): cap[l].append(p); return True
                    cap[l].append(q)
            return False
        if all(put(p, set()) for p in order) and all(len(g) > 1 for g in cap.values()): return [[(l, g, None) for l, g in enumerate(w)] for w in B + [[cap[l] for l in range(n)]]]
n = V // 4; D = 3 * (U + 1) - (v - 1); sol = None
def attempts():
    if cover != 'auto':
        W, vv, _, _ = load(os.path.abspath(cover)); assert vv == v
        for c in range(1, D // 2 + 1): yield W, c
    else:
        for seed in range(int(os.environ.get('SEED0', 1)), 10 ** 6): yield transfer(seed), 1 + (seed % 4 == 0)
for W, c in attempts():
    kind = lambda a1, m: (a1, D - 2 * a1, len(W) - a1 - (D - 2 * a1), m)
    sol = rescore([merged for merged in [[g for _, g, s in w] for w in W]], v, [kind(c, v - (L - 1) * len(A)), kind(c - 1, (L - 1) * len(A))], sec)
    print('a1 =', c, 'for most:', bool(sol) or rescore.status, flush=True)
    if sol: break
if not sol: sys.exit(1)
for r in range(1, L):
    cls = [0] * v; other = [x for x in range(1, L) if x != r]
    for p in A: cls[p - 1] = r
    for i, x in enumerate(other):
        for p in rest[i * len(A):(i + 1) * len(A)]: cls[p - 1] = x
    f = f'{HERE}/rounds/v{v}_{U}w_unfair_class{r}of{L - 1}.json'; paths.append(f)
    json.dump({'players': v, 'lane_pairs': V // 4, 'weeks': B, 'cls': cls, 'from': f'4way/v{V}.json without bowlers {drop}'}, open(f, 'w'))
sc, kd = sol; cls = [0] * v; i = 0
for p in range(1, v + 1):
    if kd[p - 1]: cls[p - 1] = 1 + i // len(A); i += 1
rows = []
for t, w in enumerate(W):
    row = []
    for j, (l, g, s) in enumerate(w): row.append({'lane': l + 1, 'group': g, 'scored': sc[t][j]})
    rows.append(row)
f = f'{HERE}/rounds/v{v}_{len(W)}w_compensating_for{L - 1}.json'; paths.append(f)
json.dump({'players': v, 'lane_pairs': n, 'weeks': rows, 'cls': cls, 'from': (os.path.relpath(cover, ROOT) + ' with new scoring nights' if cover != 'auto' else f'4way/v{V}.json without bowlers {drop} plus a random lane-exact week, scoring nights by rescore.py')}, open(f, 'w'))
if os.environ.get('ROUNDS_ONLY'): sys.exit()       # tri_match.py joins them
exact = None
for seed in range(1, 4):
    d = build(paths, sec=sec, seed=seed); how = d.pop('lanes_by'); d['rounds'] = [os.path.relpath(p, ROOT) for p in paths]
    d['method'] = __doc__.split('usage')[0].strip().replace('\n', ' ') + f' Lane pairs: {how} (build_season.py).'
    tmp = os.environ['TMP_OUT'] + f'/sf{os.getpid()}.json'; dump(d, tmp); r = check_multi.check(tmp); print(json.dumps(r), flush=True)
    if r['valid'] and (exact is None or r['lanes_off'] < exact): exact = r['lanes_off']; os.replace(tmp, f"{HERE}/v{v}_{r['weeks']}w_{'-'.join(map(str, r['mix_1_2_3'][0]))}_asym.json")
    if exact == 0: break
