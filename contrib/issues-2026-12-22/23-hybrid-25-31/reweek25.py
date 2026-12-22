"""usage: reweek25.py raw.json secs. Lists every set of groups that makes a full week, then every way to sort all 75 groups into ten weeks (complete if it says DONE)."""
import sys, json, time
W = json.load(open(sys.argv[1]))['weeks']; G = [tuple(g) for w in W for g in w]; T = time.time() + float(sys.argv[2])
B = [sum(1 << p - 1 for p in g) for g in G]; at = [[i for i, g in enumerate(G) if p + 1 in g] for p in range(25)]; full = (1 << 25) - 1; C = []
def rec(m, s):
    if m == full: C.append(s); return
    p = next(p for p in range(25) if not m >> p & 1)
    for i in at[p]:
        if not B[i] & m: rec(m | B[i], s | 1 << i)
rec(0, 0); print(len(C), 'possible weeks', flush=True)
has = [[c for c in C if c >> i & 1] for i in range(75)]; allg = (1 << 75) - 1; R = []
def pick(u, L, S):
    if time.time() > T: raise SystemExit(f'TIME {len(R)}')
    if u == allg: R.append(S); return
    n = {}; best = None
    for i in range(75):
        if not u >> i & 1:
            k = [c for c in L if c >> i & 1]
            if best is None or len(k) < len(best): best = k
            if not k: return
    for c in best: pick(u | c, [d for d in L if not d & c], S + [c])
try: pick(0, C, [])
finally:
    print(len(R), 'ways to make ten weeks', flush=True)
    json.dump([[[list(G[i]) for i in range(75) if c >> i & 1] for c in S] for S in R], open('reweek.json', 'w'))
print('DONE')
