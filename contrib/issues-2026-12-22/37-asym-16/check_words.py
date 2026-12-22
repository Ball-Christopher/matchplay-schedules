"""Third proof, pure Python with big-integer sets: no orbit reduction on the couple, and a plain recount of
every condition instead of running totals.  Bowler 0 has lane pairs 0,0,1,1,2,3 (any bowler can be renamed to
this); bowler 1 is every word sharing >= 3 weeks with it.
usage: check_words.py [draw.json]   With a draw that has bowlers off lane balance, the positive control: their
words are allowed too and fixed, and the search has to find the other bowlers."""
import itertools, json, sys
from collections import Counter
W = 6
spare = 3 * W - 15                       # seats beside a bowler, less 15 opponents
words = [w for w in itertools.product(range(4), repeat=W) if all(1 <= w.count(s) <= 2 for s in range(4))]
off = []
if len(sys.argv) > 1:
    d = json.load(open(sys.argv[1]))
    lane = {(b, c): g["lane"] - 1 for c, w in enumerate(d["weeks"]) for g in w for b in g["group"]}
    off = [w for w in (tuple(lane[b, c] for c in range(W)) for b in range(1, 17)) if w not in set(words)]
exact = len(words); words += off
n = len(words); idx = {w: i for i, w in enumerate(words)}
cell = {(c, s): sum(1 << i for i, w in enumerate(words) if w[c] == s) for c in range(W) for s in range(4)}
agree = lambda a, b: sum(p == q for p, q in zip(a, b))
by = [[0] * (W + 1) for _ in range(n)]   # by[i][k]: words meeting word i exactly k times
for i, a in enumerate(words):
    for j, b in enumerate(words): by[i][agree(a, b)] |= 1 << j
def allowed(i, chosen):
    """words that could still join, as far as word i's spare meetings go"""
    left = spare - sum(agree(words[i], words[j]) - 1 for j in chosen if j != i)
    if left < 0: return 0
    m = 0
    for k in range(1, min(W, left + 1) + 1): m |= by[i][k]
    return m
nodes = found = 0
def go(chosen, cand):
    global nodes, found
    nodes += 1
    if len(chosen) == 16:
        found += 1
        if found == 1: print("found", ["".join(map(str, words[i])) for i in chosen])
        return
    full = Counter((c, words[i][c]) for i in chosen for c in range(W))
    best = None
    for k, m in cell.items():
        if full[k] == 4: cand &= ~m
    for k, m in cell.items():
        need = 4 - full[k]
        if need:
            h = (cand & m).bit_count()
            if h < need: return
            if best is None or h < best[0]: best = (h, m)
    todo = cand & best[1]
    while todo:
        b = todo & -todo; todo ^= b; cand ^= b; i = b.bit_length() - 1
        ch = chosen + [i]; c2 = cand
        for j in ch:
            c2 &= allowed(j, ch)
            if not c2 and len(ch) < 16: break
        else: go(ch, c2)
w0 = idx[0, 0, 1, 1, 2, 3]
allw = (1 << exact) - 1
if off: starts = [[idx[w] for w in off]]
else: starts = [[w0, j] for j in range(n) if j != w0 and agree(words[w0], words[j]) >= 3]
for ch in starts:
    c = allw
    for j in ch: c &= allowed(j, ch) & ~(1 << j)
    go(ch, c)
print(f"{exact} words, {len(starts)} starts, {nodes} nodes, {found} found")
