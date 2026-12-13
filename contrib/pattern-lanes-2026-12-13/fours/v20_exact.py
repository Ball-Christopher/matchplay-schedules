"""20 bowlers, Z_5 x 4 family: for many triples of base weeks (v20_baseweeks.py) that make
a valid round with the four slope weeks, list EVERY lane assignment with exact season
lanes (3 or 4 visits; enumerator: ../../prefix-2026-12-12/lanes.cpp, compiled to a temp
file) and keep the one with the least excess inside the patterns.
usage: v20_exact.py bw20.json out.json [max_triples] [seed] [k/n shard]"""
import sys, json, itertools, random, subprocess, tempfile, os
from collections import Counter
N = 5; V = 20
HERE = os.path.dirname(os.path.abspath(__file__))
weeks = [tuple(tuple(g) for g in w) for w in json.load(open(sys.argv[1]))]
maxt = int(sys.argv[3]) if len(sys.argv) > 3 else 40
rnd = random.Random(int(sys.argv[4]) if len(sys.argv) > 4 else 1)
def mixed(w):
    s = set()
    for g in w:
        for p, q in itertools.combinations(sorted(g), 2):
            if p // N != q // N: s.add((p // N, q // N, (q - p) % N))
    return frozenset(s)
allnz = frozenset((i, j, d) for i in range(4) for j in range(i + 1, 4) for d in range(1, N))
cand = [(w, mixed(w)) for w in weeks]
cand = [(w, frozenset(allnz - mx)) for w, mx in cand if all((i, j, 0) in mx for i in range(4) for j in range(i + 1, 4))]
bymiss = {}
for w, ms in cand: bymiss.setdefault(ms, []).append(w)
triples = []
for (a, ma), (b, mb) in itertools.combinations(cand, 2):
    if ma & mb: continue
    for c in bymiss.get(frozenset(allnz - ma - mb), []):
        if c > b: triples.append((a, b, c))
print("base weeks usable:", len(cand), " triples:", len(triples), flush=True)
rnd.shuffle(triples)
if len(sys.argv) > 5:                       # shard k/n
    k, n = map(int, sys.argv[5].split('/')); triples = triples[k::n]
def dev(w): return [[[(p // N) * N + (p % N + h) % N for p in g] for g in w] for h in range(N)]
slopes = [[[N * i + (h + s * i) % N for i in range(4)] for h in range(N)] for s in range(1, N)]
tmp = tempfile.mkdtemp(); prog = os.path.join(tmp, "lanes")
subprocess.run(["c++", "-std=c++17", "-O3", os.path.join(HERE, "..", "..", "prefix-2026-12-12", "lanes.cpp"), "-o", prog], check=True)
def excess(blocks):
    e = []
    for blk in blocks:
        n = len(blk); t = 0
        for p in range(V):
            c = Counter(l for wk in blk for l, g in enumerate(wk) if p in g)
            t += sum(max(0, c.get(l, 0) - 1) + (max(0, 1 - c.get(l, 0)) if n == N else 0) for l in range(N))
        e.append(t)
    return e
best = None
for n, tr in enumerate(triples[:maxt]):
    blocks = [dev(tr[0]), dev(tr[1]), dev(tr[2]), slopes]
    flat = [wk for blk in blocks for wk in blk]
    if len({frozenset(g) for wk in flat for g in wk}) < 95: continue          # repeated foursome
    masks = [sum(1 << p for p in g) for wk in flat for g in wk]
    out = subprocess.run([prog], input=" ".join(map(str, masks)), text=True, capture_output=True, check=True).stdout.splitlines()
    for line in out:
        lanes = line.split()
        lw = [[wk[int(lane[i])] for lane in lanes] for i, wk in enumerate(flat)]
        bl = [lw[0:5], lw[5:10], lw[10:15], lw[15:19]]
        e = excess(bl)
        if best is None or sum(e) < best[0]:
            best = (sum(e), e, tr, bl); print("triple", n, "exact assignments", len(out), "best excess", e, sum(e), flush=True)
            json.dump({"base": tr, "excess": e, "blocks": bl}, open(sys.argv[2], "w"))
    if n % 5 == 0: print("  done", n, "assignments for this triple:", len(out), flush=True)
