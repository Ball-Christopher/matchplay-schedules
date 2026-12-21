"""3w12-x2 and 4w12-moves-x2: other week orders and lane-pair relabellings of round 2, with renaming.
Whole-season totals (same lane, repeat meetings, walking, worst spread, worst lane gap) may not exceed the current file's."""
import sys, itertools, json, time, random
from collections import Counter
from rename import *
f = sys.argv[1]; budget = float(sys.argv[2]); slackw = int(sys.argv[3]) if len(sys.argv) > 3 else 0
d, A, B, k, v, miss = load(f); L = len(A[0]); n = len(B)
def tot(W): return tuple(map(sum, zip(*(junction(W[t-1], W[t]) for t in range(1, len(W))))))
def spread(W):
    m = Counter(); mx = 0; cp = list(itertools.combinations(range(1, v+1), 2))
    for w in W:
        for g in w: m.update(itertools.combinations(sorted(g), 2))
        z = [m[c] for c in cp]; mx = max(mx, max(z)-min(z))
    return mx
cur = tot(A+B); r1 = tot(A); lim = limits(A, B, v); sp = spread(A+B)
print(f, "total stay/meet/walk", cur, "round 1", r1, "spread", sp, "lane gap", lim[3])
bl = d.get("blocks"); half = bl[len(bl)//2:] if bl else [n]
# weekly junction tables for every ordered couple of weeks
J = [[junction(B[i], B[j]) if i != j else None for j in range(n)] for i in range(n)]
idx = []; a = 0
for b in half: idx.append(list(range(a, a+b))); a += b
rs, rm = cur[0]-r1[0], cur[1]-r1[1]            # left for round 2 with its junction
orders = []
def dfs(o, rest, blk, s, m):
    if s > rs or m > rm: return
    if not blk and not rest: orders.append((s, m, tuple(o))); return
    if blk:
        for j in blk:
            x = J[o[-1]][j] if o else (0, 0, 0); dfs(o+[j], rest, [y for y in blk if y != j], s+x[0], m+x[1])
    else:
        for i, b in enumerate(rest): dfs(o, rest[:i]+rest[i+1:], b, s, m)
if bl: dfs([], idx, [], 0, 0)
else:
    # one-block round: depth-first over all orders, pruned by the spread as well
    cp = {c: i for i, c in enumerate(itertools.combinations(range(1, v+1), 2))}
    inc = [[1 if any(a in g and b in g for g in w) else 0 for a, b in cp] for w in B]
    def dfs2(o, left, s, m, c):
        if s > rs or m > rm or max(c)-min(c) > sp: return
        if not left: orders.append((s, m, tuple(o))); return
        for j in left:
            x = J[o[-1]][j] if o else (0, 0, 0); dfs2(o+[j], left-{j}, s+x[0], m+x[1], [p+q for p, q in zip(c, inc[j])])
    dfs2([], frozenset(range(n)), 0, 0, [0]*len(cp))
print("orders within the limits", len(orders), flush=True)
if bl: orders = [o for o in orders if spread([B[i] for i in o[2]]) <= sp]; print("  after spread", len(orders), flush=True)
random.Random(1).shuffle(orders); orders.sort(key=lambda o: (o[0], o[1]))
if "same" in sys.argv:      # keep the pattern sizes in their present order and the spread no worse in any week
    own = {i: j for j, b in enumerate(idx) for i in b}; size = lambda o: [len(list(q)) for _, q in itertools.groupby(o, own.get)]
    def curve(W):
        m = Counter(); out = []
        for w in W:
            for g in w: m.update(itertools.combinations(sorted(g), 2))
            z = [m[c] for c in itertools.combinations(range(1, v+1), 2)]; out.append(max(z)-min(z))
        return out
    now = curve(B); orders = [o for o in orders if all(x <= y for x, y in zip(curve([B[i] for i in o[2]]), now))]; print("  spread no worse in any week", len(orders), "pattern sizes", Counter(str(size(o[2])) for o in orders), flush=True)
    orders = [o for o in orders if size(o[2]) == half]
t0 = time.time(); c = Counter(); best = None; done = 0
for s, m, o in orders:
    for pm in itertools.permutations(range(L)):
        C = [[B[i][q] for q in pm] for i in o]; w = tot(C)[2]
        jw = cur[2]+slackw-r1[2]-w
        if jw < 0: c["walk over"] += 1; continue
        st, sg, t = solve(A, C, miss, k, v, (rs-s, rm-m, jw, lim[3]), 20); c[st] += 1
        if sg:
            W = A+[[tuple(sg[p] for p in g) for g in w] for w in C]; T = tot(W); key = (T[0], T[1], T[2])
            if best is None or key < best[0]:
                best = (key, o, pm, sg); print("FOUND", key, o, pm, sg, flush=True); own = {i: j for j, b in enumerate(idx) for i in b}
                json.dump({"weeks": W, "blocks": bl and bl[:len(bl)//2]+[len(list(q)) for _, q in itertools.groupby(o, own.get)]}, open(H/"groups"/(f.replace("/", "_")+"_groups.json"), "w"))
    done += 1
    if time.time()-t0 > budget: break
print("orders done", done, "of", len(orders), dict(c), round(time.time()-t0), "s")
