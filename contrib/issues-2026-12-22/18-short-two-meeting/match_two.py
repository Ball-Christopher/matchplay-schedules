"""A two-round season from one one-meeting file (plain groups; two 2-way matches may share a lane pair). Both rounds keep that file's lanes; round 2's
bowlers and lane pairs are renamed so every bowler's two rounds add up to floor/ceil visits on every lane pair, and no group
repeats. python3 match_two.py ROUND.json OUT.json seconds seed"""
import sys, json, random, time
from collections import Counter
src, out, secs, seed = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4])
d = json.load(open(src)); v, n, W = d['players'], d['lane_pairs'], d['weeks']; R = len(W); rng = random.Random(seed)
cells = lambda e: [] if e is None else e['wrapped'] if isinstance(e, dict) else [e]
own = [[0] * n for _ in range(v + 1)]
for w in W:
    for l, e in enumerate(w):
        for p in sum(cells(e), []): own[p][l] += 1
lo, hi = 2 * R // n, -(-2 * R // n); best = 0; t0 = time.time(); tries = 0; B = range(1, v + 1); G = {frozenset(g) for w in W for e in w for g in cells(e)}
while time.time() - t0 < secs:
    tries += 1; pi = list(range(n)); rng.shuffle(pi)       # lane l of round 2 becomes pi[l]
    inv = [0] * n
    for l, x in enumerate(pi): inv[x] = l
    ok = {b: [q for q in B if all(lo <= own[b][x] + own[q][inv[x]] <= hi for x in range(n))] for b in B}
    if any(not c for c in ok.values()): continue
    for c in ok.values(): rng.shuffle(c)
    owner = {}
    def aug(b, seen):
        for q in ok[b]:
            if q not in seen:
                seen.add(q)
                if q not in owner or aug(owner[q], seen): owner[q] = b; return True
        return False
    k = sum(aug(b, set()) for b in B)
    if k > best: best = k; print('matched', k, 'of', v, 'after', tries, flush=True)
    if k == v:
        W2 = []
        for w in W:
            row = [None] * n
            for l, e in enumerate(w):
                c = [[owner[p] for p in g] for g in cells(e)]; row[pi[l]] = None if not c else c[0] if len(c) == 1 else {'wrapped': c}
            W2.append(row)
        if any(frozenset(g) in G for w in W2 for e in w for g in cells(e)): continue
        json.dump({'players': v, 'lane_pairs': n, 'lambda': 2, 'blocks': [R, R], 'weeks': W + W2}, open(out, 'w')); print('FOUND', tries); break
print('tries', tries, 'best', best)
