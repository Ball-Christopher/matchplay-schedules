import itertools, sys
sys.setrecursionlimit(10000)
INF = 9
def week(x, y):
    if y == INF: return x
    if x == INF: return y
    return ((x + y) * 5) % 9          # (x+y)/2 mod 9
edges = [(x, y) for x in range(10) for y in range(x + 1, 10)]
eid = {e: i for i, e in enumerate(edges)}
# rainbow perfect matchings
rm = []
def rec(rem, used, cur):
    if not rem: rm.append(tuple(cur)); return
    x = rem[0]
    for y in rem[1:]:
        w = week(x, y)
        if used >> w & 1: continue
        rec([z for z in rem[1:] if z != y], used | 1 << w, cur + [(x, y)])
rec(list(range(10)), 0, [])
print("rainbow perfect matchings:", len(rm))
# symmetry group x -> u x + t
def img(m, u, t):
    f = lambda x: x if x == INF else (u * x + t) % 9
    return tuple(sorted(tuple(sorted((f(a), f(b)))) for a, b in m))
G = [(u, t) for u in (1, 2, 4, 5, 7, 8) for t in range(9)]
reps = sorted({min(img(m, u, t) for u, t in G) for m in rm})
print("classes of E0:", len(reps))
# count factorizations containing each rep
byedge = {e: [] for e in edges}
masks = []
for i, m in enumerate(rm):
    mk = 0
    for e in m: mk |= 1 << eid[e]; byedge[e].append(i)
    masks.append(mk)
FULL = (1 << 45) - 1
def count(cov, limit=10**9):
    if cov == FULL: return 1
    # choose uncovered edge with fewest options
    best = None
    for e in edges:
        if cov >> eid[e] & 1: continue
        opts = [i for i in byedge[e] if not masks[i] & cov]
        if best is None or len(opts) < len(best): best = opts
        if not opts: return 0
    return sum(count(cov | masks[i]) for i in best)
tot = 0
for r in reps:
    i = rm.index(r) if r in rm else rm.index(tuple(r))
    c = count(masks[i]); tot += c
    print(r, c, flush=True)
print("total with E0 fixed, over classes:", tot)
