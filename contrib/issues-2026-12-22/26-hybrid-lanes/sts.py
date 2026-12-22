"""Collect S(2,4,25) up to renaming from files of random ones; then look for more by removing blocks and refilling.
usage: sts.py out.json seconds files...   Published: 18 designs, group orders 504 150 63 21 9 9 9 6 3x8 1 1."""
import sys, json, random, time, pynauty
v = 25
def gr(B): return pynauty.Graph(75, adjacency_dict={v + i: list(b) for i, b in enumerate(B)}, vertex_coloring=[set(range(v)), set(range(v, 75))])
def info(B): g = pynauty.autgrp(gr(B)); return round(g[1] * 10 ** g[2]), g[3][:25]
D = {}
def add(B):
    c = pynauty.certificate(gr(B))
    if c in D: return False
    D[c] = B; print('new, group order', info(B)[0], 'now', len(D), flush=True); return True
for f in sys.argv[3:]:
    for l in open(f):
        x = list(map(int, l.split())); add([tuple(sorted(x[i:i + 4])) for i in range(0, 200, 4)])
rng = random.Random(1); t0 = time.time(); n = 0
def refill(keep):
    un = set((a, b) for a in range(v) for b in range(a + 1, v)) - {(b[i], b[j]) for b in keep for i in range(4) for j in range(i + 1, 4)}
    nb = [0] * v
    for a, b in un: nb[a] |= 1 << b; nb[b] |= 1 << a
    bl = []
    for a in range(v):
        for b in range(a + 1, v):
            if nb[a] >> b & 1:
                m = nb[a] & nb[b]
                for c in range(b + 1, v):
                    if m >> c & 1:
                        for d in range(c + 1, v):
                            if m >> d & 1 and nb[c] >> d & 1: bl.append((a, b, c, d))
    id_ = {p: i for i, p in enumerate(sorted(un))}; M = [sum(1 << id_[b[i], b[j]] for i in range(4) for j in range(i + 1, 4)) for b in bl]
    at = [[k for k in range(len(bl)) if M[k] >> i & 1] for i in range(len(id_))]; full = (1 << len(id_)) - 1; cnt = [0]; out = []
    def rec(c, ch):
        cnt[0] += 1
        if cnt[0] > 3000: return
        if c == full: out.append(list(ch)); return
        best = None
        for i in range(len(id_)):
            if not c >> i & 1:
                o = [k for k in at[i] if not M[k] & c]
                if best is None or len(o) < len(best): best = o
                if len(o) < 2: break
        for k in best: rec(c | M[k], ch + [bl[k]])
    rec(0, []); return out
while time.time() - t0 < float(sys.argv[2]) and len(D) < 18:
    n += 1; B = rng.choice(list(D.values())); k = rng.randint(14, 24)
    # drop the blocks that meet a random small set of bowlers most
    S = rng.sample(range(v), rng.randint(3, 9)); o = sorted(B, key=lambda b: (-len(set(b) & set(S)), rng.random())); keep = o[k:]
    for r in refill(keep): add([tuple(sorted(b)) for b in keep + r])
print('refills', n, 'orders', sorted((info(B)[0] for B in D.values()), reverse=True)); json.dump(list(D.values()), open(sys.argv[1], 'w'))
